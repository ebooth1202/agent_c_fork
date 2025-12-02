"""Layout formatting - columns, rows, freeze, merge."""

from typing import Optional, Dict, List
from openpyxl import Workbook
from openpyxl.utils import get_column_letter, column_index_from_string
import re

from agent_c_tools.tools.excel.models import FormattingResult
from agent_c_tools.tools.excel.business_logic.formatters.validation_helpers import validate_cell_range


class LayoutFormatter:
    """Handles layout formatting operations."""
    
    def set_column_widths(self, workbook: Workbook, sheet_name: str, widths: Dict[str, float]) -> FormattingResult:
        """Set column widths."""
        try:
            if sheet_name not in workbook.sheetnames:
                return FormattingResult(
                    success=False, message=f'Sheet "{sheet_name}" not found',
                    error_code='EXCEL_FMT_002', error_type='Sheet Not Found',
                    user_friendly=f'Sheet "{sheet_name}" does not exist.',
                    recommendation=f'Available: {", ".join(workbook.sheetnames)}'
                )
            
            if not widths:
                return FormattingResult(
                    success=False, message='No widths provided',
                    error_code='EXCEL_FMT_009', error_type='Invalid Input',
                    user_friendly='Must provide at least one column width.',
                    recommendation='Use {"A": 15, "B": 100}'
                )
            
            for col, width in widths.items():
                if not re.match(r'^[A-Z]+$', col.upper()):
                    return FormattingResult(
                        success=False, message=f'Invalid column: {col}',
                        error_code='EXCEL_FMT_009', error_type='Invalid Column',
                        user_friendly=f'"{col}" is not valid. Use A, B, C, etc.',
                        recommendation='Valid: A-Z, AA-ZZ, AAA-ZZZ'
                    )
                if width <= 0:
                    return FormattingResult(
                        success=False, message=f'Invalid width for {col}',
                        error_code='EXCEL_FMT_009', error_type='Invalid Width',
                        user_friendly=f'Width must be > 0, got {width}',
                        recommendation='Use positive numbers (8-100)'
                    )
            
            sheet = workbook[sheet_name]
            for col, width in widths.items():
                sheet.column_dimensions[col.upper()].width = width
            
            return FormattingResult(
                success=True, message=f'Set {len(widths)} column widths',
                sheet_name=sheet_name,
                context_data={'columns': list(widths.keys()), 'widths': widths}
            )
        except Exception as e:
            return FormattingResult(
                success=False, message='Failed to set widths',
                error_code='EXCEL_FMT_009', error_type='Error',
                user_friendly=f'Error: {str(e)}',
                context_data={'error_details': str(e)}
            )
    
    def set_row_heights(self, workbook: Workbook, sheet_name: str, heights: Dict[int, float]) -> FormattingResult:
        """Set row heights."""
        try:
            if sheet_name not in workbook.sheetnames:
                return FormattingResult(
                    success=False, message=f'Sheet "{sheet_name}" not found',
                    error_code='EXCEL_FMT_002', error_type='Sheet Not Found',
                    user_friendly=f'Sheet "{sheet_name}" does not exist.',
                    recommendation=f'Available: {", ".join(workbook.sheetnames)}'
                )
            
            if not heights:
                return FormattingResult(
                    success=False, message='No heights provided',
                    error_code='EXCEL_FMT_009', error_type='Invalid Input',
                    user_friendly='Must provide at least one row height.',
                    recommendation='Use {1: 25, 2: 15}'
                )
            
            for row_num, height in heights.items():
                if row_num < 1:
                    return FormattingResult(
                        success=False, message=f'Invalid row: {row_num}',
                        error_code='EXCEL_FMT_009', error_type='Invalid Row',
                        user_friendly=f'Row must be >= 1, got {row_num}',
                        recommendation='Use 1-based row numbers'
                    )
                if height <= 0:
                    return FormattingResult(
                        success=False, message=f'Invalid height for row {row_num}',
                        error_code='EXCEL_FMT_009', error_type='Invalid Height',
                        user_friendly=f'Height must be > 0, got {height}',
                        recommendation='Use positive numbers (15-100)'
                    )
            
            sheet = workbook[sheet_name]
            for row_num, height in heights.items():
                sheet.row_dimensions[row_num].height = height
            
            return FormattingResult(
                success=True, message=f'Set {len(heights)} row heights',
                sheet_name=sheet_name,
                context_data={'rows': list(heights.keys()), 'heights': heights}
            )
        except Exception as e:
            return FormattingResult(
                success=False, message='Failed to set heights',
                error_code='EXCEL_FMT_009', error_type='Error',
                user_friendly=f'Error: {str(e)}',
                context_data={'error_details': str(e)}
            )
    
    def auto_fit_columns(self, workbook: Workbook, sheet_name: str, columns: Optional[List[str]] = None) -> FormattingResult:
        """Auto-fit columns to content."""
        try:
            if sheet_name not in workbook.sheetnames:
                return FormattingResult(
                    success=False, message=f'Sheet "{sheet_name}" not found',
                    error_code='EXCEL_FMT_002', error_type='Sheet Not Found',
                    user_friendly=f'Sheet "{sheet_name}" does not exist.',
                    recommendation=f'Available: {", ".join(workbook.sheetnames)}'
                )
            
            sheet = workbook[sheet_name]
            
            if columns is None:
                max_col = sheet.max_column
                columns = [get_column_letter(i) for i in range(1, max_col + 1)]
            
            adjusted = {}
            for col_letter in columns:
                try:
                    col_idx = column_index_from_string(col_letter)
                    max_length = 0
                    
                    for row in sheet.iter_rows(min_col=col_idx, max_col=col_idx):
                        for cell in row:
                            if cell.value:
                                max_length = max(max_length, len(str(cell.value)))
                    
                    width = min(max(max_length + 2, 8), 100)
                    sheet.column_dimensions[col_letter].width = width
                    adjusted[col_letter] = width
                except:
                    pass
            
            return FormattingResult(
                success=True, message=f'Auto-fitted {len(adjusted)} columns',
                sheet_name=sheet_name,
                context_data={'columns': list(adjusted.keys()), 'widths': adjusted}
            )
        except Exception as e:
            return FormattingResult(
                success=False, message='Auto-fit failed',
                error_code='EXCEL_FMT_009', error_type='Error',
                user_friendly=f'Error: {str(e)}',
                context_data={'error_details': str(e)}
            )
    
    def freeze_panes(self, workbook: Workbook, sheet_name: str, cell: str = 'A2') -> FormattingResult:
        """Freeze panes at cell."""
        try:
            if sheet_name not in workbook.sheetnames:
                return FormattingResult(
                    success=False, message=f'Sheet "{sheet_name}" not found',
                    error_code='EXCEL_FMT_002', error_type='Sheet Not Found',
                    user_friendly=f'Sheet "{sheet_name}" does not exist.',
                    recommendation=f'Available: {", ".join(workbook.sheetnames)}'
                )
            
            is_valid, error_msg = validate_cell_range(cell)
            if not is_valid:
                return FormattingResult(
                    success=False, message='Invalid cell',
                    error_code='EXCEL_FMT_003', error_type='Invalid Cell',
                    user_friendly=error_msg,
                    recommendation='Use "A2" to freeze row 1, "B2" for row 1 + column A'
                )
            
            sheet = workbook[sheet_name]
            sheet.freeze_panes = cell
            
            return FormattingResult(
                success=True, message=f'Froze panes at {cell}',
                sheet_name=sheet_name,
                context_data={'freeze_cell': cell}
            )
        except Exception as e:
            return FormattingResult(
                success=False, message='Freeze failed',
                error_code='EXCEL_FMT_009', error_type='Error',
                user_friendly=f'Error: {str(e)}',
                context_data={'error_details': str(e)}
            )
    
    def merge_cells(self, workbook: Workbook, sheet_name: str, cell_range: str) -> FormattingResult:
        """Merge cell range."""
        try:
            if sheet_name not in workbook.sheetnames:
                return FormattingResult(
                    success=False, message=f'Sheet "{sheet_name}" not found',
                    error_code='EXCEL_FMT_002', error_type='Sheet Not Found',
                    user_friendly=f'Sheet "{sheet_name}" does not exist.',
                    recommendation=f'Available: {", ".join(workbook.sheetnames)}'
                )
            
            is_valid, error_msg = validate_cell_range(cell_range)
            if not is_valid:
                return FormattingResult(
                    success=False, message='Invalid range',
                    error_code='EXCEL_FMT_003', error_type='Invalid Range',
                    user_friendly=error_msg,
                    recommendation='Use "A1:C1" to merge cells'
                )
            
            if ':' not in cell_range:
                return FormattingResult(
                    success=False, message='Range required',
                    error_code='EXCEL_FMT_003', error_type='Invalid Range',
                    user_friendly='Need at least 2 cells to merge.',
                    recommendation='Use "A1:C1" or "A1:A3"'
                )
            
            sheet = workbook[sheet_name]
            sheet.merge_cells(cell_range)
            
            return FormattingResult(
                success=True, message=f'Merged {cell_range}',
                sheet_name=sheet_name, formatted_range=cell_range
            )
        except Exception as e:
            return FormattingResult(
                success=False, message='Merge failed',
                error_code='EXCEL_FMT_009', error_type='Error',
                user_friendly=f'Error: {str(e)}',
                recommendation='Check range is valid and not already merged',
                context_data={'error_details': str(e)}
            )

