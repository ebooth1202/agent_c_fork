#!/usr/bin/env python3
"""
WCP Enhanced Viewer Generator

Execute from project root:
cd /Users/Ebooth/Agent_C/agent_c_fork && python3 ifi/html_scripts/create_wcp_enhanced_viewer.py

Output: ifi/wcp_enhanced_viewer.html
"""

import os
import base64

# Paths - get script directory and go up to project root
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '../..'))
INPUT_HTML = os.path.join(PROJECT_ROOT, "ifi", "wcp_complete_requirements_viewer.html")
# Logo is in logos directory (at project root)
LOGO_DIR = os.path.join(PROJECT_ROOT, "logos")
LOGO_PATH = os.path.join(LOGO_DIR, "Centric_C_logo-01 (1).png")
OUTPUT_HTML = os.path.join(PROJECT_ROOT, "ifi", "wcp_enhanced_viewer.html")

def encode_logo_to_base64(logo_path):
    """Convert logo image to base64 string"""
    with open(logo_path, 'rb') as f:
        return base64.b64encode(f.read()).decode('utf-8')

def enhance_viewer():
    """Add logo and back-to-top button to existing working viewer"""
    
    print("Reading working viewer...")
    with open(INPUT_HTML, 'r', encoding='utf-8') as f:
        html_content = f.read()
    
    print(f"Project root: {PROJECT_ROOT}")
    print(f"Logo directory: {LOGO_DIR}")
    print(f"Logo path: {LOGO_PATH}")
    print(f"Logo file exists: {os.path.exists(LOGO_PATH)}")
    
    if not os.path.exists(LOGO_PATH):
        print(f"ERROR: Logo file not found at {LOGO_PATH}")
        print(f"Files in logo directory: {os.listdir(LOGO_DIR) if os.path.exists(LOGO_DIR) else 'Directory does not exist'}")
        return
    
    logo_base64 = encode_logo_to_base64(LOGO_PATH)
    
    # CSS to add (logo and back-to-top button)
    additional_css = """
        /* Logo */
        #logo {
            position: fixed;
            bottom: 100px;
            right: 40px;
            opacity: 0.6;
            z-index: 998;
            transition: opacity 0.3s;
        }
        
        #logo:hover {
            opacity: 0.9;
        }
        
        #logo img {
            width: 55px;
            height: auto;
        }
        
        /* Back to Top Button */
        #back-to-top {
            position: fixed;
            bottom: 30px;
            right: 30px;
            background: var(--indigo);
            color: white;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            font-size: 24px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            z-index: 999;
            opacity: 0;
            transition: opacity 0.3s, background 0.3s;
        }
        
        #back-to-top.visible {
            opacity: 1;
        }
        
        #back-to-top:hover {
            background: var(--gold);
            color: var(--indigo);
        }
"""
    
    # Update title in navigation to just "Overview"
    html_content = html_content.replace('"📊 Overview & Methodology"', '"📊 Overview"')
    
    # HTML elements to add before </body>
    additional_html = f"""
    <!-- Logo -->
    <div id="logo">
        <img src="data:image/png;base64,{logo_base64}" alt="Centric Logo"/>
    </div>

    <!-- Back to Top -->
    <div id="back-to-top" onclick="document.getElementById('content').scrollTo({{top: 0, behavior: 'smooth'}})">
        ↑
    </div>
    
    <!-- Back to Top Visibility Script -->
    <script>
    document.getElementById('content').addEventListener('scroll', function() {{
        const backToTop = document.getElementById('back-to-top');
        if (this.scrollTop > 300) {{
            backToTop.classList.add('visible');
        }} else {{
            backToTop.classList.remove('visible');
        }}
    }});
    </script>
"""
    
    print("Adding logo and back-to-top CSS...")
    # Insert additional CSS before </style> tag
    html_content = html_content.replace('</style>', additional_css + '\n    </style>')
    
    print("Adding logo and back-to-top HTML elements...")
    # Insert additional HTML before </body> tag
    html_content = html_content.replace('</body>', additional_html + '\n</body>')
    
    print(f"Writing enhanced viewer to {OUTPUT_HTML}...")
    with open(OUTPUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("✅ Enhanced viewer created successfully!")
    print(f"   Output: {OUTPUT_HTML}")
    print(f"   Access: file://{OUTPUT_HTML}")

if __name__ == "__main__":
    enhance_viewer()
