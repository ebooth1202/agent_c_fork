# Office to Markdown Conversion

You have access to tools that convert office documents into markdown format.

## Supported File Types

- **Word**: .docx, .doc
- **PowerPoint**: .pptx, .ppt
- **Excel**: .xlsx, .xls
- **PDF**: .pdf
- **HTML**: .html, .htm

## When to Use

Use `office_to_markdown.convert_office_to_markdown` when:
- User wants to view or analyze content from office documents
- User needs to extract text from PDFs or presentations
- User wants markdown versions of office files for version control
- User needs to compare or edit office document content

Use `office_to_markdown.get_conversion_info` to:
- Answer questions about supported file types
- Check conversion capabilities

## Best Practices

1. **Verify File Type**: Check that the file extension is supported before conversion
2. **Output Path**: Always specify a clear output path with `.md` extension
3. **Workspace**: Default to the same workspace as input if output workspace not specified
4. **Error Handling**: If conversion fails, explain to user what file types are supported
5. **File Size**: Be aware that large files (especially PDFs) may take time to convert

## Example Usage

```
User: "Convert my report.docx to markdown"
Assistant: I'll convert your Word document to markdown.
Tool: office_to_markdown.convert_office_to_markdown(
  input_workspace="uploads",
  input_path="report.docx",
  output_path="report.md"
)
```

## Notes

- Converted markdown will preserve document structure (headings, lists, tables)
- Excel files are converted to markdown tables
- PDF conversion quality depends on the PDF structure (text-based vs scanned)
- Images in documents may not be preserved in the markdown output
