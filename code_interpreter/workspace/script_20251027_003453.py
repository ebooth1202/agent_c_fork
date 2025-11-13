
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
    
    # Read Centric logo
    with open('logos/Centric_C_logo-01 (1).png', 'rb') as f:
        c_logo_b64 = base64.b64encode(f.read()).decode('utf-8')
    
    # Read markdown content
    with open('ifm/OPTIMIZATION_COMPLETE.md', 'r', encoding='utf-8') as f:
        markdown_content = f.read()
    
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
        <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/languages/bash.min.js"></script>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/languages/python.min.js"></script>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/languages/yaml.min.js"></script>
        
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
                transition: all 0.2s;
            }}
            
            #toggle-sidebar:hover {{
                background: rgba(255,255,255,0.3);
            }}
            
            #toc {{
                list-style: none;
                padding: 20px;
            }}
            
            #toc li {{
                margin: 0;
            }}
            
            #toc a {{
                color: #333;
                text-decoration: none;
                display: block;
                padding: 8px 12px;
                border-radius: 4px;
                transition: all 0.2s;
                font-size: 13px;
            }}
            
            #toc a:hover {{
                background: #e9ecef;
                transform: translateX(3px);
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
                padding-top: 12px;
                border-top: 1px solid #dee2e6;
            }}
            
            #toc .h1:first-child {{
                margin-top: 0;
                padding-top: 0;
                border-top: none;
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
                scroll-behavior: smooth;
            }}
            
            #markdown-content {{
                max-width: 900px;
            }}
            
            #markdown-content h1 {{
                color: #2c1a5d;
                border-bottom: 3px solid #fdb825;
                padding-bottom: 12px;
                margin: 40px 0 20px 0;
                font-size: 2em;
            }}
            
            #markdown-content h2 {{
                color: #2c1a5d;
                border-bottom: 2px solid #e9ecef;
                padding-bottom: 10px;
                margin: 32px 0 16px 0;
                font-size: 1.6em;
            }}
            
            #markdown-content h3 {{
                color: #2c1a5d;
                margin: 24px 0 12px 0;
                font-size: 1.3em;
            }}
            
            #markdown-content h4 {{
                color: #555;
                margin: 20px 0 10px 0;
                font-size: 1.1em;
                font-weight: 600;
            }}
            
            #markdown-content code {{
                background: #f8f9fa;
                padding: 3px 6px;
                border-radius: 3px;
                font-family: 'Monaco', 'Courier New', monospace;
                font-size: 0.9em;
                color: #e83e8c;
            }}
            
            #markdown-content pre {{
                background: #f8f9fa;
                border: 1px solid #dee2e6;
                border-left: 4px solid #fdb825;
                border-radius: 6px;
                padding: 20px;
                overflow-x: auto;
                margin: 20px 0;
            }}
            
            #markdown-content pre code {{
                background: none;
                padding: 0;
                color: inherit;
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
                text-align: left;
                font-weight: 600;
            }}
            
            #markdown-content table td {{
                padding: 12px;
                border-bottom: 1px solid #dee2e6;
            }}
            
            #markdown-content table tr:hover {{
                background: #f8f9fa;
            }}
            
            #markdown-content ul, #markdown-content ol {{
                margin: 16px 0 16px 30px;
            }}
            
            #markdown-content li {{
                margin: 8px 0;
            }}
            
            #markdown-content p {{
                margin: 16px 0;
            }}
            
            #markdown-content strong {{
                color: #2c1a5d;
                font-weight: 600;
            }}
            
            #markdown-content blockquote {{
                border-left: 4px solid #fdb825;
                padding-left: 20px;
                margin: 20px 0;
                color: #666;
                font-style: italic;
            }}
            
            #markdown-content hr {{
                border: none;
                border-top: 2px solid #e9ecef;
                margin: 40px 0;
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
                transition: opacity 0.3s, transform 0.3s;
                font-size: 24px;
                box-shadow: 0 4px 12px rgba(0,0,0,0.15);
                z-index: 999;
            }}
            
            #back-to-top.visible {{
                opacity: 0.8;
            }}
            
            #back-to-top:hover {{
                opacity: 1;
                transform: translateY(-4px);
                box-shadow: 0 6px 16px rgba(0,0,0,0.2);
            }}
            
            #logo {{
                position: fixed;
                bottom: 100px;
                right: 40px;
                opacity: 0.6;
                z-index: 998;
                transition: opacity 0.3s;
            }}
            
            #logo:hover {{
                opacity: 0.9;
            }}
            
            #logo img {{
                width: 55px;
                height: auto;
            }}
            
            body.sidebar-hidden #sidebar {{
                margin-left: -320px;
            }}
            
            body.sidebar-hidden #content {{
                margin-left: 0;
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
        
        <div id="logo">
            <img src="data:image/png;base64,{c_logo_b64}" alt="Centric Consulting">
        </div>
        
        <script>
            // Embedded markdown content
            const markdownContent = {markdown_escaped};
            
            // Wait for marked.js to load
            function initPage() {{
                if (typeof marked === 'undefined') {{
                    setTimeout(initPage, 100);
                    return;
                }}
                
                // Configure marked
                marked.setOptions({{
                    breaks: true,
                    gfm: true
                }});
                
                // Render markdown
                const html = marked.parse(markdownContent);
                document.getElementById('markdown-content').innerHTML = html;
                
                // Apply syntax highlighting
                if (typeof hljs !== 'undefined') {{
                    document.querySelectorAll('pre code').forEach((block) => {{
                        hljs.highlightElement(block);
                    }});
                }}
                
                // Build TOC
                buildTOC();
                
                // Setup scroll handlers
                setupScrollHandlers();
            }}
            
            function buildTOC() {{
                const content = document.getElementById('markdown-content');
                const toc = document.getElementById('toc');
                const headings = content.querySelectorAll('h1, h2, h3');
                
                headings.forEach((heading, index) => {{
                    // Create ID if needed
                    if (!heading.id) {{
                        heading.id = heading.textContent.trim().toLowerCase()
                            .replace(/[^a-z0-9]+/g, '-')
                            .replace(/(^-|-$)/g, '') + '-' + index;
                    }}
                    
                    const li = document.createElement('li');
                    const a = document.createElement('a');
                    a.href = '#' + heading.id;
                    a.textContent = heading.textContent;
                    a.className = heading.tagName.toLowerCase();
                    
                    a.addEventListener('click', (e) => {{
                        e.preventDefault();
                        heading.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
                        
                        // Highlight briefly
                        const orig = heading.style.backgroundColor;
                        heading.style.backgroundColor = 'rgba(253,184,37,0.2)';
                        setTimeout(() => heading.style.backgroundColor = orig, 1500);
                        
                        // Update active
                        updateActiveTOC(a);
                    }});
                    
                    li.appendChild(a);
                    toc.appendChild(li);
                }});
            }}
            
            function updateActiveTOC(activeLink) {{
                document.querySelectorAll('#toc a').forEach(link => {{
                    link.classList.remove('active');
                }});
                if (activeLink) {{
                    activeLink.classList.add('active');
                }}
            }}
            
            function setupScrollHandlers() {{
                const contentDiv = document.getElementById('content');
                const backToTop = document.getElementById('back-to-top');
                const headings = document.querySelectorAll('#markdown-content h1, #markdown-content h2, #markdown-content h3');
                
                // Back to top button
                contentDiv.addEventListener('scroll', () => {{
                    if (contentDiv.scrollTop > 300) {{
                        backToTop.classList.add('visible');
                    }} else {{
                        backToTop.classList.remove('visible');
                    }}
                    
                    // Update active TOC link
                    let currentHeading = null;
                    headings.forEach(h => {{
                        const rect = h.getBoundingClientRect();
                        if (rect.top >= 0 && rect.top < window.innerHeight / 3) {{
                            currentHeading = h;
                        }}
                    }});
                    
                    if (currentHeading) {{
                        const activeLink = document.querySelector(`#toc a[href="#${{currentHeading.id}}"]`);
                        updateActiveTOC(activeLink);
                    }}
                }});
                
                backToTop.addEventListener('click', () => {{
                    contentDiv.scrollTo({{ top: 0, behavior: 'smooth' }});
                }});
            }}
            
            // Toggle sidebar
            document.getElementById('toggle-sidebar').addEventListener('click', () => {{
                document.body.classList.toggle('sidebar-hidden');
                const btn = document.getElementById('toggle-sidebar');
                btn.textContent = document.body.classList.contains('sidebar-hidden') ? 'Show' : 'Hide';
            }});
            
            // Initialize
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
    print(f"   - Full clickable table of contents in sidebar")
    print(f"   - Hide button properly positioned (top-right of sidebar)")
    print(f"   - Centric logo positioned away from up arrow (bottom-right, higher)")
    print(f"   - All markdown content embedded")
    print(f"   - Code syntax highlighting included")
    print(f"   - Smooth scrolling and active section highlighting")
    print(f"   - Table styling for team optimization results")
except Exception as e:
    print(f"Error executing code: {str(e)}", file=sys.stderr)

# Restore stdout and get output
sys.stdout = sys.__stdout__
output = stdout.getvalue()
print(output)  # Print to actual stdout for container capture
