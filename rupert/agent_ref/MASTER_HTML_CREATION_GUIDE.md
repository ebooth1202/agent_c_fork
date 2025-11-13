# MASTER HTML CREATION GUIDE

**Purpose**: Complete workflow for creating interactive HTML documentation from markdown files when requested by Master Ethan.

**CRITICAL**: This workflow is ZERO TOLERANCE for deviations. Follow EXACTLY as documented.

---

## Workflow Trigger

This workflow activates when Master Ethan requests:
- "Convert to HTML"
- "Create interactive HTML"
- "Make an HTML version"
- "Generate HTML documentation"
- Any request to convert a markdown document to HTML format

---

## Step 1: Initial Response (MANDATORY)

When Master Ethan requests HTML conversion, respond:

**Template Response**:
```
I'll create an interactive HTML version with clickable TOC, Centric branding, and professional styling.

Before I proceed, I'll reference:
- //project/rupert/agent_ref/creating_html_documentation_guide.md
- //project/rupert/agent_ref/creating_interactive_html_quick_reference.md

This will use the Python script approach (NOT generate_md_viewer tool) to create a professional, self-contained HTML file.

Creating the script now...
```

**DO NOT SKIP THIS RESPONSE** - Master Ethan needs confirmation of the approach.

---

## Step 2: Reference Document Review (MANDATORY)

**YOU MUST READ THESE FILES BEFORE PROCEEDING**:
1. `//project/rupert/agent_ref/creating_html_documentation_guide.md` (comprehensive technical guide)
2. `//project/rupert/agent_ref/creating_interactive_html_quick_reference.md` (quick reference)

**Why**: These documents contain:
- Exact CSS positioning values
- JavaScript requirements
- Centric branding specifications
- Common mistakes to avoid
- Working examples

**Use `workspace_read` to review these documents** before creating the Python script.

---

## Step 3: Python Script Creation

### Script Location and Naming
- **Location**: `//project/.scratch/`
- **Naming Convention**: `create_[descriptive_name]_html.py`
- **Example**: `create_persona_positioning_html.py`

### Master Template Reference
- **Template Location**: `//project/.scratch/create_windows_setup_html.py`
- This is the TESTED, WORKING template
- Copy this structure for all HTML conversions

### Script Structure Requirements

#### Required Imports
```python
#!/usr/bin/env python3
"""
Create standalone HTML documentation with proper TOC and branding
"""
import base64
import json
```

#### 1. Logo Embedding (MANDATORY)
```python
# Read Centric logo and encode as base64
with open('logos/Centric_C_logo-01 (1).png', 'rb') as f:
    c_logo_b64 = base64.b64encode(f.read()).decode('utf-8')
```

**Critical**: Logo MUST be embedded as base64 for portability

#### 2. Markdown Content Reading
```python
# Read markdown content
with open('path/to/your/document.md', 'r', encoding='utf-8') as f:
    markdown_content = f.read()

# Escape for JavaScript (CRITICAL - prevents syntax errors)
markdown_escaped = json.dumps(markdown_content)
```

**Why json.dumps()**: Handles quotes, newlines, special characters that would break JavaScript

#### 3. HTML Template Structure
```python
html_template = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Your Document Title</title>
    
    <!-- External dependencies -->
    <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/styles/github.min.css">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/highlight.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/languages/yaml.min.js"></script>
    
    <style>
        [CSS - see section 4 below]
    </style>
</head>
<body>
    [HTML STRUCTURE - see section 5 below]
    
    <script>
        const markdownContent = {markdown_escaped};
        [JAVASCRIPT - see section 6 below]
    </script>
</body>
</html>'''

# Write output
with open('output/path/document.html', 'w', encoding='utf-8') as f:
    f.write(html_template)
```

---

## Step 4: Critical CSS Requirements

### Centric Branding Colors (EXACT VALUES REQUIRED)
```css
/* DO NOT CHANGE THESE VALUES */
--centric-purple: #2c1a5d;
--centric-gold: #fdb825;
--sidebar-bg: #f8f9fa;
--content-bg: #ffffff;
--code-bg: #f8f9fa;
--text-primary: #333;
--text-secondary: #666;
--border-light: #dee2e6;
```

### Layout Structure
```css
body {
    margin: 0;
    padding: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    display: flex;
    height: 100vh;
    overflow: hidden;
}
```

### Sidebar (EXACT SPECIFICATIONS)
```css
#sidebar {
    width: 320px;                    /* DO NOT CHANGE */
    background: #f8f9fa;
    border-right: 1px solid #ddd;
    overflow-y: auto;
    position: relative;
    flex-shrink: 0;
    transition: margin-left 0.3s;
}

#sidebar.hidden {
    margin-left: -320px;
}

#sidebar-header {
    padding: 50px 20px 20px 20px;   /* 50px top for Hide button - DO NOT CHANGE */
    background: #2c1a5d;             /* Centric purple */
    color: white;
    position: sticky;
    top: 0;
    z-index: 10;
}

#sidebar-header h2 {
    font-size: 16px;
    font-weight: 600;
    margin: 0;
}
```

**Critical**: 50px top padding leaves room for Hide button

### Hide Button (EXACT POSITIONING)
```css
#toggle-sidebar {
    position: absolute;
    top: 15px;                       /* DO NOT CHANGE */
    right: 15px;                     /* DO NOT CHANGE */
    background: rgba(255,255,255,0.2);
    border: 1px solid rgba(255,255,255,0.3);
    border-radius: 4px;
    padding: 6px 12px;
    cursor: pointer;
    font-size: 12px;
    color: white;
    z-index: 1001;
}

#toggle-sidebar:hover {
    background: rgba(255,255,255,0.3);
}
```

**Why These Values**:
- `top: 15px; right: 15px` = top-right corner of sidebar
- Does NOT overlap with document title (title starts at 50px)

### Table of Contents
```css
#toc {
    list-style: none;
    padding: 20px;
    margin: 0;
}

#toc li {
    margin: 0;
}

#toc a {
    color: #333;
    text-decoration: none;
    display: block;
    padding: 8px 12px;
    border-radius: 4px;
    transition: all 0.2s;
    font-size: 13px;
}

#toc a:hover {
    background: rgba(0,0,0,0.05);
}

#toc a.active {
    background: rgba(44, 26, 93, 0.1);  /* Light Centric purple */
    color: #2c1a5d;                     /* Centric purple */
    font-weight: 600;
    border-left: 3px solid #fdb825;     /* Centric gold accent */
    padding-left: 9px;
}

/* Heading hierarchy */
#toc .h1 {
    font-weight: 600;
    font-size: 14px;
    margin-top: 12px;
    padding-top: 12px;
    border-top: 1px solid #dee2e6;
}

#toc .h1:first-child {
    margin-top: 0;
    padding-top: 0;
    border-top: none;
}

#toc .h2 {
    margin-left: 15px;
    font-size: 13px;
}

#toc .h3 {
    margin-left: 30px;
    font-size: 12px;
    color: #666;
}
```

**Key Features**:
- Active section highlighted with purple background + gold left border
- Clear visual hierarchy (H1 > H2 > H3)
- Indentation shows nesting levels

### Content Area
```css
#content {
    flex: 1;
    overflow-y: auto;
    background: white;
    position: relative;
}

#markdown-content {
    max-width: 900px;
    margin: 0 auto;
    padding: 60px 40px;
    line-height: 1.7;
}
```

### Centric Logo (EXACT POSITIONING)
```css
#logo {
    position: fixed;
    bottom: 100px;                   /* DO NOT CHANGE - above up arrow */
    right: 40px;                     /* DO NOT CHANGE */
    opacity: 0.6;
    z-index: 998;                    /* Below up arrow (999) */
    transition: opacity 0.3s;
}

#logo:hover {
    opacity: 0.9;
}

#logo img {
    width: 55px;                     /* DO NOT CHANGE */
    height: auto;
}
```

**Critical Spacing**:
- Logo at `bottom: 100px`
- Up arrow at `bottom: 30px`
- **70px vertical separation** prevents overlap

### Up Arrow Button (EXACT POSITIONING)
```css
#back-to-top {
    position: fixed;
    bottom: 30px;                    /* DO NOT CHANGE */
    right: 30px;                     /* DO NOT CHANGE */
    background: #2c1a5d;             /* Centric purple */
    color: white;
    width: 50px;
    height: 50px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    opacity: 0;                      /* Hidden by default */
    pointer-events: none;
    transition: opacity 0.3s, transform 0.3s;
    font-size: 24px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    z-index: 999;                    /* Above logo (998) */
}

#back-to-top.visible {
    opacity: 0.8;
    pointer-events: auto;
}

#back-to-top:hover {
    opacity: 1;
    transform: translateY(-5px);
}
```

**Behavior**:
- Hidden by default (opacity: 0)
- Appears after scrolling 300px down
- z-index 999 ensures it's above logo (998)

### Content Styling

#### Headers
```css
#markdown-content h1 {
    color: #2c1a5d;                     /* Centric purple */
    border-bottom: 3px solid #fdb825;   /* Centric gold */
    padding-bottom: 12px;
    margin: 40px 0 20px 0;
    font-size: 2em;
    font-weight: 700;
}

#markdown-content h2 {
    color: #2c1a5d;
    border-bottom: 2px solid #e9ecef;
    padding-bottom: 10px;
    margin: 32px 0 16px 0;
    font-size: 1.6em;
    font-weight: 600;
}

#markdown-content h3 {
    color: #2c1a5d;
    margin: 24px 0 12px 0;
    font-size: 1.3em;
    font-weight: 600;
}
```

#### Code Blocks
```css
#markdown-content pre {
    background: #f8f9fa;
    border: 1px solid #dee2e6;
    border-left: 4px solid #fdb825;     /* Centric gold accent */
    border-radius: 6px;
    padding: 20px;
    overflow-x: auto;
    margin: 20px 0;
    font-size: 0.9em;
}

#markdown-content code {
    background: #f8f9fa;
    padding: 3px 6px;
    border-radius: 3px;
    font-family: 'Monaco', 'Courier New', monospace;
    font-size: 0.9em;
    color: #e83e8c;                     /* Pink for inline code */
}

#markdown-content pre code {
    background: none;
    padding: 0;
    color: inherit;
}
```

#### Other Elements
```css
#markdown-content p {
    margin: 16px 0;
    color: #333;
}

#markdown-content strong {
    color: #2c1a5d;                     /* Centric purple */
    font-weight: 600;
}

#markdown-content em {
    color: #666;
}

#markdown-content a {
    color: #2c1a5d;
    text-decoration: none;
    border-bottom: 1px solid rgba(44, 26, 93, 0.3);
}

#markdown-content a:hover {
    border-bottom-color: #2c1a5d;
}

#markdown-content ul, #markdown-content ol {
    margin: 16px 0;
    padding-left: 30px;
}

#markdown-content li {
    margin: 8px 0;
}

#markdown-content blockquote {
    border-left: 4px solid #fdb825;     /* Centric gold */
    padding-left: 20px;
    margin: 20px 0;
    color: #666;
    font-style: italic;
}

#markdown-content table {
    border-collapse: collapse;
    width: 100%;
    margin: 20px 0;
}

#markdown-content th, #markdown-content td {
    border: 1px solid #dee2e6;
    padding: 12px;
    text-align: left;
}

#markdown-content th {
    background: #2c1a5d;
    color: white;
    font-weight: 600;
}

#markdown-content tr:nth-child(even) {
    background: #f8f9fa;
}

#markdown-content img {
    max-width: 100%;
    height: auto;
    margin: 20px 0;
    border-radius: 6px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}
```

---

## Step 5: HTML Structure Requirements

```html
<div id="sidebar">
    <div id="sidebar-header">
        <button id="toggle-sidebar">Hide</button>
        <h2>Document Title</h2>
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
```

**Key Elements**:
- `#sidebar`: Contains header and TOC
- `#toggle-sidebar`: Hide button (positioned absolute in CSS)
- `#toc`: Empty `<ul>` that JavaScript populates
- `#markdown-content`: Empty `<div>` that JavaScript fills
- `#logo`: Centric logo (embedded base64 image)
- `#back-to-top`: Up arrow (hidden by default)

---

## Step 6: JavaScript Requirements

### Main Initialization Function
```javascript
function initPage() {
    // Wait for marked.js to load
    if (typeof marked === 'undefined') {
        setTimeout(initPage, 100);
        return;
    }
    
    // Configure marked
    marked.setOptions({
        breaks: true,
        gfm: true,
        headerIds: true
    });
    
    // Render markdown
    const html = marked.parse(markdownContent);
    document.getElementById('markdown-content').innerHTML = html;
    
    // Apply syntax highlighting
    if (typeof hljs !== 'undefined') {
        document.querySelectorAll('pre code').forEach((block) => {
            hljs.highlightElement(block);
        });
    }
    
    // Build TOC
    buildTOC();
    
    // Setup scroll handlers
    setupScrollHandlers();
    
    // Setup sidebar toggle
    setupSidebarToggle();
    
    // Setup back to top
    setupBackToTop();
}

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initPage);
} else {
    initPage();
}
```

### Build TOC Function (CRITICAL)
```javascript
function buildTOC() {
    const content = document.getElementById('markdown-content');
    const toc = document.getElementById('toc');
    const headings = content.querySelectorAll('h1, h2, h3');
    
    headings.forEach((heading, index) => {
        // Create ID if needed (slugify heading text)
        if (!heading.id) {
            heading.id = heading.textContent.trim().toLowerCase()
                .replace(/[^a-z0-9]+/g, '-')
                .replace(/(^-|-$)/g, '') + '-' + index;
        }
        
        const li = document.createElement('li');
        const a = document.createElement('a');
        a.href = '#' + heading.id;
        a.textContent = heading.textContent;
        a.className = heading.tagName.toLowerCase();  // h1, h2, or h3 class
        
        a.addEventListener('click', (e) => {
            e.preventDefault();
            heading.scrollIntoView({ behavior: 'smooth', block: 'start' });
            
            // Highlight briefly with Centric gold
            const originalBg = heading.style.backgroundColor;
            heading.style.backgroundColor = 'rgba(253,184,37,0.2)';
            setTimeout(() => {
                heading.style.backgroundColor = originalBg;
            }, 1500);
            
            // Update active state
            updateActiveTOC(a);
        });
        
        li.appendChild(a);
        toc.appendChild(li);
    });
}
```

**Key Features**:
- Automatically creates IDs for headings (slugified text + index)
- Adds click handlers for smooth scrolling
- Briefly highlights clicked heading with gold background
- Updates active TOC link

### Update Active TOC Function
```javascript
function updateActiveTOC(activeLink) {
    // Remove active class from all links
    document.querySelectorAll('#toc a').forEach(link => {
        link.classList.remove('active');
    });
    
    // Add active class to clicked/current link
    if (activeLink) {
        activeLink.classList.add('active');
        
        // Scroll TOC to show active link
        activeLink.scrollIntoView({ 
            behavior: 'smooth', 
            block: 'nearest' 
        });
    }
}
```

### Scroll Handlers Function
```javascript
function setupScrollHandlers() {
    const contentDiv = document.getElementById('content');
    const backToTop = document.getElementById('back-to-top');
    const headings = document.querySelectorAll('#markdown-content h1, #markdown-content h2, #markdown-content h3');
    
    contentDiv.addEventListener('scroll', () => {
        // Show/hide back to top button
        if (contentDiv.scrollTop > 300) {
            backToTop.classList.add('visible');
        } else {
            backToTop.classList.remove('visible');
        }
        
        // Update active TOC link based on scroll position
        let currentHeading = null;
        headings.forEach(h => {
            const rect = h.getBoundingClientRect();
            if (rect.top >= 0 && rect.top < window.innerHeight / 3) {
                currentHeading = h;
            }
        });
        
        if (currentHeading) {
            const activeLink = document.querySelector(`#toc a[href="#${currentHeading.id}"]`);
            updateActiveTOC(activeLink);
        }
    });
}
```

**Key Features**:
- Shows up arrow after scrolling 300px down
- Tracks which heading is currently visible
- Updates TOC active state automatically

### Sidebar Toggle Function
```javascript
function setupSidebarToggle() {
    const sidebar = document.getElementById('sidebar');
    const toggleBtn = document.getElementById('toggle-sidebar');
    
    toggleBtn.addEventListener('click', () => {
        sidebar.classList.toggle('hidden');
        toggleBtn.textContent = sidebar.classList.contains('hidden') ? 'Show' : 'Hide';
    });
}
```

### Back to Top Function
```javascript
function setupBackToTop() {
    const backToTop = document.getElementById('back-to-top');
    const contentDiv = document.getElementById('content');
    
    backToTop.addEventListener('click', () => {
        contentDiv.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });
}
```

---

## Step 7: Script Execution and File Paths

### Project Root Reference
**Absolute Path**: `/Users/Ebooth/Agent_C/agent_c_fork`

### Script Execution Pattern
```bash
cd /Users/Ebooth/Agent_C/agent_c_fork && python3 .scratch/create_[name]_html.py
```

**Components**:
1. `cd /Users/Ebooth/Agent_C/agent_c_fork` = Navigate to project root
2. `&&` = Chain commands (only run second if first succeeds)
3. `python3 .scratch/create_[name]_html.py` = Execute script

### Relative Path Handling
All paths in the Python script should be **relative to project root**:
```python
# Input markdown (relative to project root)
with open('rupert/agent_c/learning/learning_md_draft/my_guide.md', 'r') as f:
    markdown_content = f.read()

# Output HTML (relative to project root)
output_path = 'rupert/agent_c/learning/learning_html_final/My_Guide.html'
```

---

## Step 8: Final Deliverable Format (CRITICAL)

After creating and testing the script, present to Master Ethan in EXACTLY this format:

```
Project Root:
/Users/Ebooth/Agent_C/agent_c_fork

Execute Script:
python3 .scratch/create_[name]_html.py

Access HTML:
file:///Users/Ebooth/Agent_C/agent_c_fork/[relative/path/to/output.html]
```

### Format Rules (ZERO TOLERANCE)

**Line 1**: "Project Root:" label on its own line
**Line 2**: Absolute path to project root (for reference, Master Ethan is always in project root)
**Line 3**: Empty line
**Line 4**: "Execute Script:" label on its own line
**Line 5**: ONLY the python script command (ready to copy/paste) - NO cd command
**Line 6**: Empty line
**Line 7**: "Access HTML:" label on its own line
**Line 8**: file:// URL with absolute path (ready to copy/paste)

### Why This Format?

**Project Root**: Provides context reference - Master Ethan is always in this directory, does NOT need to cd
**Execute Script**: Single script command only - clean, copyable, no directory changes
**Access HTML**: file:// URL that Master Ethan can copy/paste directly into browser

**Master Ethan needs**:
- Clean, copyable script command (he's already in project root)
- No cd commands (unnecessary since he's always in root)
- No extra text to edit out
- Clear separation between reference info and action items

### Example Output
```
Project Root:
/Users/Ebooth/Agent_C/agent_c_fork

Execute Script:
python3 .scratch/create_persona_guide_html.py

Access HTML:
file:///Users/Ebooth/Agent_C/agent_c_fork/rupert/agent_c/learning/learning_html_final/Persona_Positioning_Guide.html
```

---

## Step 9: Testing Checklist

Before presenting final deliverable, verify:

### Layout Verification
- [ ] Sidebar is exactly 320px wide
- [ ] Sidebar header has Centric purple background (#2c1a5d)
- [ ] Document title visible in sidebar header
- [ ] Hide button is top-right (15px, 15px), NOT covering title
- [ ] TOC shows all H1, H2, H3 headings
- [ ] TOC has proper indentation (H1 → H2 → H3)

### Functionality Verification
- [ ] Clicking TOC link scrolls smoothly to section
- [ ] Clicked heading highlights briefly with gold background
- [ ] Current section highlighted in TOC as you scroll
- [ ] Hide button toggles sidebar visibility
- [ ] Up arrow appears after scrolling down 300px
- [ ] Up arrow scrolls back to top smoothly
- [ ] Active section tracking works correctly

### Branding Verification
- [ ] Centric C logo visible at bottom-right
- [ ] Logo is ABOVE up arrow (no overlap)
- [ ] Logo is 55px wide
- [ ] Logo has opacity 0.6
- [ ] Centric purple (#2c1a5d) used in headers
- [ ] Centric gold (#fdb825) used in accents and borders

### Content Verification
- [ ] All markdown rendered correctly
- [ ] Code blocks have syntax highlighting
- [ ] Code blocks have gold left border
- [ ] Inline code styled differently (pink color)
- [ ] Bold text is Centric purple
- [ ] Links work and are styled properly
- [ ] Tables render correctly (if present)
- [ ] Images display (if present)

---

## Step 10: Common Anti-Patterns (AVOID AT ALL COSTS)

### ❌ NEVER Use generate_md_viewer for Single Documents
```python
# WRONG - creates poor UI for single docs
generate_md_viewer(
    workspace_start="//project/path/document.md",
    output_filename="output.html"
)
```

**Why It Fails**:
- Does NOT create proper TOC from headings
- Only shows document title in sidebar
- Poor Hide button positioning (covers title)
- No logo placement control
- Not designed for single-document use case

### ❌ NEVER Position Logo Too Low
```css
/* WRONG - overlaps with up arrow */
#logo {
    bottom: 20px;  /* Conflicts with up arrow at 30px */
}
```

**Correct**: Logo at `bottom: 100px`, up arrow at `bottom: 30px` = 70px separation

### ❌ NEVER Cover Title with Hide Button
```css
/* WRONG - button covers title */
#toggle-sidebar {
    top: 5px;      /* Too high */
    left: 10px;    /* Wrong side */
}
```

**Correct**: `top: 15px; right: 15px` with 50px header padding

### ❌ NEVER Link to External Files
```html
<!-- WRONG - breaks when file is shared -->
<img src="../logos/logo.png">
<link rel="stylesheet" href="styles.css">
```

**Correct**: Embed everything as base64 or inline

### ❌ NEVER Forget to Escape Markdown
```python
# WRONG - breaks on quotes/newlines
html = f'const markdown = "{markdown_content}";'

# CORRECT - use json.dumps
html = f'const markdown = {json.dumps(markdown_content)};'
```

### ❌ NEVER Skip Library Load Checks
```javascript
// WRONG - assumes marked.js loaded immediately
const html = marked.parse(markdownContent);

// CORRECT - check and wait if needed
if (typeof marked === 'undefined') {
    setTimeout(initPage, 100);
    return;
}
```

### ❌ NEVER Hardcode Absolute Paths in Script
```python
# WRONG - not portable
with open('/Users/Ebooth/Agent_C/agent_c_fork/path/to/file.md', 'r') as f:

# CORRECT - relative paths (script runs from project root)
with open('path/to/file.md', 'r') as f:
```

---

## Working Examples Reference

Study these successful implementations:
- `//project/rupert/agent_c/bokf_analysis/Persona_Positioning_Complete.html`
- `//project/rupert/agent_c/bokf_analysis/Hybrid_Orchestration_Architecture.html`
- `//project/rupert/agent_c/bokf_analysis/BOKF_Replication_Framework.html`
- `//project/rupert/personal/setup_guides/Windows_Setup_Guide.html`

**To examine**:
```bash
open /Users/Ebooth/Agent_C/agent_c_fork/rupert/agent_c/bokf_analysis/Persona_Positioning_Complete.html
```

---

## Complete Script Template

**Master Template Location**: `//project/.scratch/create_windows_setup_html.py`

**To use**:
1. Copy template: `cp .scratch/create_windows_setup_html.py .scratch/create_[your_name]_html.py`
2. Edit input markdown path (~line 8)
3. Edit HTML title (~line 18)
4. Edit sidebar header text (~line 66)
5. Edit output path (~line 338)
6. Run: `python3 .scratch/create_[your_name]_html.py`

---

## Why This Approach Works

### Self-Contained
- Everything embedded (markdown, logo, styles, scripts)
- Only external dependencies: CDN libraries (marked.js, highlight.js)
- Single HTML file works anywhere

### Professional
- Centric branding throughout
- Polished UI with smooth interactions
- Proper responsive design

### Functional
- Real TOC with navigation
- Active section tracking
- Syntax highlighting
- Smooth scrolling
- Hide/show sidebar

### Maintainable
- Clear structure
- Well-documented
- Easy to update (just re-run script)

### Performant
- No server required
- Fast load times
- Efficient rendering

---

## Summary: The Complete Workflow

1. **Trigger**: Master Ethan requests HTML conversion
2. **Initial Response**: Confirm approach, reference docs
3. **Read References**: Review both reference documents
4. **Create Script**: Copy template, customize 4 lines
5. **Embed Logo**: Base64 encode Centric logo
6. **Read Markdown**: Load and escape content with json.dumps
7. **Build HTML**: Complete template with CSS/JS
8. **Test Output**: Verify all checklist items
9. **Present**: Use exact 3-line format

**Golden Rules**:
- ✅ Always use Python script approach
- ✅ Always embed logo as base64
- ✅ Always use exact CSS positioning values
- ✅ Always escape markdown with json.dumps
- ✅ Always present in exact 3-line format
- ❌ Never use generate_md_viewer for single docs
- ❌ Never modify positioning values
- ❌ Never skip testing checklist
- ❌ Never deviate from final deliverable format

---

## Questions or Issues?

If you encounter problems:
1. Compare against working examples
2. Review full documentation in `creating_html_documentation_guide.md`
3. Check template script in `.scratch/create_windows_setup_html.py`
4. Verify all paths are relative to project root
5. Confirm Centric logo path is correct
6. Test in browser before presenting to Master Ethan

**End of Master Guide**
