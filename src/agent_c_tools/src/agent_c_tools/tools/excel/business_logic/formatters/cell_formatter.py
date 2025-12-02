"""Cell formatting operations - colors, fonts, borders, alignment."""

from typing import Optional
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
import re

from agent_c_tools.tools.excel.models import FormattingResult
from agent_c_tools.tools.excel.business_logic.formatters.validation_helpers import (
    validate_hex_color, validate_cell_range, parse_cell_range
)


class CellFormatter:
    """Handles cell-level formatting operations."""
    
    HORIZONTAL_ALIGNMENTS = ['left', 'center', 'right', 'justify', 'distributed']
    VERTICAL_ALIGNMENTS = ['top', 'center', 'bottom', 'justify', 'distributed']
    BORDER_STYLES = ['thin', 'medium', 'thick', 'double', 'dotted', 'dashed']
    
    def format_cells(
        self,
        workbook: Workbook,
        sheet_name: str,
        cell_range: str,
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
    ) -> FormattingResult:
        """Apply formatting to cell range."""
        try:
            if sheet_name not in workbook.sheetnames:
                return FormattingResult(
                    success=False, message=f'Sheet "{sheet_name}" not found',
                    error_code='EXCEL_FMT_002', error_type='Sheet Not Found',
                    user_friendly=f'The sheet "{sheet_name}" does not exist.',
                    recommendation=f'Available: {", ".join(workbook.sheetnames)}',
                    context_data={'requested_sheet': sheet_name}
                )
            
            is_valid, error_msg = validate_cell_range(cell_range)
            if not is_valid:
                return FormattingResult(
                    success=False, message='Invalid cell range',
                    error_code='EXCEL_FMT_003', error_type='Invalid Cell Range',
                    user_friendly=error_msg,
                    recommendation='Use "A1" or "A1:B10"',
                    context_data={'requested_range': cell_range}
                )
            
            # Validate colors
            for color, name in [(font_color, 'font'), (bg_color, 'background'), (border_color, 'border')]:
                if color:
                    is_valid, error_msg = validate_hex_color(color)
                    if not is_valid:
                        return FormattingResult(
                            success=False, message=f'Invalid {name} color',
                            error_code='EXCEL_FMT_004', error_type='Invalid Color',
                            user_friendly=f'{name.capitalize()} color "{color}" invalid. {error_msg}',
                            recommendation='Use 6-char hex like "FF0000" (red)',
                            context_data={'requested_color': color}
                        )
            
            # Validate alignment
            if horizontal_align and horizontal_align not in self.HORIZONTAL_ALIGNMENTS:
                return FormattingResult(
                    success=False, message='Invalid horizontal alignment',
                    error_code='EXCEL_FMT_006', error_type='Invalid Alignment',
                    user_friendly=f'"{horizontal_align}" is not valid.',
                    recommendation=f'Valid: {", ".join(self.HORIZONTAL_ALIGNMENTS)}',
                    context_data={'requested': horizontal_align}
                )
            
            if vertical_align and vertical_align not in self.VERTICAL_ALIGNMENTS:
                return FormattingResult(
                    success=False, message='Invalid vertical alignment',
                    error_code='EXCEL_FMT_006', error_type='Invalid Alignment',
                    user_friendly=f'"{vertical_align}" is not valid.',
                    recommendation=f'Valid: {", ".join(self.VERTICAL_ALIGNMENTS)}',
                    context_data={'requested': vertical_align}
                )
            
            if border_style and border_style not in self.BORDER_STYLES:
                return FormattingResult(
                    success=False, message='Invalid border style',
                    error_code='EXCEL_FMT_007', error_type='Invalid Border',
                    user_friendly=f'"{border_style}" is not valid.',
                    recommendation=f'Valid: {", ".join(self.BORDER_STYLES)}',
                    context_data={'requested': border_style}
                )
            
            sheet = workbook[sheet_name]
            
            # Build styles
            font = Font(
                bold=font_bold, italic=font_italic,
                size=font_size or 11,
                color=font_color.lstrip('#') if font_color else None,
                name=font_name or 'Calibri'
            ) if any([font_bold, font_italic, font_size, font_color, font_name]) else None
            
            fill = PatternFill(
                start_color=bg_color.lstrip('#'),
                end_color=bg_color.lstrip('#'),
                fill_type='solid'
            ) if bg_color else None
            
            alignment = Alignment(
                horizontal=horizontal_align,
                vertical=vertical_align,
                wrap_text=wrap_text
            ) if any([horizontal_align, vertical_align, wrap_text]) else None
            
            border = Border(
                left=Side(style=border_style, color=border_color.lstrip('#') if border_color else '000000'),
                right=Side(style=border_style, color=border_color.lstrip('#') if border_color else '000000'),
                top=Side(style=border_style, color=border_color.lstrip('#') if border_color else '000000'),
                bottom=Side(style=border_style, color=border_color.lstrip('#') if border_color else '000000')
            ) if border_style else None
            
            # Apply formatting
            start_cell, end_cell = parse_cell_range(cell_range)
            
            if end_cell:
                for row in sheet[cell_range]:
                    for cell in row:
                        if font: cell.font = font
                        if fill: cell.fill = fill
                        if alignment: cell.alignment = alignment
                        if border: cell.border = border
            else:
                cell = sheet[start_cell]
                if font: cell.font = font
                if fill: cell.fill = fill
                if alignment: cell.alignment = alignment
                if border: cell.border = border
            
            applied = []
            if font_bold: applied.append('bold')
            if font_italic: applied.append('italic')
            if font_size: applied.append(f'size {font_size}')
            if font_color: applied.append(f'font #{font_color.lstrip("#")}')
            if bg_color: applied.append(f'bg #{bg_color.lstrip("#")}')
            if horizontal_align or vertical_align: applied.append('alignment')
            if wrap_text: applied.append('wrap')
            if border_style: applied.append(f'{border_style} border')
            
            return FormattingResult(
                success=True,
                message=f'Formatted {cell_range}',
                formatted_range=cell_range, sheet_name=sheet_name,
                context_data={'formats_applied': applied}
            )
            
        except Exception as e:
            return FormattingResult(
                success=False, message='Formatting failed',
                error_code='EXCEL_FMT_009', error_type='Error',
                user_friendly=f'Error formatting: {str(e)}',
                recommendation='Check range is valid',
                context_data={'error_details': str(e)}
            )

