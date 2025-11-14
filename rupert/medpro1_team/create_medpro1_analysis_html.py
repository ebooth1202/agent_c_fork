#!/usr/bin/env python3
"""
Create standalone HTML for MedPro1 Team Analysis with Mermaid diagram support
Optimized for large documents - uses embedded markdown in script tag instead of JSON escaping
"""
import base64

# Read Centric logo and encode as base64
with open('logos/Centric_C_logo-01 (1).png', 'rb') as f:
    c_logo_b64 = base64.b64encode(f.read()).decode('utf-8')

# Read markdown content
with open('rupert/medpro1_team/medpro1_analysis.md', 'r', encoding='utf-8') as f:
    markdown_content = f.read()

# Escape any </script> tags in markdown to prevent breaking the container
markdown_content = markdown_content.replace('</script>', '<\\/script>')

# Build HTML - markdown embedded in script tag as text/markdown (much cleaner than JSON)
html_template = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MedPro1 Team Analysis - Comprehensive Deep Analysis</title>
    
    <!-- External dependencies -->
    <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/styles/github.min.css">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/highlight.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/languages/yaml.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/languages/java.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/languages/sql.min.js"></script>
    
    <!-- Mermaid for diagram rendering -->
    <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
    
    <style>
        :root {{
            --centric-purple: #2c1a5d;
            --centric-gold: #fdb825;
            --sidebar-bg: #f8f9fa;
            --content-bg: #ffffff;
            --code-bg: #f8f9fa;
            --text-primary: #333;
            --text-secondary: #666;
            --border-light: #dee2e6;
        }}
        
        * {{
            box-sizing: border-box;
        }}
        
        body {{
            margin: 0;
            padding: 0;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            display: flex;
            height: 100vh;
            overflow: hidden;
        }}
        
        /* Sidebar */
        #sidebar {{
            width: 320px;
            background: var(--sidebar-bg);
            border-right: 1px solid var(--border-light);
            overflow-y: auto;
            position: relative;
            flex-shrink: 0;
            transition: margin-left 0.3s;
        }}
        
        #sidebar.hidden {{
            margin-left: -320px;
        }}
        
        #sidebar-header {{
            padding: 50px 20px 20px 20px;
            background: var(--centric-purple);
            color: white;
            position: sticky;
            top: 0;
            z-index: 10;
        }}
        
        #sidebar-header h2 {{
            font-size: 16px;
            font-weight: 600;
            margin: 0;
            line-height: 1.4;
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
            z-index: 1001;
        }}
        
        #toggle-sidebar:hover {{
            background: rgba(255,255,255,0.3);
        }}
        
        /* Table of Contents */
        #toc {{
            list-style: none;
            padding: 20px;
            margin: 0;
        }}
        
        #toc li {{
            margin: 0;
        }}
        
        #toc a {{
            color: var(--text-primary);
            text-decoration: none;
            display: block;
            padding: 8px 12px;
            border-radius: 4px;
            transition: all 0.2s;
            font-size: 13px;
            line-height: 1.4;
        }}
        
        #toc a:hover {{
            background: rgba(0,0,0,0.05);
        }}
        
        #toc a.active {{
            background: rgba(44, 26, 93, 0.1);
            color: var(--centric-purple);
            font-weight: 600;
            border-left: 3px solid var(--centric-gold);
            padding-left: 9px;
        }}
        
        /* Heading hierarchy */
        #toc .h1 {{
            font-weight: 600;
            font-size: 14px;
            margin-top: 12px;
            padding-top: 12px;
            border-top: 1px solid var(--border-light);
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
            color: var(--text-secondary);
        }}
        
        #toc .h4 {{
            margin-left: 45px;
            font-size: 11px;
            color: var(--text-secondary);
        }}
        
        /* Content area */
        #content {{
            flex: 1;
            overflow-y: auto;
            background: var(--content-bg);
            position: relative;
        }}
        
        #markdown-content {{
            max-width: 1000px;
            margin: 0 auto;
            padding: 60px 40px;
            line-height: 1.7;
        }}
        
        /* Centric logo */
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
        
        /* Back to top button */
        #back-to-top {{
            position: fixed;
            bottom: 30px;
            right: 30px;
            background: var(--centric-purple);
            color: white;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            opacity: 0;
            pointer-events: none;
            transition: opacity 0.3s, transform 0.3s;
            font-size: 24px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            z-index: 999;
        }}
        
        #back-to-top.visible {{
            opacity: 0.8;
            pointer-events: auto;
        }}
        
        #back-to-top:hover {{
            opacity: 1;
            transform: translateY(-5px);
        }}
        
        /* Content styling */
        #markdown-content h1 {{
            color: var(--centric-purple);
            border-bottom: 3px solid var(--centric-gold);
            padding-bottom: 12px;
            margin: 40px 0 20px 0;
            font-size: 2em;
            font-weight: 700;
        }}
        
        #markdown-content h2 {{
            color: var(--centric-purple);
            border-bottom: 2px solid #e9ecef;
            padding-bottom: 10px;
            margin: 32px 0 16px 0;
            font-size: 1.6em;
            font-weight: 600;
        }}
        
        #markdown-content h3 {{
            color: var(--centric-purple);
            margin: 24px 0 12px 0;
            font-size: 1.3em;
            font-weight: 600;
        }}
        
        #markdown-content h4 {{
            color: var(--centric-purple);
            margin: 20px 0 10px 0;
            font-size: 1.1em;
            font-weight: 600;
        }}
        
        #markdown-content p {{
            margin: 16px 0;
            color: var(--text-primary);
        }}
        
        #markdown-content strong {{
            color: var(--centric-purple);
            font-weight: 600;
        }}
        
        #markdown-content em {{
            color: var(--text-secondary);
        }}
        
        #markdown-content a {{
            color: var(--centric-purple);
            text-decoration: none;
            border-bottom: 1px solid rgba(44, 26, 93, 0.3);
        }}
        
        #markdown-content a:hover {{
            border-bottom-color: var(--centric-purple);
        }}
        
        #markdown-content ul, #markdown-content ol {{
            margin: 16px 0;
            padding-left: 30px;
        }}
        
        #markdown-content li {{
            margin: 8px 0;
        }}
        
        #markdown-content blockquote {{
            border-left: 4px solid var(--centric-gold);
            padding-left: 20px;
            margin: 20px 0;
            color: var(--text-secondary);
            font-style: italic;
        }}
        
        /* Code blocks */
        #markdown-content pre {{
            background: var(--code-bg);
            border: 1px solid var(--border-light);
            border-left: 4px solid var(--centric-gold);
            border-radius: 6px;
            padding: 20px;
            overflow-x: auto;
            margin: 20px 0;
            font-size: 0.9em;
        }}
        
        #markdown-content code {{
            background: var(--code-bg);
            padding: 3px 6px;
            border-radius: 3px;
            font-family: 'Monaco', 'Courier New', monospace;
            font-size: 0.9em;
            color: #e83e8c;
        }}
        
        #markdown-content pre code {{
            background: none;
            padding: 0;
            color: inherit;
        }}
        
        /* Tables */
        #markdown-content table {{
            border-collapse: collapse;
            width: 100%;
            margin: 20px 0;
            font-size: 0.95em;
        }}
        
        #markdown-content th, #markdown-content td {{
            border: 1px solid var(--border-light);
            padding: 12px;
            text-align: left;
        }}
        
        #markdown-content th {{
            background: var(--centric-purple);
            color: white;
            font-weight: 600;
        }}
        
        #markdown-content tr:nth-child(even) {{
            background: var(--code-bg);
        }}
        
        #markdown-content img {{
            max-width: 100%;
            height: auto;
            margin: 20px 0;
            border-radius: 6px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        /* Mermaid diagrams */
        .mermaid {{
            background: white;
            padding: 20px;
            margin: 20px 0;
            border: 1px solid var(--border-light);
            border-radius: 6px;
            overflow-x: auto;
            min-height: 100px;
            display: block !important;
        }}
        
        .mermaid svg {{
            max-width: 100%;
            height: auto;
        }}
        
        /* Responsive */
        @media (max-width: 768px) {{
            #sidebar {{
                width: 280px;
            }}
            
            #markdown-content {{
                padding: 40px 20px;
            }}
            
            #logo {{
                bottom: 80px;
                right: 20px;
            }}
            
            #logo img {{
                width: 40px;
            }}
        }}
        
        /* Loading indicator */
        .loading {{
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            font-size: 18px;
            color: var(--centric-purple);
            z-index: 9999;
        }}
    </style>
</head>
<body>
    <div class="loading">Loading MedPro1 Analysis...</div>
    
    <div id="sidebar">
        <div id="sidebar-header">
            <button id="toggle-sidebar">Hide</button>
            <h2>MedPro1 Team Analysis</h2>
        </div>
        <ul id="toc"></ul>
    </div>
    
    <div id="content">
        <div id="markdown-content"></div>
        <div id="logo">
            <img src="data:image/png;base64,{c_logo_b64}" alt="Centric Logo">
        </div>
        <div id="back-to-top">↑</div>
    </div>
    
    <!-- Markdown content embedded as text (much cleaner than JSON escaping) -->
    <script id="markdown-source" type="text/markdown">
{markdown_content}
    </script>
    
    <script>
        // Read markdown from embedded script tag
        const markdownContent = document.getElementById('markdown-source').textContent;
        
        // Initialize Mermaid
        mermaid.initialize({{
            startOnLoad: false,
            theme: 'default',
            securityLevel: 'loose',
            flowchart: {{
                useMaxWidth: true,
                htmlLabels: true,
                curve: 'basis'
            }},
            sequence: {{
                useMaxWidth: true,
                actorMargin: 50
            }},
            gantt: {{
                useMaxWidth: true
            }}
        }});
        
        function initPage() {{
            // Wait for marked.js to load
            if (typeof marked === 'undefined') {{
                setTimeout(initPage, 100);
                return;
            }}
            
            // Configure marked with Mermaid support
            marked.setOptions({{
                breaks: true,
                gfm: true,
                headerIds: true,
                mangle: false,
                headerPrefix: 'heading-'
            }});
            
            // Custom renderer for Mermaid code blocks
            const renderer = new marked.Renderer();
            const originalCodeRenderer = renderer.code.bind(renderer);
            
            renderer.code = function(code, language) {{
                if (language === 'mermaid') {{
                    return '<div class="mermaid">' + code + '</div>';
                }}
                return originalCodeRenderer(code, language);
            }};
            
            marked.use({{ renderer }});
            
            // Render markdown
            const html = marked.parse(markdownContent);
            document.getElementById('markdown-content').innerHTML = html;
            
            // Remove loading indicator
            const loading = document.querySelector('.loading');
            if (loading) loading.remove();
            
            // Apply syntax highlighting
            if (typeof hljs !== 'undefined') {{
                document.querySelectorAll('pre code:not(.mermaid)').forEach((block) => {{
                    hljs.highlightElement(block);
                }});
            }}
            
            // Render Mermaid diagrams (with delay to ensure DOM is ready)
            setTimeout(() => {{
                const mermaidDivs = document.querySelectorAll('.mermaid');
                console.log('Found', mermaidDivs.length, 'Mermaid diagrams');
                if (mermaidDivs.length > 0) {{
                    try {{
                        mermaid.run({{
                            nodes: Array.from(mermaidDivs)
                        }}).then(() => {{
                            console.log('Mermaid diagrams rendered successfully');
                        }}).catch(err => {{
                            console.error('Mermaid rendering error:', err);
                        }});
                    }} catch(e) {{
                        console.error('Mermaid error:', e);
                    }}
                }} else {{
                    console.log('No mermaid diagrams found');
                }}
            }}, 100);
            
            // Build TOC (support H1-H4)
            buildTOC();
            
            // Setup scroll handlers
            setupScrollHandlers();
            
            // Setup sidebar toggle
            setupSidebarToggle();
            
            // Setup back to top
            setupBackToTop();
        }}
        
        function buildTOC() {{
            const content = document.getElementById('markdown-content');
            const toc = document.getElementById('toc');
            const headings = content.querySelectorAll('h1, h2, h3, h4');
            
            headings.forEach((heading, index) => {{
                // Create ID if needed
                if (!heading.id) {{
                    heading.id = 'heading-' + heading.textContent.trim().toLowerCase()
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
                    const originalBg = heading.style.backgroundColor;
                    heading.style.backgroundColor = 'rgba(253,184,37,0.2)';
                    setTimeout(() => {{
                        heading.style.backgroundColor = originalBg;
                    }}, 1500);
                    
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
                activeLink.scrollIntoView({{ 
                    behavior: 'smooth', 
                    block: 'nearest' 
                }});
            }}
        }}
        
        function setupScrollHandlers() {{
            const contentDiv = document.getElementById('content');
            const backToTop = document.getElementById('back-to-top');
            const headings = document.querySelectorAll('#markdown-content h1, #markdown-content h2, #markdown-content h3, #markdown-content h4');
            
            contentDiv.addEventListener('scroll', () => {{
                // Show/hide back to top
                if (contentDiv.scrollTop > 300) {{
                    backToTop.classList.add('visible');
                }} else {{
                    backToTop.classList.remove('visible');
                }}
                
                // Update active TOC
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
        }}
        
        function setupSidebarToggle() {{
            const sidebar = document.getElementById('sidebar');
            const toggleBtn = document.getElementById('toggle-sidebar');
            
            toggleBtn.addEventListener('click', () => {{
                sidebar.classList.toggle('hidden');
                toggleBtn.textContent = sidebar.classList.contains('hidden') ? 'Show' : 'Hide';
            }});
        }}
        
        function setupBackToTop() {{
            const backToTop = document.getElementById('back-to-top');
            const contentDiv = document.getElementById('content');
            
            backToTop.addEventListener('click', () => {{
                contentDiv.scrollTo({{
                    top: 0,
                    behavior: 'smooth'
                }});
            }});
        }}
        
        // Initialize when DOM is ready
        if (document.readyState === 'loading') {{
            document.addEventListener('DOMContentLoaded', initPage);
        }} else {{
            initPage();
        }}
    </script>
</body>
</html>'''

# Write output
output_path = 'rupert/medpro1_team/medpro1_analysis.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"✓ HTML created successfully: {output_path}")
print(f"✓ Using clean embedded markdown approach (no JSON escaping)")
print(f"✓ Markdown embedded in <script type='text/markdown'> tag")
print(f"✓ Much smaller and more readable HTML output")
print(f"✓ Document size: {len(markdown_content):,} characters")
print(f"✓ Mermaid diagram support enabled")
print(f"✓ Supports H1-H4 headings in TOC")
