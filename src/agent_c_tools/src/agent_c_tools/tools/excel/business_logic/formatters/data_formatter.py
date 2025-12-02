"""Data-related formatting - hyperlinks, comments, validation."""

from typing import Optional
from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.comments import Comment
from openpyxl.worksheet.datavalidation import DataValidation

from agent_c_tools.tools.excel.models import FormattingResult
from agent_c_tools.tools.excel.business_logic.formatters.validation_helpers import validate_cell_range


class DataFormatter:
    """Handles data-related formatting operations."""
    
    def add_hyperlink(
        self, workbook: Workbook, sheet_name: str, cell: str,
        url: str, display_text: Optional[str] = None
    ) -> FormattingResult:
        """Add hyperlink to cell."""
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
                    user_friendly=error_msg, recommendation='Use "A1"'
                )
            
            if ':' in cell:
                return FormattingResult(
                    success=False, message='Single cell required',
                    error_code='EXCEL_FMT_003', error_type='Invalid Cell',
                    user_friendly='Hyperlinks only work on single cells.',
                    recommendation='Use "A1" not "A1:B1"'
                )
            
            if not url:
                return FormattingResult(
                    success=False, message='URL required',
                    error_code='EXCEL_FMT_009', error_type='Missing URL',
                    user_friendly='Must provide a URL.',
                    recommendation='Use "https://example.com"'
                )
            
            sheet = workbook[sheet_name]
            cell_obj = sheet[cell]
            cell_obj.hyperlink = url
            
            if display_text:
                cell_obj.value = display_text
            elif not cell_obj.value:
                cell_obj.value = url
            
            cell_obj.font = Font(color="0000FF", underline="single")
            
            return FormattingResult(
                success=True, message=f'Added hyperlink to {cell}',
                sheet_name=sheet_name, formatted_range=cell,
                context_data={'cell': cell, 'url': url}
            )
        except Exception as e:
            return FormattingResult(
                success=False, message='Hyperlink failed',
                error_code='EXCEL_FMT_009', error_type='Error',
                user_friendly=f'Error: {str(e)}',
                context_data={'error_details': str(e)}
            )
    
    def add_comment(
        self, workbook: Workbook, sheet_name: str, cell: str,
        comment_text: str, author: str = 'User'
    ) -> FormattingResult:
        """Add comment to cell."""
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
                    user_friendly=error_msg, recommendation='Use "A1"'
                )
            
            if ':' in cell:
                return FormattingResult(
                    success=False, message='Single cell required',
                    error_code='EXCEL_FMT_003', error_type='Invalid Cell',
                    user_friendly='Comments only work on single cells.',
                    recommendation='Use "A1"'
                )
            
            if not comment_text:
                return FormattingResult(
                    success=False, message='Text required',
                    error_code='EXCEL_FMT_009', error_type='Missing Text',
                    user_friendly='Must provide comment text.',
                    recommendation='Provide text for the comment'
                )
            
            sheet = workbook[sheet_name]
            cell_obj = sheet[cell]
            cell_obj.comment = Comment(comment_text, author)
            
            return FormattingResult(
                success=True, message=f'Added comment to {cell}',
                sheet_name=sheet_name, formatted_range=cell,
                context_data={'cell': cell, 'author': author}
            )
        except Exception as e:
            return FormattingResult(
                success=False, message='Comment failed',
                error_code='EXCEL_FMT_009', error_type='Error',
                user_friendly=f'Error: {str(e)}',
                context_data={'error_details': str(e)}
            )
    
    def add_data_validation(
        self, workbook: Workbook, sheet_name: str, cell_range: str,
        validation_type: str, formula1: Optional[str] = None,
        formula2: Optional[str] = None, operator: Optional[str] = None,
        allow_blank: bool = True, show_dropdown: bool = True,
        error_title: Optional[str] = None, error_message: Optional[str] = None
    ) -> FormattingResult:
        """Add data validation."""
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
                    user_friendly=error_msg, recommendation='Use "A2:A100"'
                )
            
            valid_types = ['list', 'whole', 'decimal', 'date', 'time', 'textLength', 'custom']
            if validation_type not in valid_types:
                return FormattingResult(
                    success=False, message='Invalid type',
                    error_code='EXCEL_FMT_009', error_type='Invalid Type',
                    user_friendly=f'"{validation_type}" is not valid.',
                    recommendation=f'Valid: {", ".join(valid_types)}'
                )
            
            sheet = workbook[sheet_name]
            
            dv = DataValidation(
                type=validation_type, formula1=formula1, formula2=formula2,
                operator=operator, allow_blank=allow_blank,
                showDropDown=not show_dropdown if validation_type == 'list' else None
            )
            
            if error_title:
                dv.error = error_message or 'Invalid value'
                dv.errorTitle = error_title
                dv.showErrorMessage = True
            
            sheet.add_data_validation(dv)
            dv.add(cell_range)
            
            return FormattingResult(
                success=True, message=f'Added validation to {cell_range}',
                sheet_name=sheet_name, formatted_range=cell_range,
                context_data={'type': validation_type, 'formula1': formula1}
            )
        except Exception as e:
            return FormattingResult(
                success=False, message='Validation failed',
                error_code='EXCEL_FMT_009', error_type='Error',
                user_friendly=f'Error: {str(e)}',
                context_data={'error_details': str(e)}
            )

