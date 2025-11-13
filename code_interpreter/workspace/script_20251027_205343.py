
import os
import sys

# Set up input/output paths
INPUT_DIR = "/input"
OUTPUT_DIR = "/output"

# Add input files info
input_files = []

# Redirect stdout to capture print statements
from io import StringIO
stdout = StringIO()
sys.stdout = stdout

try:
    # Execute user code
    #!/usr/bin/env python3
    import base64
    import json
    import sys
    
    print("Python version:", sys.version)
    print("Working directory:", os.getcwd())
    print("\nAttempting to create HTML files...")
    
    # Try without logo first
    markdown_content = """# Why This 6-Agent Team Design?
    
    Test content
    """
    
    markdown_escaped = json.dumps(markdown_content)
    
    print("Markdown escaped successfully")
    print(f"Length: {len(markdown_escaped)} characters")
    
    html = f"""<!DOCTYPE html>
    <html>
    <head><title>Test</title></head>
    <body>
    <script>const md = {markdown_escaped};</script>
    <p>Test</p>
    </body>
    </html>"""
    
    print("\nHTML template created")
    print(f"HTML length: {len(html)} characters")
    
    # Write test file
    with open('test.html', 'w') as f:
        f.write(html)
        
    print("✅ Test HTML written successfully")
except Exception as e:
    print(f"Error executing code: {str(e)}", file=sys.stderr)

# Restore stdout and get output
sys.stdout = sys.__stdout__
output = stdout.getvalue()
print(output)  # Print to actual stdout for container capture
