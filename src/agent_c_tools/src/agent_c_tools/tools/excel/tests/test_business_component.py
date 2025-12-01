"""
Component tests for the Excel business logic functionality.
These tests call the business logic classes directly to validate their functionality.
"""
import pytest
import json
import sys
import os
from pathlib import Path
import tempfile

# Add parent directories to import business logic
current_dir = Path(__file__).parent
tool_dir = current_dir.parent
src_dir = tool_dir.parent.parent.parent  # Get to src level
sys.path.insert(0, str(src_dir))

from agent_c_tools.tools.excel.business_logic.workbook_manager import WorkbookManager
from agent_c_tools.tools.excel.business_logic.concurrency_manager import ConcurrencyManager
from agent_c_tools.tools.excel.business_logic.excel_operations import ExcelOperations
from agent_c_tools.tools.excel.models import (
    WorkbookMetadata, SheetInfo, LoadResult, SaveResult, OperationResult,
    WriteResult, ReadResult, ReservationInfo, ReservationStatus
)


class TestWorkbookManagerComponent:
    """Component tests for WorkbookManager that test real functionality."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.workbook_manager = WorkbookManager()
    
    @pytest.mark.component
    def test_workbook_manager_initialization(self):
        """Test WorkbookManager initializes correctly."""
        assert hasattr(self.workbook_manager, 'current_workbook')
        assert hasattr(self.workbook_manager, 'current_workbook_metadata')
        assert self.workbook_manager.current_workbook is None
        assert self.workbook_manager.current_workbook_metadata is None
    
    @pytest.mark.component
    def test_create_workbook_success(self):
        """Test successful workbook creation."""
        result = self.workbook_manager.create_workbook()
        
        # Validate it's a successful operation
        assert isinstance(result, OperationResult)
        assert result.success
        assert "created in memory" in result.message.lower()
        
        # Validate workbook was created
        assert self.workbook_manager.has_workbook()
        assert self.workbook_manager.current_workbook is not None
        
        # Validate metadata was initialized
        assert self.workbook_manager.current_workbook_metadata is not None
        assert isinstance(self.workbook_manager.current_workbook_metadata, WorkbookMetadata)
    
    @pytest.mark.component
    def test_get_workbook_info_with_workbook(self):
        """Test getting workbook info when workbook exists."""
        # Create a workbook first
        self.workbook_manager.create_workbook()
        
        result = self.workbook_manager.get_workbook_info()
        
        # Validate successful result
        assert isinstance(result, OperationResult)
        assert result.success
        assert result.data is not None
        assert "sheets" in result.data
        assert "total_sheets" in result.data
        
        # Validate sheets data
        sheets = result.data["sheets"]
        assert isinstance(sheets, list)
        assert len(sheets) > 0  # Should have at least one default sheet
    
    @pytest.mark.component
    def test_get_workbook_info_without_workbook(self):
        """Test getting workbook info when no workbook exists."""
        result = self.workbook_manager.get_workbook_info()
        
        # Should return error
        assert isinstance(result, OperationResult)
        assert not result.success
        assert "no workbook" in result.error.lower()
    
    @pytest.mark.component
    def test_create_sheet_success(self):
        """Test successful sheet creation."""
        # Create workbook first
        self.workbook_manager.create_workbook()
        
        # Create a new sheet
        sheet_name = "TestSheet"
        result = self.workbook_manager.create_sheet(sheet_name)
        
        # Validate successful creation
        assert isinstance(result, OperationResult)
        assert result.success
        assert sheet_name in result.message
        
        # Validate sheet exists in workbook
        workbook = self.workbook_manager.get_workbook()
        assert sheet_name in workbook.sheetnames
    
    @pytest.mark.component
    def test_create_duplicate_sheet_error(self):
        """Test error handling when creating duplicate sheet."""
        # Create workbook first
        self.workbook_manager.create_workbook()
        
        # Create a sheet
        sheet_name = "TestSheet"
        self.workbook_manager.create_sheet(sheet_name)
        
        # Try to create same sheet again
        result = self.workbook_manager.create_sheet(sheet_name)
        
        # Should return error
        assert isinstance(result, OperationResult)
        assert not result.success
        assert "name conflict" in result.error.lower()
    
    @pytest.mark.component
    def test_copy_sheet_success(self):
        """Test successful sheet copying."""
        # Create workbook and add data to source sheet
        self.workbook_manager.create_workbook()
        workbook = self.workbook_manager.get_workbook()
        
        # Add some data to the default sheet
        sheet = workbook.active
        sheet['A1'] = 'Header1'
        sheet['B1'] = 'Header2'
        sheet['A2'] = 'Data1'
        sheet['B2'] = 'Data2'
        
        # Copy the sheet
        source_name = sheet.title
        new_name = "CopiedSheet"
        result = self.workbook_manager.copy_sheet(source_name, new_name)
        
        # Validate successful copy
        assert isinstance(result, OperationResult)
        assert result.success
        assert source_name in result.message
        assert new_name in result.message
        assert result.data['source_sheet'] == source_name
        assert result.data['new_sheet'] == new_name
        
        # Validate both sheets exist
        assert source_name in workbook.sheetnames
        assert new_name in workbook.sheetnames
        
        # Validate data was copied
        copied_sheet = workbook[new_name]
        assert copied_sheet['A1'].value == 'Header1'
        assert copied_sheet['B1'].value == 'Header2'
        assert copied_sheet['A2'].value == 'Data1'
        assert copied_sheet['B2'].value == 'Data2'
    
    @pytest.mark.component
    def test_copy_sheet_with_index(self):
        """Test copying sheet to specific position."""
        # Create workbook with multiple sheets
        self.workbook_manager.create_workbook()
        workbook = self.workbook_manager.get_workbook()
        self.workbook_manager.create_sheet("Sheet2")
        self.workbook_manager.create_sheet("Sheet3")
        
        # Copy first sheet to middle position
        result = self.workbook_manager.copy_sheet("Sheet", "InsertedSheet", index=1)
        
        # Validate success and position
        assert result.success
        assert workbook.sheetnames[1] == "InsertedSheet"
        assert result.data['sheet_index'] == 1
    
    @pytest.mark.component
    def test_copy_sheet_source_not_found(self):
        """Test error when source sheet doesn't exist."""
        # Create workbook
        self.workbook_manager.create_workbook()
        
        # Try to copy non-existent sheet
        result = self.workbook_manager.copy_sheet("NonExistent", "NewSheet")
        
        # Should return error
        assert isinstance(result, OperationResult)
        assert not result.success
        assert "EXCEL_SHEET_002" in result.error
        assert result.error_code == "EXCEL_SHEET_002"
        assert "NonExistent" in result.message
    
    @pytest.mark.component
    def test_copy_sheet_duplicate_name(self):
        """Test error when new sheet name already exists."""
        # Create workbook with two sheets
        self.workbook_manager.create_workbook()
        self.workbook_manager.create_sheet("ExistingSheet")
        
        # Try to copy to existing sheet name
        result = self.workbook_manager.copy_sheet("Sheet", "ExistingSheet")
        
        # Should return error
        assert isinstance(result, OperationResult)
        assert not result.success
        assert "EXCEL_SHEET_003" in result.error
        assert result.error_code == "EXCEL_SHEET_003"
        assert "already exists" in result.message.lower()
    
    @pytest.mark.component
    def test_copy_sheet_no_workbook(self):
        """Test error when no workbook is loaded."""
        # Don't create workbook
        result = self.workbook_manager.copy_sheet("Sheet", "NewSheet")
        
        # Should return error
        assert isinstance(result, OperationResult)
        assert not result.success
        assert "EXCEL_SHEET_001" in result.error
        assert result.error_code == "EXCEL_SHEET_001"
        assert "no workbook" in result.message.lower()


class TestConcurrencyManagerComponent:
    """Component tests for ConcurrencyManager that test real functionality."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.concurrency_manager = ConcurrencyManager()
    
    @pytest.mark.component
    def test_concurrency_manager_initialization(self):
        """Test ConcurrencyManager initializes correctly."""
        assert hasattr(self.concurrency_manager, 'sheet_row_counts')
        assert hasattr(self.concurrency_manager, 'row_reservations')
        assert hasattr(self.concurrency_manager, '_write_lock')
        
        assert isinstance(self.concurrency_manager.sheet_row_counts, dict)
        assert isinstance(self.concurrency_manager.row_reservations, dict)
        assert len(self.concurrency_manager.sheet_row_counts) == 0
        assert len(self.concurrency_manager.row_reservations) == 0
    
    @pytest.mark.component
    @pytest.mark.asyncio
    async def test_reserve_rows_success(self):
        """Test successful row reservation."""
        result = await self.concurrency_manager.reserve_rows(
            row_count=10,
            sheet_name="TestSheet", 
            current_max_row=5,
            agent_id="test_agent"
        )
        
        # Validate successful reservation
        assert isinstance(result, OperationResult)
        assert result.success
        assert result.data is not None
        assert "reservation_id" in result.data
        assert "start_row" in result.data
        assert "end_row" in result.data
        assert "agent_id" in result.data
        
        # Validate reservation details
        assert result.data["agent_id"] == "test_agent"
        assert result.data["end_row"] - result.data["start_row"] + 1 == 10
    
    @pytest.mark.component
    @pytest.mark.asyncio
    async def test_multiple_reservations_no_overlap(self):
        """Test that multiple reservations don't overlap."""
        # First reservation
        result1 = await self.concurrency_manager.reserve_rows(
            row_count=5,
            sheet_name="TestSheet",
            current_max_row=5,
            agent_id="agent1"
        )
        
        # Second reservation
        result2 = await self.concurrency_manager.reserve_rows(
            row_count=3,
            sheet_name="TestSheet", 
            current_max_row=5,  # Same starting point
            agent_id="agent2"
        )
        
        # Both should succeed
        assert result1.success
        assert result2.success
        
        # Ranges should not overlap
        start1, end1 = result1.data["start_row"], result1.data["end_row"]
        start2, end2 = result2.data["start_row"], result2.data["end_row"]
        
        # Second reservation should start after first ends
        assert start2 > end1
        
        # Should have different reservation IDs
        assert result1.data["reservation_id"] != result2.data["reservation_id"]
    
    @pytest.mark.component 
    def test_get_operation_status(self):
        """Test getting operation status."""
        status = self.concurrency_manager.get_operation_status()
        
        # Should return a dictionary with status information
        assert isinstance(status, dict)
        assert "active_reservations" in status
        assert "row_tracking" in status
        assert isinstance(status["active_reservations"], dict)
        assert isinstance(status["row_tracking"], dict)


class TestExcelOperationsComponent:
    """Component tests for ExcelOperations that test real functionality."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.excel_operations = ExcelOperations()
        # Create a mock workbook for testing
        from openpyxl import Workbook
        self.test_workbook = Workbook()
        self.test_sheet = self.test_workbook.active
        self.test_sheet.title = "TestSheet"
    
    @pytest.mark.component
    def test_excel_operations_initialization(self):
        """Test ExcelOperations initializes correctly."""
        assert hasattr(self.excel_operations, 'logger')
        # Add other initialization checks as needed
    
    @pytest.mark.component
    def test_get_next_available_row_info_empty_sheet(self):
        """Test getting next available row info for empty sheet."""
        result = self.excel_operations.get_next_available_row_info(
            workbook=self.test_workbook,
            sheet_name="TestSheet", 
            reserved_rows=0
        )
        
        # Should return valid result
        assert isinstance(result, OperationResult)
        assert result.success
        assert result.data is not None
        assert "next_available_row" in result.data
        assert "sheet_name" in result.data
        
        # Empty sheet should start at row 1
        assert result.data["next_available_row"] >= 1
        assert result.data["sheet_name"] == "TestSheet"
    
    @pytest.mark.component
    def test_get_next_available_row_info_with_reserved_rows(self):
        """Test getting next available row info with reserved rows."""
        result = self.excel_operations.get_next_available_row_info(
            workbook=self.test_workbook,
            sheet_name="TestSheet",
            reserved_rows=5
        )
        
        # Should account for reserved rows
        assert result.success
        assert result.data["next_available_row"] >= 1  # Should account for reserved rows in next_safe_row
    
    @pytest.mark.component
    def test_read_sheet_data_empty_sheet(self):
        """Test reading data from empty sheet."""
        result = self.excel_operations.read_sheet_data(
            workbook=self.test_workbook,
            sheet_name="TestSheet",
            start_row=1,
            max_rows=100
        )
        
        # Should return valid but empty result
        assert isinstance(result, ReadResult)
        assert result.success
        assert isinstance(result.data, list)
        assert result.rows_read >= 0  # Could be 0 for empty sheet
    
    @pytest.mark.component
    def test_read_sheet_data_nonexistent_sheet(self):
        """Test reading data from non-existent sheet."""
        result = self.excel_operations.read_sheet_data(
            workbook=self.test_workbook,
            sheet_name="NonExistentSheet",
            start_row=1,
            max_rows=100
        )
        
        # Should return error
        assert isinstance(result, ReadResult)
        assert not result.success
        assert result.error is not None
        assert "not found" in result.error.lower() or "does not exist" in result.error.lower()


class TestModelsComponent:
    """Component tests for Excel models and data structures."""
    
    @pytest.mark.component
    def test_operation_result_to_dict(self):
        """Test OperationResult serialization."""
        result = OperationResult(
            success=True,
            message="Test successful",
            operation_id="test_123",
            data={"key": "value"}
        )
        
        result_dict = result.to_dict()
        
        assert isinstance(result_dict, dict)
        assert result_dict["success"] == True
        assert result_dict["message"] == "Test successful"
        assert result_dict["operation_id"] == "test_123"
        assert "key" in result_dict  # data should be merged into result
        assert result_dict["key"] == "value"
    
    @pytest.mark.component
    def test_write_result_to_dict(self):
        """Test WriteResult serialization."""
        result = WriteResult(
            success=True,
            records_written=100,
            start_row=1,
            end_row=100,
            sheet_name="TestSheet",
            operation_id="write_123"
        )
        
        result_dict = result.to_dict()
        
        assert result_dict["success"] == True
        assert result_dict["records_written"] == 100
        assert result_dict["start_row"] == 1
        assert result_dict["end_row"] == 100
        assert result_dict["sheet_name"] == "TestSheet"
        assert result_dict["operation_id"] == "write_123"
    
    @pytest.mark.component
    def test_read_result_to_dict(self):
        """Test ReadResult serialization."""
        test_data = [["Name", "Age"], ["John", "30"], ["Jane", "25"]]
        test_headers = ["Name", "Age"]
        
        result = ReadResult(
            success=True,
            data=test_data,
            headers=test_headers,
            rows_read=2
        )
        
        result_dict = result.to_dict()
        
        assert result_dict["success"] == True
        assert result_dict["rows_read"] == 2
        assert result_dict["data"] == test_data
        assert result_dict["headers"] == test_headers


class TestExcelOperationsWriteComponent:
    """Component tests for write cell operations."""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        from agent_c_tools.tools.excel.business_logic.excel_operations import ExcelOperations
        from agent_c_tools.tools.excel.business_logic.workbook_manager import WorkbookManager
        
        self.operations = ExcelOperations()
        self.workbook_manager = WorkbookManager()
        self.workbook_manager.create_workbook()
        self.workbook = self.workbook_manager.get_workbook()
    
    @pytest.mark.component
    def test_write_cell_string(self):
        result = self.operations.write_cell(self.workbook, 'Sheet', 'A1', 'test')
        assert result.success
        assert self.workbook['Sheet']['A1'].value == 'test'
    
    @pytest.mark.component
    def test_write_cell_auto_convert_int(self):
        result = self.operations.write_cell(self.workbook, 'Sheet', 'B1', '100')
        assert result.success
        assert self.workbook['Sheet']['B1'].value == 100
        assert isinstance(self.workbook['Sheet']['B1'].value, int)
    
    @pytest.mark.component
    def test_write_cell_auto_convert_float(self):
        result = self.operations.write_cell(self.workbook, 'Sheet', 'C1', '10.5')
        assert result.success
        assert self.workbook['Sheet']['C1'].value == 10.5
    
    @pytest.mark.component
    def test_write_cell_formula(self):
        result = self.operations.write_cell(self.workbook, 'Sheet', 'D1', '=SUM(A1:C1)')
        assert result.success
        assert self.workbook['Sheet']['D1'].value == '=SUM(A1:C1)'
    
    @pytest.mark.component
    def test_write_cells_batch(self):
        result = self.operations.write_cells(self.workbook, 'Sheet', {
            'A1': 'Name',
            'B1': 'Age',
            'A2': 'Alice',
            'B2': '30'
        })
        assert result.success
        assert result.data['cells_written'] == 4
        assert self.workbook['Sheet']['A1'].value == 'Name'
        assert self.workbook['Sheet']['B2'].value == 30
    
    @pytest.mark.component
    def test_write_range_2d(self):
        result = self.operations.write_range(
            self.workbook, 'Sheet', 'A1',
            [['a', 'b'], ['c', 'd']]
        )
        assert result.success
        assert self.workbook['Sheet']['A1'].value == 'a'
        assert self.workbook['Sheet']['B1'].value == 'b'
        assert self.workbook['Sheet']['A2'].value == 'c'
        assert self.workbook['Sheet']['B2'].value == 'd'


class TestExcelFormatterComponent:
    """Component tests for ExcelFormatter business logic."""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test fixtures."""
        from agent_c_tools.tools.excel.business_logic.formatters.cell_formatter import CellFormatter
        from agent_c_tools.tools.excel.business_logic.formatters.layout_formatter import LayoutFormatter
        from agent_c_tools.tools.excel.business_logic.formatters.data_formatter import DataFormatter
        from agent_c_tools.tools.excel.business_logic.formatters.table_formatter import TableFormatter
        from agent_c_tools.tools.excel.business_logic.workbook_manager import WorkbookManager
        
        self.cell_formatter = CellFormatter()
        self.layout_formatter = LayoutFormatter()
        self.data_formatter = DataFormatter()
        self.table_formatter = TableFormatter()
        self.workbook_manager = WorkbookManager()
        self.workbook_manager.create_workbook()
        self.workbook = self.workbook_manager.get_workbook()
        
    @pytest.mark.component
    def test_format_cells_basic_success(self):
        """Test basic cell formatting with colors and fonts."""
        result = self.cell_formatter.format_cells(
            self.workbook,
            sheet_name='Sheet',
            cell_range='A1:B1',
            font_bold=True,
            font_size=12,
            bg_color='ADD8E6'
        )
        
        assert result.success
        assert 'A1:B1' in result.message
        assert result.formatted_range == 'A1:B1'
        assert result.sheet_name == 'Sheet'
        
        # Verify formatting was applied
        sheet = self.workbook['Sheet']
        assert sheet['A1'].font.bold == True
        assert sheet['A1'].font.size == 12
        assert 'ADD8E6' in str(sheet['A1'].fill.start_color.rgb)
    
    @pytest.mark.component
    def test_format_cells_single_cell(self):
        """Test formatting a single cell."""
        result = self.cell_formatter.format_cells(
            self.workbook,
            sheet_name='Sheet',
            cell_range='C3',
            font_italic=True,
            font_color='FF0000'
        )
        
        assert result.success
        assert 'C3' in result.message
        
        # Verify formatting
        sheet = self.workbook['Sheet']
        assert sheet['C3'].font.italic == True
    
    @pytest.mark.component
    def test_format_cells_alignment(self):
        """Test cell alignment formatting."""
        result = self.cell_formatter.format_cells(
            self.workbook,
            sheet_name='Sheet',
            cell_range='D1:D10',
            horizontal_align='center',
            vertical_align='top',
            wrap_text=True
        )
        
        assert result.success
        
        # Verify alignment
        sheet = self.workbook['Sheet']
        assert sheet['D1'].alignment.horizontal == 'center'
        assert sheet['D1'].alignment.vertical == 'top'
        assert sheet['D1'].alignment.wrap_text == True
    
    @pytest.mark.component
    def test_format_cells_borders(self):
        """Test cell border formatting."""
        result = self.cell_formatter.format_cells(
            self.workbook,
            sheet_name='Sheet',
            cell_range='E1:F5',
            border_style='thin',
            border_color='000000'
        )
        
        assert result.success
        
        # Verify borders
        sheet = self.workbook['Sheet']
        assert sheet['E1'].border.left.style == 'thin'
    
    @pytest.mark.component
    def test_format_cells_invalid_sheet(self):
        """Test error when sheet doesn't exist."""
        result = self.cell_formatter.format_cells(
            self.workbook,
            sheet_name='NonExistent',
            cell_range='A1'
        )
        
        assert not result.success
        assert result.error_code == 'EXCEL_FMT_002'
        assert 'NonExistent' in result.user_friendly
    
    @pytest.mark.component
    def test_format_cells_invalid_range(self):
        """Test error with invalid cell range."""
        result = self.cell_formatter.format_cells(
            self.workbook,
            sheet_name='Sheet',
            cell_range='INVALID'
        )
        
        assert not result.success
        assert result.error_code == 'EXCEL_FMT_003'
        assert 'A1' in result.recommendation
    
    @pytest.mark.component
    def test_format_cells_invalid_color(self):
        """Test error with invalid color code."""
        result = self.cell_formatter.format_cells(
            self.workbook,
            sheet_name='Sheet',
            cell_range='A1',
            bg_color='GGGGGG'
        )
        
        assert not result.success
        assert result.error_code == 'EXCEL_FMT_004'
        assert 'GGGGGG' in result.user_friendly
    
    @pytest.mark.component
    def test_format_cells_invalid_alignment(self):
        """Test error with invalid alignment."""
        result = self.cell_formatter.format_cells(
            self.workbook,
            sheet_name='Sheet',
            cell_range='A1',
            horizontal_align='invalid'
        )
        
        assert not result.success
        assert result.error_code == 'EXCEL_FMT_006'
        assert 'center' in result.recommendation
    
    @pytest.mark.component
    def test_format_cells_invalid_border(self):
        """Test error with invalid border style."""
        result = self.cell_formatter.format_cells(
            self.workbook,
            sheet_name='Sheet',
            cell_range='A1',
            border_style='invalid'
        )
        
        assert not result.success
        assert result.error_code == 'EXCEL_FMT_007'
        assert 'thin' in result.recommendation
    
    @pytest.mark.component
    def test_set_column_widths_success(self):
        """Test setting column widths."""
        result = self.layout_formatter.set_column_widths(
            self.workbook,
            sheet_name='Sheet',
            widths={'A': 15, 'B': 100, 'C': 25}
        )
        
        assert result.success
        assert result.sheet_name == 'Sheet'
        assert result.context_data['columns'] == ['A', 'B', 'C']
        
        # Verify widths were applied
        sheet = self.workbook['Sheet']
        assert sheet.column_dimensions['A'].width == 15
        assert sheet.column_dimensions['B'].width == 100
        assert sheet.column_dimensions['C'].width == 25
    
    @pytest.mark.component
    def test_set_column_widths_invalid_sheet(self):
        """Test error when sheet doesn't exist."""
        result = self.layout_formatter.set_column_widths(
            self.workbook,
            sheet_name='NonExistent',
            widths={'A': 15}
        )
        
        assert not result.success
        assert result.error_code == 'EXCEL_FMT_002'
    
    @pytest.mark.component
    def test_set_column_widths_invalid_column(self):
        """Test error with invalid column letter."""
        result = self.layout_formatter.set_column_widths(
            self.workbook,
            sheet_name='Sheet',
            widths={'1': 15}  # Invalid - should be letter
        )
        
        assert not result.success
        assert result.error_code == 'EXCEL_FMT_009'
        assert '1' in result.user_friendly
    
    @pytest.mark.component
    def test_set_column_widths_negative_width(self):
        """Test error with negative width."""
        result = self.layout_formatter.set_column_widths(
            self.workbook,
            sheet_name='Sheet',
            widths={'A': -5}
        )
        
        assert not result.success
        assert result.error_code == 'EXCEL_FMT_009'
        assert '> 0' in result.user_friendly or 'greater than 0' in result.user_friendly
    
    @pytest.mark.component
    def test_set_number_format_currency(self):
        """Test currency formatting."""
        sheet = self.workbook['Sheet']
        sheet['A1'] = 1234.56
        
        result = self.table_formatter.set_number_format(
            self.workbook,
            sheet_name='Sheet',
            cell_range='A1',
            format_code='$#,##0.00'
        )
        
        assert result.success
        assert sheet['A1'].number_format == '$#,##0.00'
    
    @pytest.mark.component
    def test_set_number_format_percentage(self):
        """Test percentage formatting."""
        result = self.table_formatter.set_number_format(
            self.workbook,
            sheet_name='Sheet',
            cell_range='B1:B10',
            format_code='0.00%'
        )
        
        assert result.success
        assert result.formatted_range == 'B1:B10'
    
    @pytest.mark.component
    def test_apply_alternating_rows(self):
        """Test alternating row colors."""
        result = self.table_formatter.apply_alternating_rows(
            self.workbook,
            sheet_name='Sheet',
            start_row=2,
            end_row=5,
            color1='FFFFFF',
            color2='F0F0F0'
        )
        
        assert result.success
        assert result.context_data['rows_formatted'] == 4
        
        sheet = self.workbook['Sheet']
        assert 'FFFFFF' in str(sheet[2][0].fill.start_color.rgb)
        assert 'F0F0F0' in str(sheet[3][0].fill.start_color.rgb)
    
    @pytest.mark.component
    def test_auto_fit_columns(self):
        """Test auto-fitting columns."""
        sheet = self.workbook['Sheet']
        sheet['A1'] = 'Short'
        sheet['B1'] = 'This is a much longer text'
        
        result = self.layout_formatter.auto_fit_columns(
            self.workbook,
            sheet_name='Sheet',
            columns=['A', 'B']
        )
        
        assert result.success
        assert len(result.context_data['columns']) == 2
        assert sheet.column_dimensions['B'].width > sheet.column_dimensions['A'].width
    
    @pytest.mark.component
    def test_format_header_row(self):
        """Test header row quick formatting."""
        sheet = self.workbook['Sheet']
        sheet['A1'] = 'Name'
        sheet['B1'] = 'Age'
        sheet['C1'] = 'City'
        
        result = self.table_formatter.format_header_row(
            self.workbook,
            sheet_name='Sheet',
            row=1
        )
        
        assert result.success
        assert 'header' in result.message.lower()
        assert sheet['A1'].font.bold == True
        assert 'ADD8E6' in str(sheet['A1'].fill.start_color.rgb)
    
    @pytest.mark.component
    def test_freeze_panes(self):
        """Test freezing panes."""
        result = self.layout_formatter.freeze_panes(
            self.workbook,
            sheet_name='Sheet',
            cell='B2'
        )
        
        assert result.success
        sheet = self.workbook['Sheet']
        assert sheet.freeze_panes == 'B2'
    
    @pytest.mark.component
    def test_merge_cells(self):
        """Test merging cells."""
        result = self.layout_formatter.merge_cells(
            self.workbook,
            sheet_name='Sheet',
            cell_range='A1:C1'
        )
        
        assert result.success
        sheet = self.workbook['Sheet']
        assert 'A1:C1' in [str(merged) for merged in sheet.merged_cells.ranges]
    
    @pytest.mark.component
    def test_set_row_heights(self):
        """Test setting row heights."""
        result = self.layout_formatter.set_row_heights(
            self.workbook,
            sheet_name='Sheet',
            heights={1: 25, 2: 15, 3: 30}
        )
        
        assert result.success
        sheet = self.workbook['Sheet']
        assert sheet.row_dimensions[1].height == 25
        assert sheet.row_dimensions[2].height == 15
        assert sheet.row_dimensions[3].height == 30
    
    @pytest.mark.component
    def test_add_hyperlink(self):
        """Test adding hyperlink."""
        result = self.data_formatter.add_hyperlink(
            self.workbook,
            sheet_name='Sheet',
            cell='A1',
            url='https://example.com',
            display_text='Example'
        )
        
        assert result.success
        sheet = self.workbook['Sheet']
        assert sheet['A1'].hyperlink is not None
        assert sheet['A1'].value == 'Example'
    
    @pytest.mark.component
    def test_add_comment(self):
        """Test adding cell comment."""
        result = self.data_formatter.add_comment(
            self.workbook,
            sheet_name='Sheet',
            cell='A1',
            comment_text='This is a note',
            author='TestUser'
        )
        
        assert result.success
        sheet = self.workbook['Sheet']
        assert sheet['A1'].comment is not None
        assert sheet['A1'].comment.text == 'This is a note'
    
    @pytest.mark.component
    def test_add_data_validation_list(self):
        """Test adding dropdown list validation."""
        result = self.data_formatter.add_data_validation(
            self.workbook,
            sheet_name='Sheet',
            cell_range='A2:A10',
            validation_type='list',
            formula1='"Yes,No,Maybe"'
        )
        
        assert result.success
        assert result.formatted_range == 'A2:A10'
    
    @pytest.mark.component
    def test_format_as_table(self):
        """Test formatting range as table."""
        sheet = self.workbook['Sheet']
        sheet['A1'] = 'Name'
        sheet['B1'] = 'Age'
        sheet['A2'] = 'John'
        sheet['B2'] = 30
        
        result = self.table_formatter.format_as_table(
            self.workbook,
            sheet_name='Sheet',
            cell_range='A1:B2',
            table_name='TestTable',
            style_name='TableStyleMedium2'
        )
        
        assert result.success
        assert result.context_data['table_name'] == 'TestTable'


if __name__ == "__main__":
    pytest.main([__file__, "-v"])