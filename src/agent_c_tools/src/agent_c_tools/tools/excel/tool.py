"""Excel Tools for Agent C Framework - Thin Interface
Clean, thin interface layer that delegates to business logic components.
Each method is under 25 lines and focuses solely on interface responsibilities.
"""

import json
import yaml
import uuid
import threading
from typing import Any, Dict, List, Optional, TYPE_CHECKING

from agent_c.tools import Toolset
from agent_c.tools.tool_decorator import agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

from agent_c_tools.tools.excel.business_logic.workbook_manager import WorkbookManager
from agent_c_tools.tools.excel.business_logic.concurrency_manager import ConcurrencyManager
from agent_c_tools.tools.excel.business_logic.excel_operations import ExcelOperations
from agent_c_tools.tools.excel.business_logic.formatters.cell_formatter import CellFormatter
from agent_c_tools.tools.excel.business_logic.formatters.layout_formatter import LayoutFormatter
from agent_c_tools.tools.excel.business_logic.formatters.data_formatter import DataFormatter
from agent_c_tools.tools.excel.business_logic.formatters.table_formatter import TableFormatter
from agent_c_tools.tools.workspace.tool import WorkspaceTools

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class ExcelTools(Toolset):
    """
    Comprehensive Excel file manipulation capabilities for high-volume operations
    and multi-agent workflows. This is a thin interface layer.
    """
    name: str = 'excel'
    
    dependencies = [
        DependencySpec(package="openpyxl", spec=">=3.0.0")
    ]

    def __init__(self, **kwargs):
        """Initialize the ExcelTools.
        
        Args:
            **kwargs: Keyword arguments passed to parent Toolset class.
        """
        super().__init__(**kwargs)
        self.workspace_tool: Optional['WorkspaceTools'] = None
        self.workbook_manager = WorkbookManager()
        self.concurrency_manager = ConcurrencyManager()
        self.excel_operations = ExcelOperations()
        self.cell_formatter = CellFormatter()
        self.layout_formatter = LayoutFormatter()
        self.data_formatter = DataFormatter()
        self.table_formatter = TableFormatter()

    def _get_workspace_tools(self, context: 'InteractionContext') -> Optional['WorkspaceTools']:
        """Get workspace tools instance lazily.
        
        Args:
            context: Tool context for the operation
            
        Returns:
            WorkspaceTools instance or None if not available
        """
        if self.workspace_tool is None:
            self.workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
        return self.workspace_tool

    def _validate_workbook_loaded(self) -> Optional[str]:
        """Check if workbook is loaded and return error JSON if not.
        
        Returns:
            Error message if no workbook is loaded, None otherwise
        """
        if not self.workbook_manager.has_workbook():
            return yaml.dump({
                'success': False,
                'error': 'No workbook is currently loaded. Create or load a workbook first.'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)
        return None

    async def _handle_workspace_save(
        self, 
        unc_path: str, 
        workbook_bytes: bytes, 
        context: 'InteractionContext'
    ) -> Dict[str, Any]:
        """Handle saving workbook bytes to workspace.
        
        Args:
            unc_path: UNC-style path to save to
            workbook_bytes: Workbook data as bytes
            context: Tool context for the operation
            
        Returns:
            Dictionary with success status and optional error
        """
        ws_tools = self._get_workspace_tools(context)
        if ws_tools is None:
            return {'success': False, 'error': 'Workspace tools not available'}
            
        write_result = await ws_tools.internal_write_bytes(
            context=context, path=unc_path, data=workbook_bytes, mode='write'
        )
        # workspace.write_bytes returns plain text, not JSON
        if write_result.startswith('Error:'):
            return {'success': False, 'error': write_result}
        return {'success': True, 'message': write_result}

    @agentc_tool()
    async def create_workbook(self, context: 'InteractionContext') -> str:
        """
        Create a new Excel workbook in memory.
        
        Creates a new Excel workbook with a default sheet, ready for data operations.
        The workbook is held in memory until saved to a workspace.
        
        Args:
            context: Tool context (automatically provided)
            
        Returns:
            YAML string with success status and workbook information
        """
        try:
            result = self.workbook_manager.create_workbook()
            self.concurrency_manager.sheet_row_counts.clear()
            self.concurrency_manager.row_reservations.clear()
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            self.logger.error(f"Error in create_workbook: {str(e)}")
            return yaml.dump({
                'success': False, 
                'error': f"Unexpected error: {str(e)}"
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def load_workbook(
        self,
        context: 'InteractionContext',
        path: str,
        read_only: bool = False
    ) -> str:
        """
        Load an Excel workbook from workspace using UNC path.
        
        Loads an existing Excel file from the workspace into memory for reading and manipulation.
        
        Args:
            path: UNC-style path to Excel file (e.g., //workspace/data/file.xlsx)
            read_only: Open in read-only mode (default: False)
            
        Returns:
            YAML string with success status and workbook information
        """
        try:
            from agent_c_tools.helpers.path_helper import os_file_system_path
            
            ws_tools = self._get_workspace_tools(context)
            if ws_tools is None:
                return yaml.dump({
                    'success': False, 
                    'error': 'Workspace tools not available'
                }, default_flow_style=False, sort_keys=False, allow_unicode=True)

            # Validate and get OS path
            error, _, _ = ws_tools.validate_and_get_workspace_path(context, path)
            if error:
                return yaml.dump({
                    'success': False, 
                    'error': error
                }, default_flow_style=False, sort_keys=False, allow_unicode=True)

            os_path = os_file_system_path(context, path)
            if not os_path:
                return yaml.dump({
                    'success': False, 
                    'error': 'Could not resolve file path'
                }, default_flow_style=False, sort_keys=False, allow_unicode=True)

            # Load using business logic
            result = self.workbook_manager.load_workbook(os_path, read_only)
            if result.success:
                self._reset_concurrency_tracking(result.sheets)

            response = result.to_dict()
            response['message'] = 'Excel workbook loaded successfully' if result.success else result.error
            return yaml.dump(response, default_flow_style=False, sort_keys=False, allow_unicode=True)

        except Exception as e:
            return yaml.dump({
                'success': False, 
                'error': f"Error loading workbook: {str(e)}"
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    def _reset_concurrency_tracking(self, sheets):
        """Reset concurrency tracking and update with sheet info.
        
        Args:
            sheets: List of sheet info objects
        """
        self.concurrency_manager.sheet_row_counts.clear()
        self.concurrency_manager.row_reservations.clear()
        for sheet_info in sheets:
            self.concurrency_manager.update_sheet_row_count(sheet_info.name, sheet_info.max_row)

    @agentc_tool()
    async def save_workbook(
        self,
        context: 'InteractionContext',
        path: str,
        create_backup: bool = False
    ) -> str:
        """
        Save the current workbook to workspace using UNC path.
        
        Saves the in-memory workbook to a file in the workspace. Will automatically
        add .xlsx extension if not present.
        
        Args:
            path: UNC-style path to save Excel file (e.g., //workspace/data/file.xlsx)
            create_backup: Create backup before overwriting (default: False)
            
        Returns:
            YAML string with success status and save information
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            from agent_c_tools.helpers.path_helper import ensure_file_extension
            unc_path = ensure_file_extension(path, 'xlsx')

            save_result, workbook_bytes = self.workbook_manager.save_workbook(unc_path)
            if not save_result.success or not workbook_bytes:
                return yaml.dump(save_result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)

            # Save to workspace
            workspace_result = await self._handle_workspace_save(unc_path, workbook_bytes, context)
            if not workspace_result['success']:
                return yaml.dump(workspace_result, default_flow_style=False, sort_keys=False, allow_unicode=True)

            response = save_result.to_dict()
            response['message'] = 'Excel workbook saved successfully'
            return yaml.dump(response, default_flow_style=False, sort_keys=False, allow_unicode=True)

        except Exception as e:
            return yaml.dump({
                'success': False, 
                'error': f"Error saving workbook: {str(e)}"
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def list_sheets(self, context: 'InteractionContext') -> str:
        """
        List all sheets in the current workbook.
        
        Returns information about all sheets including their names, sizes, and
        which sheet is currently active.
        
        Returns:
            YAML string with list of sheets and their information
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            result = self.workbook_manager.get_workbook_info()
            if not result.success:
                return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)

            # Add tracked row counts
            sheets_data = result.data.get('sheets', [])
            for sheet_data in sheets_data:
                sheet_name = sheet_data['name']
                if sheet_name in self.concurrency_manager.sheet_row_counts:
                    sheet_data['tracked_row_count'] = self.concurrency_manager.sheet_row_counts[sheet_name]

            return yaml.dump({
                'success': True,
                'sheets': sheets_data,
                'total_sheets': result.data.get('total_sheets', 0),
                'active_sheet': result.data.get('active_sheet', '')
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False, 
                'error': f"Error listing sheets: {str(e)}"
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def create_sheet(
        self,
        context: 'InteractionContext',
        sheet_name: str,
        index: Optional[int] = None
    ) -> str:
        """
        Create a new sheet in the current workbook.
        
        Adds a new worksheet to the workbook at the specified position or at the end
        if no position is specified.
        
        Args:
            sheet_name: Name for the new sheet
            index: Position to insert sheet, 0-based (default: end of workbook)
            
        Returns:
            YAML string with success status and sheet information
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            result = self.workbook_manager.create_sheet(sheet_name, index)
            if result.success:
                self.concurrency_manager.sheet_row_counts[sheet_name] = 0

            response = result.to_dict()
            response['message'] = f'Sheet "{sheet_name}" created successfully' if result.success else result.error
            return yaml.dump(response, default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False, 
                'error': f"Error creating sheet: {str(e)}"
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def reserve_rows(
        self,
        context: 'InteractionContext',
        row_count: int,
        sheet_name: str = 'Sheet',
        agent_id: Optional[str] = None
    ) -> str:
        """
        Reserve rows for concurrent writing by multiple agents.
        
        Reserves a contiguous block of rows for exclusive use, enabling safe
        concurrent writes by multiple agents without conflicts.
        
        Args:
            row_count: Number of rows to reserve
            sheet_name: Sheet name (default: 'Sheet')
            agent_id: Agent identifier for tracking (default: auto-generated)
            
        Returns:
            YAML string with reservation ID and row range
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            if row_count <= 0:
                return yaml.dump({
                    'success': False, 
                    'error': 'row_count must be greater than 0'
                }, default_flow_style=False, sort_keys=False, allow_unicode=True)

            workbook = self.workbook_manager.get_workbook()
            self._ensure_sheet_exists(workbook, sheet_name)

            current_max_row = workbook[sheet_name].max_row
            result = await self.concurrency_manager.reserve_rows(
                row_count, sheet_name, current_max_row, agent_id
            )

            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False, 
                'error': f'Error reserving rows: {str(e)}'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    def _ensure_sheet_exists(self, workbook, sheet_name: str):
        """Ensure a sheet exists in the workbook.
        
        Args:
            workbook: The workbook instance
            sheet_name: Name of the sheet to check/create
            
        Raises:
            Exception: If sheet creation fails
        """
        if sheet_name not in workbook.sheetnames:
            create_result = self.workbook_manager.create_sheet(sheet_name)
            if not create_result.success:
                raise Exception(f"Could not create sheet: {create_result.error}")
            self.concurrency_manager.sheet_row_counts[sheet_name] = 0

    @agentc_tool()
    async def append_records(
        self,
        context: 'InteractionContext',
        records: List[Dict[str, Any]],
        sheet_name: str = 'Sheet',
        headers: Optional[List[str]] = None,
        agent_id: Optional[str] = None,
        chunk_size: int = 10000
    ) -> str:
        """
        Append records to the end of a sheet.
        
        Adds rows of data to the end of the specified sheet. If the sheet is empty,
        headers can be added as the first row.
        
        Args:
            records: Array of records (dicts) to append
            sheet_name: Sheet name (default: 'Sheet')
            headers: Column headers if sheet is empty
            agent_id: Agent identifier for tracking (default: auto-generated)
            chunk_size: Batch size for processing (default: 10000)
            
        Returns:
            YAML string with success status and records written count
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            if not records:
                return yaml.dump({
                    'success': False, 
                    'error': 'No records provided'
                }, default_flow_style=False, sort_keys=False, allow_unicode=True)

            async with self.concurrency_manager.get_write_lock():
                result = await self._perform_append_operation(
                    context, records, sheet_name, headers, agent_id, chunk_size
                )
                if result.success:
                    self.concurrency_manager.update_sheet_row_count(sheet_name, result.end_row)

                response = result.to_dict()
                response['message'] = (f'Successfully appended {result.records_written} records'
                                     if result.success else result.error)
                return yaml.dump(response, default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False, 
                'error': f'Error appending records: {str(e)}'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    async def _perform_append_operation(
        self,
        context: 'InteractionContext',
        records: List[Dict[str, Any]],
        sheet_name: str,
        headers: Optional[List[str]],
        agent_id: Optional[str],
        chunk_size: int
    ):
        """Perform the actual append operation with business logic.
        
        Args:
            context: Tool context
            records: Records to append
            sheet_name: Target sheet name
            headers: Optional headers
            agent_id: Agent identifier
            chunk_size: Batch size
            
        Returns:
            OperationResult from the append operation
        """
        workbook = self.workbook_manager.get_workbook()
        
        if agent_id is None:
            agent_id = f'agent_{uuid.uuid4().hex[:8]}'
        
        client_wants_cancel = getattr(context, 'client_wants_cancel', threading.Event())

        return await self.excel_operations.append_records(
            workbook=workbook,
            records=records,
            sheet_name=sheet_name,
            headers=headers,
            agent_id=agent_id,
            chunk_size=chunk_size,
            client_wants_cancel=client_wants_cancel,
            progress_callback=lambda msg: self._raise_text_delta_event(msg + '\n', tool_context={'context': context})
        )

    @agentc_tool()
    async def write_to_reservation(
        self,
        context: 'InteractionContext',
        reservation_id: str,
        records: List[Dict[str, Any]]
    ) -> str:
        """
        Write data to a previously reserved row range.
        
        Writes records to rows that were previously reserved with reserve_rows().
        The number of records must not exceed the reservation size.
        
        Args:
            reservation_id: Reservation ID from reserve_rows()
            records: Array of records to write
            
        Returns:
            YAML string with success status and write information
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            reservation = self.concurrency_manager.get_reservation(reservation_id)
            if not reservation:
                return yaml.dump({
                    'success': False, 
                    'error': f'Reservation {reservation_id} not found'
                }, default_flow_style=False, sort_keys=False, allow_unicode=True)

            if reservation.status.value != 'active':
                return yaml.dump({
                    'success': False, 
                    'error': f'Reservation not active: {reservation.status.value}'
                }, default_flow_style=False, sort_keys=False, allow_unicode=True)

            if len(records) > reservation.row_count:
                return yaml.dump({
                    'success': False, 
                    'error': f'Too many records for reservation'
                }, default_flow_style=False, sort_keys=False, allow_unicode=True)

            workbook = self.workbook_manager.get_workbook()
            result = await self.excel_operations.write_to_reserved_rows(
                workbook, records, reservation.sheet_name, reservation.start_row, reservation.row_count
            )

            if result.success:
                self.concurrency_manager.complete_reservation(reservation_id, len(records))

            response = result.to_dict()
            response.update({
                'reservation_id': reservation_id,
                'agent_id': reservation.agent_id,
                'message': f'Successfully wrote {len(records)} records to reserved rows' if result.success else result.error
            })

            return yaml.dump(response, default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False, 
                'error': f'Error writing to reservation: {str(e)}'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def write_cell(
        self,
        context: 'InteractionContext',
        cell: str,
        value: Any,
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Write value to a specific cell.
        
        Args:
            cell: Cell reference (e.g., 'A1', 'B5')
            value: Value to write (auto-converts strings to numbers, supports formulas starting with '=')
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.excel_operations.write_cell(workbook, sheet_name, cell, value)
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_DATA_002: {str(e)}",
                'error_code': 'EXCEL_DATA_002'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def write_cells(
        self,
        context: 'InteractionContext',
        cells: Dict[str, Any],
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Write values to multiple cells at once.
        
        Args:
            cells: Dictionary mapping cell references to values (e.g., {'A1': 'test', 'B1': 100, 'C5': '=SUM(C1:C4)'})
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.excel_operations.write_cells(workbook, sheet_name, cells)
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_DATA_002: {str(e)}",
                'error_code': 'EXCEL_DATA_002'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def write_range(
        self,
        context: 'InteractionContext',
        cell_range: str,
        values: List[List[Any]],
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Write 2D array of values to a range.
        
        Args:
            cell_range: Starting cell or range (e.g., 'A1' or 'A1:C3')
            values: 2D array of values (e.g., [['a','b'],['c','d']])
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.excel_operations.write_range(workbook, sheet_name, cell_range, values)
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_DATA_002: {str(e)}",
                'error_code': 'EXCEL_DATA_002'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def read_sheet_data(
        self,
        context: 'InteractionContext',
        sheet_name: str = 'Sheet',
        start_row: int = 1,
        end_row: Optional[int] = None,
        start_column: str = 'A',
        end_column: Optional[str] = None,
        include_headers: bool = False,
        max_rows: int = 10000
    ) -> str:
        """
        Read data from a sheet with optional range specification.
        
        Reads data from the specified sheet with optional filtering by row and column ranges.
        Large result sets may be cached and returned via a cache key.
        
        Args:
            sheet_name: Sheet name (default: 'Sheet')
            start_row: Starting row, 1-based (default: 1)
            end_row: Ending row, 1-based (default: all rows)
            start_column: Starting column, e.g. "A" (default: 'A')
            end_column: Ending column, e.g. "Z" (default: all columns)
            include_headers: Treat first row as headers (default: False)
            max_rows: Maximum rows to read (default: 10000)
            
        Returns:
            YAML string with data or cache key if data is large
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.excel_operations.read_sheet_data(
                workbook=workbook,
                sheet_name=sheet_name,
                start_row=start_row,
                end_row=end_row,
                start_column=start_column,
                end_column=end_column,
                include_headers=include_headers,
                max_rows=max_rows
            )

            if not result.success:
                return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)

            return self._handle_read_response(result, sheet_name)
        except Exception as e:
            return yaml.dump({
                'success': False, 
                'error': f'Error reading sheet data: {str(e)}'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    def _handle_read_response(self, result, sheet_name: str):
        """Handle read response, potentially caching large results.
        
        Args:
            result: Result from read operation
            sheet_name: Name of the sheet that was read
            
        Returns:
            YAML string with data or cache key
        """
        import time

        response_data = {'data': result.data, 'headers': result.headers}
        response_json = yaml.dump(response_data, default_flow_style=False, sort_keys=False, allow_unicode=True)

        response_dict = result.to_dict()
        response_dict['sheet_name'] = sheet_name

        # Check if response is too big and cache if needed
        if len(response_json) > 35000 * 4:  # Rough token estimate
            cache_key = f'excel_data_{int(time.time() * 1000)}_{uuid.uuid4().hex[:8]}'
            self.tool_cache.set(cache_key, response_data, expire=3600)

            response_dict.update({
                'cached': True,
                'cache_key': cache_key,
                'message': 'Data cached due to size. Use cache key to access full dataset.'
            })

            # Remove data from response
            response_dict.pop('data', None)
            response_dict.pop('headers', None)

        return yaml.dump(response_dict, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def load_cached_data(
        self,
        context: 'InteractionContext',
        cache_key: str
    ) -> str:
        """
        Load cached sheet data using a cache key.
        
        Retrieves previously cached data from read_sheet_data() when the result
        was too large to return directly.
        
        Args:
            cache_key: Cache key from read_sheet_data() response
            
        Returns:
            YAML string with cached data
        """
        try:
            cached_data = self.tool_cache.get(cache_key)

            if cached_data is None:
                return yaml.dump({
                    'success': False, 
                    'error': f'No cached data found for key {cache_key}'
                }, default_flow_style=False, sort_keys=False, allow_unicode=True)

            return yaml.dump({
                'success': True,
                'message': 'Cached data retrieved successfully',
                'cache_key': cache_key,
                **cached_data
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False, 
                'error': f'Error loading cached data: {str(e)}'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def get_next_available_row(
        self,
        context: 'InteractionContext',
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Get the next available row number in a sheet.
        
        Returns the row number where new data can be written, taking into account
        existing data and any active row reservations.
        
        Args:
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML string with next available row number
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()

            reserved_rows = sum(
                res.row_count for res in self.concurrency_manager.get_active_reservations(sheet_name).values()
            )

            result = self.excel_operations.get_next_available_row_info(workbook, sheet_name, reserved_rows)
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False, 
                'error': f'Error getting next available row: {str(e)}'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def get_operation_status(
        self,
        context: 'InteractionContext',
        operation_id: Optional[str] = None
    ) -> str:
        """
        Get operation status and statistics.
        
        Returns information about the current workbook state, active reservations,
        and operation statistics.
        
        Args:
            operation_id: Optional operation ID to query (default: overall status)
            
        Returns:
            YAML string with operation status and statistics
        """
        try:
            workbook_info = {
                'loaded': self.workbook_manager.has_workbook(),
                'path': self.workbook_manager.get_workbook_path(),
                'sheets': len(self.workbook_manager.get_workbook().sheetnames) if self.workbook_manager.has_workbook() else 0,
                'metadata': (self.workbook_manager.get_workbook_metadata().to_dict()
                           if self.workbook_manager.get_workbook_metadata() else {})
            }

            concurrency_status = self.concurrency_manager.get_operation_status()

            return yaml.dump({
                'success': True,
                'current_workbook': workbook_info,
                **concurrency_status
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False, 
                'error': f'Error getting operation status: {str(e)}'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    # ========================================================================
    # SHEET OPERATIONS
    # ========================================================================

    @agentc_tool()
    async def copy_sheet(
        self,
        context: 'InteractionContext',
        source_sheet_name: str,
        new_sheet_name: str,
        index: Optional[int] = None
    ) -> str:
        """
        Copy an existing sheet to a new sheet within the current workbook.
        
        Args:
            source_sheet_name: Name of the sheet to copy
            new_sheet_name: Name for the new copied sheet
            index: Position to insert copied sheet, 0-based (default: end)
            
        Returns:
            YAML with success status and sheet information
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            result = self.workbook_manager.copy_sheet(source_sheet_name, new_sheet_name, index)
            
            if result.success:
                if source_sheet_name in self.concurrency_manager.sheet_row_counts:
                    self.concurrency_manager.sheet_row_counts[new_sheet_name] = \
                        self.concurrency_manager.sheet_row_counts[source_sheet_name]
                else:
                    self.concurrency_manager.sheet_row_counts[new_sheet_name] = 0

            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
            
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_SHEET_005: {str(e)}",
                'error_code': 'EXCEL_SHEET_005'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    # ========================================================================
    # FORMATTING METHODS
    # ========================================================================

    @agentc_tool()
    async def format_cells(
        self,
        context: 'InteractionContext',
        cell_range: str,
        sheet_name: str = 'Sheet',
        font_bold: bool = False,
        font_italic: bool = False,
        font_size: Optional[int] = None,
        font_color: Optional[str] = None,
        font_name: Optional[str] = None,
        bg_color: Optional[str] = None,
        horizontal_align: Optional[str] = None,
        vertical_align: Optional[str] = None,
        wrap_text: bool = False,
        border_style: Optional[str] = None,
        border_color: Optional[str] = None
    ) -> str:
        """
        Apply formatting to cell range (colors, fonts, alignment, borders).
        
        Args:
            cell_range: Range like 'A1:B10' or 'A1'
            sheet_name: Sheet name (default: 'Sheet')
            font_bold: Make text bold
            font_italic: Make text italic
            font_size: Font size in points
            font_color: Font color hex (e.g., 'FF0000')
            font_name: Font family (e.g., 'Arial')
            bg_color: Background hex (e.g., 'ADD8E6')
            horizontal_align: 'left', 'center', 'right', 'justify'
            vertical_align: 'top', 'center', 'bottom'
            wrap_text: Enable text wrapping
            border_style: 'thin', 'medium', 'thick', 'double'
            border_color: Border hex (default: black)
            
        Returns:
            YAML with formatting result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.cell_formatter.format_cells(
                workbook, sheet_name, cell_range, font_bold, font_italic,
                font_size, font_color, font_name, bg_color,
                horizontal_align, vertical_align, wrap_text,
                border_style, border_color
            )
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_FMT_009: {str(e)}",
                'error_code': 'EXCEL_FMT_009'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def set_column_widths(
        self,
        context: 'InteractionContext',
        widths: Dict[str, float],
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Set column widths for readability.
        
        Args:
            widths: Dictionary like {"A": 15, "B": 100, "C": 25}
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.layout_formatter.set_column_widths(workbook, sheet_name, widths)
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_FMT_009: {str(e)}",
                'error_code': 'EXCEL_FMT_009'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def set_row_heights(
        self,
        context: 'InteractionContext',
        heights: Dict[int, float],
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Set row heights for better spacing.
        
        Args:
            heights: Dictionary like {1: 25, 2: 15, 3: 30}
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.layout_formatter.set_row_heights(workbook, sheet_name, heights)
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_FMT_009: {str(e)}",
                'error_code': 'EXCEL_FMT_009'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def auto_fit_columns(
        self,
        context: 'InteractionContext',
        sheet_name: str = 'Sheet',
        columns: Optional[List[str]] = None
    ) -> str:
        """
        Auto-size columns to fit content.
        
        Args:
            sheet_name: Sheet name (default: 'Sheet')
            columns: List like ['A', 'B', 'C'], None for all
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.layout_formatter.auto_fit_columns(workbook, sheet_name, columns)
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_FMT_009: {str(e)}",
                'error_code': 'EXCEL_FMT_009'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def freeze_panes(
        self,
        context: 'InteractionContext',
        cell: str = 'A2',
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Freeze rows/columns to stay visible when scrolling.
        
        Args:
            cell: Freeze at cell (e.g., 'A2' freezes row 1, 'B2' freezes row 1 + column A)
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.layout_formatter.freeze_panes(workbook, sheet_name, cell)
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_FMT_009: {str(e)}",
                'error_code': 'EXCEL_FMT_009'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def merge_cells(
        self,
        context: 'InteractionContext',
        cell_range: str,
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Merge cells (for titles, labels).
        
        Args:
            cell_range: Range like 'A1:C1' or 'A1:A3'
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.layout_formatter.merge_cells(workbook, sheet_name, cell_range)
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_FMT_009: {str(e)}",
                'error_code': 'EXCEL_FMT_009'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def add_hyperlink(
        self,
        context: 'InteractionContext',
        cell: str,
        url: str,
        display_text: Optional[str] = None,
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Add clickable hyperlink to cell.
        
        Args:
            cell: Cell like 'A1'
            url: URL like 'https://example.com'
            display_text: Text to show (default: URL)
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.data_formatter.add_hyperlink(workbook, sheet_name, cell, url, display_text)
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_FMT_009: {str(e)}",
                'error_code': 'EXCEL_FMT_009'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def add_comment(
        self,
        context: 'InteractionContext',
        cell: str,
        comment_text: str,
        author: str = 'User',
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Add comment/note to cell.
        
        Args:
            cell: Cell like 'A1'
            comment_text: Comment text
            author: Author name (default: 'User')
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.data_formatter.add_comment(workbook, sheet_name, cell, comment_text, author)
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_FMT_009: {str(e)}",
                'error_code': 'EXCEL_FMT_009'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def add_data_validation(
        self,
        context: 'InteractionContext',
        cell_range: str,
        validation_type: str,
        formula1: Optional[str] = None,
        formula2: Optional[str] = None,
        operator: Optional[str] = None,
        allow_blank: bool = True,
        show_dropdown: bool = True,
        error_title: Optional[str] = None,
        error_message: Optional[str] = None,
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Add data validation (dropdowns, number ranges, date ranges).
        
        Args:
            cell_range: Range like 'A2:A100'
            validation_type: 'list', 'whole', 'decimal', 'date', 'time', 'textLength'
            formula1: Value (e.g., '"Yes,No,Maybe"' for list, '0' for min)
            formula2: Second value (for 'between')
            operator: 'between', 'greaterThan', 'lessThan', 'equal', etc.
            allow_blank: Allow blank cells
            show_dropdown: Show dropdown arrow (for list)
            error_title: Error dialog title
            error_message: Error dialog message
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.data_formatter.add_data_validation(
                workbook, sheet_name, cell_range, validation_type,
                formula1, formula2, operator, allow_blank,
                show_dropdown, error_title, error_message
            )
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_FMT_009: {str(e)}",
                'error_code': 'EXCEL_FMT_009'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def set_number_format(
        self,
        context: 'InteractionContext',
        cell_range: str,
        format_code: str,
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Apply number formatting (currency, percentages, dates).
        
        Args:
            cell_range: Range like 'A2:A100'
            format_code: Excel format like '$#,##0.00', '0%', 'mm/dd/yyyy'
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.table_formatter.set_number_format(workbook, sheet_name, cell_range, format_code)
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_FMT_008: {str(e)}",
                'error_code': 'EXCEL_FMT_008'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def apply_alternating_rows(
        self,
        context: 'InteractionContext',
        start_row: int,
        color1: str = 'FFFFFF',
        color2: str = 'F0F0F0',
        end_row: Optional[int] = None,
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Apply alternating row colors (zebra striping).
        
        Args:
            start_row: First row (typically 2 to skip headers)
            color1: First color hex (default: 'FFFFFF' white)
            color2: Second color hex (default: 'F0F0F0' light gray)
            end_row: Last row, None for all rows with data
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.table_formatter.apply_alternating_rows(
                workbook, sheet_name, start_row, end_row, color1, color2
            )
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_FMT_009: {str(e)}",
                'error_code': 'EXCEL_FMT_009'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def format_as_table(
        self,
        context: 'InteractionContext',
        cell_range: str,
        table_name: str,
        style_name: str = 'TableStyleMedium2',
        sheet_name: str = 'Sheet'
    ) -> str:
        """
        Format range as Excel table with professional styling.
        
        Args:
            cell_range: Range including headers (e.g., 'A1:D10')
            table_name: Unique table name (e.g., 'SalesTable')
            style_name: Style like 'TableStyleMedium2', 'TableStyleLight1'
            sheet_name: Sheet name (default: 'Sheet')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.table_formatter.format_as_table(
                workbook, sheet_name, cell_range, table_name, style_name
            )
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_FMT_009: {str(e)}",
                'error_code': 'EXCEL_FMT_009'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

    @agentc_tool()
    async def format_header_row(
        self,
        context: 'InteractionContext',
        sheet_name: str = 'Sheet',
        row: int = 1,
        bg_color: str = 'ADD8E6',
        font_bold: bool = True,
        font_size: int = 11,
        horizontal_align: str = 'center'
    ) -> str:
        """
        Quick format for header rows with professional styling.
        
        Args:
            sheet_name: Sheet name (default: 'Sheet')
            row: Row number (default: 1)
            bg_color: Background hex (default: 'ADD8E6' light blue)
            font_bold: Bold text (default: True)
            font_size: Font size (default: 11)
            horizontal_align: Alignment (default: 'center')
            
        Returns:
            YAML with operation result
        """
        error_response = self._validate_workbook_loaded()
        if error_response:
            return error_response

        try:
            workbook = self.workbook_manager.get_workbook()
            result = self.table_formatter.format_header_row(
                workbook, sheet_name, row, bg_color, font_bold, font_size, horizontal_align
            )
            return yaml.dump(result.to_dict(), default_flow_style=False, sort_keys=False, allow_unicode=True)
        except Exception as e:
            return yaml.dump({
                'success': False,
                'error': f"EXCEL_FMT_009: {str(e)}",
                'error_code': 'EXCEL_FMT_009'
            }, default_flow_style=False, sort_keys=False, allow_unicode=True)

