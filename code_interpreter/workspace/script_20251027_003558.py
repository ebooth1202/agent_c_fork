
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
    """
    Create standalone HTML for IFI Team Optimization Complete
    """
    import base64
    import json
    
    # Read Centric logo - try different paths
    logo_path = None
    for path in ['logos/Centric_C_logo-01 (1).png', '../logos/Centric_C_logo-01 (1).png', 'Centric_C_logo-01 (1).png']:
        try:
            with open(path, 'rb') as f:
                c_logo_b64 = base64.b64encode(f.read()).decode('utf-8')
            logo_path = path
            print(f"✅ Found logo at: {path}")
            break
        except:
            continue
    
    if not logo_path:
        print("⚠️  Logo not found, using placeholder")
        c_logo_b64 = ""
    
    # Read markdown content
    with open('ifm/OPTIMIZATION_COMPLETE.md', 'r', encoding='utf-8') as f:
        markdown_content = f.read()
    
    print(f"✅ Read markdown content: {len(markdown_content)} characters")
    
    # Escape for JavaScript
    markdown_escaped = json.dumps(markdown_content)
    
    html_template = f'''<!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>IFI Team Optimization - Complete</title>
        
        <!-- Marked.js for markdown rendering -->
        <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
        
        <!-- Highlight.js for code syntax highlighting -->
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/styles/github.min.css">
        <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/highlight.min.js"></script>
        
        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}
            
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                line-height: 1.6;
                color: #333;
                display: flex;
                height: 100vh;
                overflow: hidden;
            }}
            
            #sidebar {{
                width: 320px;
                background: #f8f9fa;
                border-right: 1px solid #ddd;
                overflow-y: auto;
                position: relative;
                flex-shrink: 0;
            }}
            
            #sidebar-header {{
                padding: 50px 20px 20px 20px;
                background: #2c1a5d;
                color: white;
                position: sticky;
                top: 0;
                z-index: 10;
            }}
            
            #sidebar-header h2 {{
                font-size: 16px;
                font-weight: 600;
                margin: 0;
            }}
            
            #toggle-sidebar {{
                position: absolute;
                top: 15px;
                right: 15px;
                background: rgba(255,255,255,0.2);
                border: 1px solid rgba(255,255,255,0.3);
                border-radius: 4px;
                padding: 6px 12px;
                cursor: pointer;
                font-size: 12px;
                color: white;
            }}
            
            #toc {{
                list-style: none;
                padding: 20px;
            }}
            
            #toc a {{
                color: #333;
                text-decoration: none;
                display: block;
                padding: 8px 12px;
                border-radius: 4px;
                font-size: 13px;
            }}
            
            #toc a:hover {{
                background: #e9ecef;
            }}
            
            #toc a.active {{
                background: rgba(44, 26, 93, 0.1);
                color: #2c1a5d;
                font-weight: 600;
                border-left: 3px solid #fdb825;
            }}
            
            #toc .h1 {{
                font-weight: 600;
                font-size: 14px;
                margin-top: 12px;
            }}
            
            #toc .h2 {{
                margin-left: 15px;
                font-size: 13px;
            }}
            
            #toc .h3 {{
                margin-left: 30px;
                font-size: 12px;
                color: #666;
            }}
            
            #content {{
                flex: 1;
                overflow-y: auto;
                padding: 40px 80px;
            }}
            
            #markdown-content h1 {{
                color: #2c1a5d;
                border-bottom: 3px solid #fdb825;
                padding-bottom: 12px;
                margin: 40px 0 20px 0;
            }}
            
            #markdown-content h2 {{
                color: #2c1a5d;
                border-bottom: 2px solid #e9ecef;
                padding-bottom: 10px;
                margin: 32px 0 16px 0;
            }}
            
            #markdown-content table {{
                border-collapse: collapse;
                width: 100%;
                margin: 20px 0;
            }}
            
            #markdown-content table th {{
                background: #2c1a5d;
                color: white;
                padding: 12px;
            }}
            
            #markdown-content table td {{
                padding: 12px;
                border-bottom: 1px solid #dee2e6;
            }}
            
            #back-to-top {{
                position: fixed;
                bottom: 30px;
                right: 30px;
                background: #2c1a5d;
                color: white;
                width: 50px;
                height: 50px;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                cursor: pointer;
                opacity: 0;
                font-size: 24px;
            }}
            
            #back-to-top.visible {{
                opacity: 0.8;
            }}
        </style>
    </head>
    <body>
        <div id="sidebar">
            <div id="sidebar-header">
                <button id="toggle-sidebar">Hide</button>
                <h2>IFI Team Optimization</h2>
            </div>
            <ul id="toc"></ul>
        </div>
        
        <div id="content">
            <div id="markdown-content"></div>
        </div>
        
        <div id="back-to-top">↑</div>
        
        <script>
            const markdownContent = {markdown_escaped};
            
            function initPage() {{
                if (typeof marked === 'undefined') {{
                    setTimeout(initPage, 100);
                    return;
                }}
                
                marked.setOptions({{ breaks: true, gfm: true }});
                document.getElementById('markdown-content').innerHTML = marked.parse(markdownContent);
                buildTOC();
                setupScrollHandlers();
            }}
            
            function buildTOC() {{
                const content = document.getElementById('markdown-content');
                const toc = document.getElementById('toc');
                const headings = content.querySelectorAll('h1, h2, h3');
                
                headings.forEach((heading, index) => {{
                    if (!heading.id) {{
                        heading.id = heading.textContent.trim().toLowerCase()
                            .replace(/[^a-z0-9]+/g, '-') + '-' + index;
                    }}
                    
                    const li = document.createElement('li');
                    const a = document.createElement('a');
                    a.href = '#' + heading.id;
                    a.textContent = heading.textContent;
                    a.className = heading.tagName.toLowerCase();
                    
                    a.addEventListener('click', (e) => {{
                        e.preventDefault();
                        heading.scrollIntoView({{ behavior: 'smooth' }});
                    }});
                    
                    li.appendChild(a);
                    toc.appendChild(li);
                }});
            }}
            
            function setupScrollHandlers() {{
                const contentDiv = document.getElementById('content');
                const backToTop = document.getElementById('back-to-top');
                
                contentDiv.addEventListener('scroll', () => {{
                    if (contentDiv.scrollTop > 300) {{
                        backToTop.classList.add('visible');
                    }} else {{
                        backToTop.classList.remove('visible');
                    }}
                }});
                
                backToTop.addEventListener('click', () => {{
                    contentDiv.scrollTo({{ top: 0, behavior: 'smooth' }});
                }});
            }}
            
            document.getElementById('toggle-sidebar').addEventListener('click', () => {{
                document.getElementById('sidebar').style.display = 
                    document.getElementById('sidebar').style.display === 'none' ? 'block' : 'none';
            }});
            
            if (document.readyState === 'loading') {{
                document.addEventListener('DOMContentLoaded', initPage);
            }} else {{
                initPage();
            }}
        </script>
    </body>
    </html>'''
    
    # Write the file
    output_path = 'ifm/IFI_Team_Optimization_Complete.html'
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_template)
    
    print(f"✅ Standalone HTML created: {output_path}")
    print(f"   - Clickable table of contents")
    print(f"   - Markdown rendering")
    print(f"   - Table styling")
    print(f"   - Back to top button")
    print(f"   - Smooth scrolling")
except Exception as e:
    print(f"Error executing code: {str(e)}", file=sys.stderr)

# Restore stdout and get output
sys.stdout = sys.__stdout__
output = stdout.getvalue()
print(output)  # Print to actual stdout for container capture
