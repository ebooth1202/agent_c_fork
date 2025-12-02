"""Shared validation utilities for Excel formatters."""

from typing import Optional, Tuple
import re


def validate_hex_color(color: str) -> Tuple[bool, Optional[str]]:
    """Validate hex color code."""
    if not color:
        return True, None
    
    color = color.lstrip('#')
    
    if len(color) != 6:
        return False, f"Must be 6 characters, got {len(color)}"
    
    if not re.match(r'^[0-9A-Fa-f]{6}$', color):
        return False, f"Must be 0-9, A-F, got '{color}'"
    
    return True, None


def validate_cell_range(cell_range: str) -> Tuple[bool, Optional[str]]:
    """Validate Excel cell range."""
    if not cell_range:
        return False, "Cell range cannot be empty"
    
    pattern = r'^[A-Z]+\d+(?::[A-Z]+\d+)?$'
    if not re.match(pattern, cell_range.upper()):
        return False, f"Invalid format: '{cell_range}'. Use 'A1' or 'A1:B10'"
    
    return True, None


def parse_cell_range(cell_range: str) -> Tuple[str, Optional[str]]:
    """Parse cell range into start and end."""
    if ':' in cell_range:
        start, end = cell_range.split(':')
        return start.strip().upper(), end.strip().upper()
    return cell_range.strip().upper(), None

