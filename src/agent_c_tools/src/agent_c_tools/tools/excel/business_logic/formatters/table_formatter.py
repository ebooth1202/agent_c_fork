"""Table and styling formatters - tables, alternating rows, number formats, headers."""

from typing import Optional
from openpyxl import Workbook
from openpyxl.styles import PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

from agent_c_tools.tools.excel.models import FormattingResult
from agent_c_tools.tools.excel.business_logic.formatters.validation_helpers import (
    validate_cell_range, validate_hex_color, parse_cell_range
)
from agent_c_tools.tools.excel.business_logic.formatters.cell_formatter import CellFormatter


class TableFormatter:
    """Handles table and styling operations."""
    
    def __init__(self):
        self.cell_formatter = CellFormatter()
    
    def set_number_format(
        self, workbook: Workbook, sheet_name: str,
        cell_range: str, format_code: str
    ) -> FormattingResult:
        """Apply number formatting."""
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
                    user_friendly=error_msg, recommendation='Use "A1" or "A1:B10"'
                )
            
            if not format_code:
                return FormattingResult(
                    success=False, message='Format code required',
                    error_code='EXCEL_FMT_008', error_type='Missing Format',
                    user_friendly='Must provide a format code.',
                    recommendation='Use "$#,##0.00", "0%", "mm/dd/yyyy"'
                )
            
            sheet = workbook[sheet_name]
            start_cell, end_cell = parse_cell_range(cell_range)
            
            if end_cell:
                for row in sheet[cell_range]:
                    for cell in row:
                        cell.number_format = format_code
            else:
                sheet[start_cell].number_format = format_code
            
            return FormattingResult(
                success=True, message=f'Applied format to {cell_range}',
                formatted_range=cell_range, sheet_name=sheet_name,
                context_data={'format_code': format_code}
            )
        except Exception as e:
            return FormattingResult(
                success=False, message='Number format failed',
                error_code='EXCEL_FMT_008', error_type='Error',
                user_friendly=f'Error: {str(e)}',
                context_data={'error_details': str(e)}
            )
    
    def apply_alternating_rows(
        self, workbook: Workbook, sheet_name: str,
        start_row: int, end_row: Optional[int],
        color1: str, color2: str
    ) -> FormattingResult:
        """Apply alternating row colors."""
        try:
            if sheet_name not in workbook.sheetnames:
                return FormattingResult(
                    success=False, message=f'Sheet "{sheet_name}" not found',
                    error_code='EXCEL_FMT_002', error_type='Sheet Not Found',
                    user_friendly=f'Sheet "{sheet_name}" does not exist.',
                    recommendation=f'Available: {", ".join(workbook.sheetnames)}'
                )
            
            for color, name in [(color1, 'color1'), (color2, 'color2')]:
                is_valid, error_msg = validate_hex_color(color)
                if not is_valid:
                    return FormattingResult(
                        success=False, message=f'Invalid {name}',
                        error_code='EXCEL_FMT_004', error_type='Invalid Color',
                        user_friendly=f'{name} "{color}" invalid. {error_msg}',
                        recommendation='Use 6-char hex'
                    )
            
            sheet = workbook[sheet_name]
            
            if end_row is None:
                end_row = sheet.max_row
            
            if start_row < 1:
                return FormattingResult(
                    success=False, message='Invalid start_row',
                    error_code='EXCEL_FMT_009', error_type='Invalid Row',
                    user_friendly=f'Start row must be >= 1, got {start_row}',
                    recommendation='Use 1-based row numbers'
                )
            
            fill1 = PatternFill(start_color=color1.lstrip('#'), end_color=color1.lstrip('#'), fill_type='solid')
            fill2 = PatternFill(start_color=color2.lstrip('#'), end_color=color2.lstrip('#'), fill_type='solid')
            
            rows_formatted = 0
            for row_idx in range(start_row, end_row + 1):
                fill = fill1 if (row_idx - start_row) % 2 == 0 else fill2
                for cell in sheet[row_idx]:
                    cell.fill = fill
                rows_formatted += 1
            
            return FormattingResult(
                success=True, message=f'Formatted {rows_formatted} alternating rows',
                sheet_name=sheet_name,
                context_data={'rows_formatted': rows_formatted}
            )
        except Exception as e:
            return FormattingResult(
                success=False, message='Alternating rows failed',
                error_code='EXCEL_FMT_009', error_type='Error',
                user_friendly=f'Error: {str(e)}',
                context_data={'error_details': str(e)}
            )
    
    def format_as_table(
        self, workbook: Workbook, sheet_name: str,
        cell_range: str, table_name: str,
        style_name: str = 'TableStyleMedium2'
    ) -> FormattingResult:
        """Format range as Excel table."""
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
                    user_friendly=error_msg, recommendation='Use "A1:D10" with headers'
                )
            
            if ':' not in cell_range:
                return FormattingResult(
                    success=False, message='Range required',
                    error_code='EXCEL_FMT_003', error_type='Invalid Range',
                    user_friendly='Table needs multiple cells.',
                    recommendation='Use "A1:D10"'
                )
            
            if not table_name:
                return FormattingResult(
                    success=False, message='Table name required',
                    error_code='EXCEL_FMT_009', error_type='Missing Name',
                    user_friendly='Must provide unique table name.',
                    recommendation='Use "SalesTable" or "DataTable1"'
                )
            
            sheet = workbook[sheet_name]
            
            tab = Table(displayName=table_name, ref=cell_range)
            style = TableStyleInfo(
                name=style_name, showFirstColumn=False,
                showLastColumn=False, showRowStripes=True, showColumnStripes=False
            )
            tab.tableStyleInfo = style
            sheet.add_table(tab)
            
            return FormattingResult(
                success=True, message=f'Formatted as table "{table_name}"',
                sheet_name=sheet_name, formatted_range=cell_range,
                context_data={'table_name': table_name, 'style': style_name}
            )
        except Exception as e:
            return FormattingResult(
                success=False, message='Table format failed',
                error_code='EXCEL_FMT_009', error_type='Error',
                user_friendly=f'Error: {str(e)}',
                recommendation='Check table name is unique',
                context_data={'error_details': str(e)}
            )
    
    def format_header_row(
        self, workbook: Workbook, sheet_name: str, row: int = 1,
        bg_color: str = 'ADD8E6', font_bold: bool = True,
        font_size: int = 11, horizontal_align: str = 'center'
    ) -> FormattingResult:
        """Quick header row formatting."""
        try:
            if sheet_name not in workbook.sheetnames:
                return FormattingResult(
                    success=False, message=f'Sheet "{sheet_name}" not found',
                    error_code='EXCEL_FMT_002', error_type='Sheet Not Found',
                    user_friendly=f'Sheet "{sheet_name}" does not exist.',
                    recommendation=f'Available: {", ".join(workbook.sheetnames)}'
                )
            
            sheet = workbook[sheet_name]
            max_col = sheet.max_column
            cell_range = f'A{row}:{get_column_letter(max_col)}{row}'
            
            result = self.cell_formatter.format_cells(
                workbook=workbook, sheet_name=sheet_name, cell_range=cell_range,
                font_bold=font_bold, font_size=font_size,
                bg_color=bg_color, horizontal_align=horizontal_align
            )
            
            if result.success:
                result.message = f'Formatted header row {row}'
            
            return result
        except Exception as e:
            return FormattingResult(
                success=False, message='Header format failed',
                error_code='EXCEL_FMT_009', error_type='Error',
                user_friendly=f'Error: {str(e)}',
                context_data={'error_details': str(e)}
            )

