# Excel Tools

Comprehensive Excel manipulation toolset for data operations, formatting, and multi-agent workflows.

## Capabilities

### Workbook Management
- Create, load, and save Excel workbooks
- Multi-sheet support with sheet creation and copying
- UNC path support for workspace integration

### Data Operations
- **Append records** - Add data to end of sheet (safe for concurrent use)
- **Write cells** - Update specific cells individually or in batches
- **Write ranges** - Write 2D arrays to cell ranges
- **Read data** - Extract data with optional row ranges and headers
- **Auto-conversion** - Strings convert to numbers automatically
- **Formula support** - Write Excel formulas (e.g., `=SUM(A1:A10)`)

### Formatting
- **Cell formatting** - Colors, fonts, borders, alignment
- **Column/row sizing** - Set widths/heights or auto-fit to content
- **Number formats** - Currency, percentages, dates, custom formats
- **Headers** - Quick professional header styling
- **Alternating rows** - Zebra striping for readability
- **Tables** - Apply Excel table styles with built-in filtering

### Advanced Features
- **Freeze panes** - Lock header rows/columns when scrolling
- **Merge cells** - Combine cells for titles and labels
- **Hyperlinks** - Add clickable links to cells
- **Comments** - Add cell notes and annotations
- **Data validation** - Dropdown lists, number ranges, date constraints

### Multi-Agent Coordination
- **Row reservations** - Reserve row ranges to prevent write conflicts
- **Append-only safety** - Multiple agents can append data concurrently
- **Next available row** - Coordinate write positions across agents
- **Operation tracking** - Monitor long-running operations

### Performance
- **Chunked processing** - Handle thousands to millions of records efficiently
- **Memory management** - Automatic caching for large datasets (>35k tokens)
- **Progress tracking** - Real-time updates for long operations
- **Cancellation support** - Graceful handling of cancelled operations

## Example Usage

### Basic Workflow
```python
# Create and populate
await excel.create_workbook()
await excel.append_records(
    records=[{"Name": "Alice", "Age": 30}, {"Name": "Bob", "Age": 25}],
    headers=["Name", "Age"]
)

# Format
await excel.format_header_row()
await excel.set_column_widths(widths={"A": 20, "B": 12})
await excel.format_cells(cell_range="B2:B3", format_code="0")

# Save
await excel.save_workbook(path="//workspace/output/people.xlsx")
```

### Update Existing File
```python
# Load and modify
await excel.load_workbook(path="//workspace/data/report.xlsx")
await excel.write_cell(cell="A1", value="Updated Report Title")
await excel.write_cells(cells={"C5": 100, "C6": "=C5*1.1", "D5": "Updated"})
await excel.save_workbook(path="//workspace/data/report.xlsx")
```

### Multi-Agent Coordination
```python
# Agent reserves rows
reservation = await excel.reserve_rows(row_count=100, agent_id="agent_1")

# Agent writes to reserved space
await excel.write_to_reservation(
    reservation_id=reservation["reservation_id"],
    records=processed_data
)
```

### Professional Formatting
```python
# Create formatted report
await excel.create_workbook()
await excel.append_records(records=sales_data, headers=["Product", "Sales", "Growth"])
await excel.format_header_row(bg_color="4472C4", font_size=12)
await excel.set_number_format(cell_range="B2:B100", format_code="$#,##0.00")
await excel.set_number_format(cell_range="C2:C100", format_code="0.0%")
await excel.apply_alternating_rows(start_row=2, color1="FFFFFF", color2="F2F2F2")
await excel.freeze_panes(cell="A2")
```

## Error Codes

### Data Operations (EXCEL_DATA_xxx)
- `EXCEL_DATA_001` - Sheet not found
- `EXCEL_DATA_002` - Write operation failed
- `EXCEL_DATA_003` - Invalid cell reference

### Sheet Operations (EXCEL_SHEET_xxx)
- `EXCEL_SHEET_001` - No workbook loaded
- `EXCEL_SHEET_002` - Sheet not found
- `EXCEL_SHEET_003` - Sheet name conflict
- `EXCEL_SHEET_004` - Copy operation failed
- `EXCEL_SHEET_005` - General sheet error

### Formatting (EXCEL_FMT_xxx)
- `EXCEL_FMT_002` - Sheet not found
- `EXCEL_FMT_003` - Invalid cell range
- `EXCEL_FMT_004` - Invalid color code
- `EXCEL_FMT_006` - Invalid alignment
- `EXCEL_FMT_007` - Invalid border style
- `EXCEL_FMT_008` - Invalid number format
- `EXCEL_FMT_009` - General formatting error

## Dependencies

- `openpyxl` - Excel file manipulation
- `WorkspaceTools` - File I/O operations

## Architecture

```
excel/
├── tool.py - Tool interface (thin delegation layer)
├── business_logic/
│   ├── workbook_manager.py - Workbook lifecycle management
│   ├── concurrency_manager.py - Multi-agent coordination
│   ├── excel_operations.py - Data read/write operations
│   └── formatters/
│       ├── cell_formatter.py - Cell-level formatting
│       ├── layout_formatter.py - Columns, rows, freeze, merge
│       ├── data_formatter.py - Validation, comments, hyperlinks
│       └── table_formatter.py - Tables, alternating rows, headers
├── models.py - Data models and results
└── tests/ - Comprehensive test suite
```

## Thread Safety

- Write operations protected by async locks
- Row reservations use atomic operations
- Memory caching is thread-safe
- Safe for concurrent multi-agent use
