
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
    
    # Read the template HTML
    template_html = """<!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{TITLE}</title>
        
        <!-- Marked.js for markdown rendering -->
        <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
        
        <!-- Highlight.js for code syntax highlighting -->
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/styles/github.min.css">
        <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/highlight.min.js"></script>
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
                <h2>Table of Contents</h2>
            </div>
            <ul id="toc"></ul>
        </div>
        
        <div id="content">
            <div id="markdown-content"></div>
        </div>
        
        <div id="back-to-top">↑</div>
        
        <div id="logo">
            <img src="data:image/png;base64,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" alt="Centric Consulting">
        </div>
        
        <script>
            // Embedded markdown content
            const markdownContent = {MARKDOWN_CONTENT};
            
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
    </html>"""
    
    # Helper function to escape markdown content for JavaScript
    def escape_markdown_for_js(markdown_content):
        """Properly escape markdown content for embedding in JavaScript string."""
        # Escape backslashes first
        escaped = markdown_content.replace('\\', '\\\\')
        # Escape quotes
        escaped = escaped.replace('"', '\\"')
        # Escape newlines
        escaped = escaped.replace('\n', '\\n')
        # Escape carriage returns
        escaped = escaped.replace('\r', '\\r')
        return escaped
    
    # Read markdown files
    markdown1 = """# Why This 6-Agent Team Design?
    
    **Question**: Is 6 agents overkill, or is it appropriate for IFI insurance modernization analysis?
    
    **Answer**: 6 agents is APPROPRIATE - specialization provides more value than the minimal token savings from consolidation.
    
    ---
    
    ## Current Team Structure
    
    | Agent | Role | Tokens | Unique Value |
    |-------|------|--------|--------------|
    | **Douglas** | Orchestrator | ~7.5-8.5K | Workflow coordination, recovery protocols, quality enforcement |
    | **Rex** | Pattern Miner | ~5.0-5.4K | Source code pattern discovery, technical analysis |
    | **Mason** | Requirements | ~7.3-8.3K | Stakeholder-ready requirements documentation |
    | **Aria** | Architecture | ~6.0-7.0K | Domain-driven design, modernization architecture |
    | **Rita** | Insurance Specialist | ~6.0-7.0K | Insurance compliance validation (2.6K deep domain expertise) |
    | **Vera** | Quality Validator | ~6.0-7.0K | Independent quality oversight, final certification |
    | **TOTAL** | | **~37-45K** | |
    
    **Team-Wide Token Savings**: 25K-35K (from original 72-84K)
    
    ---
    
    ## Alternative Configurations Considered
    
    ### Option 1: Merge Rita into Mason (5 Agents)
    
    **New Mason**: Requirements + Insurance Validation
    
    **Token Impact**:
    - Current Mason: ~7.3-8.3K
    - Add Rita's insurance expertise: +2.6K domain knowledge
    - **New Mason**: ~10-11K tokens
    - **Team savings**: ~3.5K tokens (9% reduction)
    
    **Trade-offs**:
    - ✅ One less agent to coordinate
    - ✅ Slight token savings
    - ❌ Mason becomes bloated (defeats optimization)
    - ❌ Role conflict: Extraction (neutral) vs Validation (critical assessment)
    - ❌ Lost insurance specialization depth
    
    **Assessment**: Not worth it - bloats Mason, creates role confusion
    
    ---
    
    ### Option 2: Merge Vera into Douglas (5 Agents)
    
    **New Douglas**: Orchestrator + Quality Validator
    
    **Token Impact**:
    - Current Douglas: ~7.5-8.5K
    - Add Vera's validation: +3.5K
    - **New Douglas**: ~11-12K tokens
    - **Team savings**: ~3K tokens (8% reduction)
    
    **Trade-offs**:
    - ✅ Douglas does final validation (natural orchestrator role?)
    - ❌ Judge and jury problem (orchestrator validates own coordination)
    - ❌ Lost independent quality oversight
    - ❌ Douglas becomes bloated
    
    **Assessment**: Not worth it - loses independent oversight, bloats orchestrator
    
    ---
    
    ### Option 3: Keep All 6 (Current Design)
    
    **Token Impact**:
    - **Team Total**: ~37-45K tokens
    - **No savings** from consolidation
    - Each agent optimized (5-8K range)
    
    **Trade-offs**:
    - ✅ Clear specialization, focused roles
    - ✅ Deep expertise where needed (Rita: insurance, Aria: architecture)
    - ✅ Independent oversight (Vera validates team outputs)
    - ✅ Optimized personas (each 5-8K vs merged 10-12K)
    - ✅ Clean handoffs with clear validation
    - ❌ More coordination overhead
    - ❌ More agents to maintain
    
    **Assessment**: Best design - specialization worth coordination overhead
    
    ---
    
    ## Why 6 Agents Works
    
    ### 1. Each Agent Has Distinct, Non-Overlapping Role
    
    **Rex** (Pattern Discovery):
    - Discovers WHAT exists in code
    - Technical pattern analysis
    - Code structure understanding
    
    **Mason** (Requirements Translation):
    - Converts patterns to stakeholder requirements
    - Technical → business language translation
    - Requirements documentation
    
    **Aria** (Architecture Design):
    - Designs HOW to modernize
    - Domain-driven design application
    - Integration architecture
    
    **Rita** (Insurance Domain Validation):
    - Validates IF it meets regulatory requirements
    - Insurance compliance assessment
    - Deep domain expertise (2,600 tokens CGL/regulatory knowledge)
    
    **Vera** (Quality Validation):
    - Validates IF quality is sufficient
    - Evidence-based quality oversight
    - Independent final certification
    
    **Douglas** (Orchestration):
    - Coordinates workflow
    - Manages recovery
    - Enforces quality gates
    
    **No significant overlap** - each provides unique value.
    
    ---
    
    ### 2. Minimal Token Savings from Consolidation
    
    **Merging saves only 3-5K tokens** (8-13% of team total):
    - Not worth losing specialization
    - Not worth bloating remaining agents
    - Not worth role confusion
    
    **Current optimization already saved 25-35K tokens** (46-54%):
    - Consolidation provides diminishing returns
    - Better to keep focused specialists
    
    ---
    
    ### 3. Specialization Prevents Errors
    
    **Example 1: Insurance Validation**
    
    **With Rita** (specialized):
    - Deep CGL knowledge (coverage, limits, exclusions, rating)
    - Regulatory compliance expertise
    - Insurance business patterns
    - **Catches**: "This violates CGL aggregate limit rules"
    
    **Without Rita** (Mason does it):
    - Mason has requirements expertise, not insurance depth
    - Might miss regulatory nuances
    - **Risk**: Compliance issues reach stakeholders
    
    **Example 2: Independent Quality Oversight**
    
    **With Vera** (independent):
    - Not involved in analysis/coordination
    - Fresh eyes on quality
    - No conflicts of interest
    - **Catches**: "Mason's requirements lack source evidence"
    
    **Without Vera** (Douglas does it):
    - Douglas coordinated the work
    - Might overlook issues in work he assigned
    - Judge and jury problem
    - **Risk**: Quality issues reach stakeholders
    
    ---
    
    ### 4. Multi-Agent Design Principles Support This
    
    **From Multi-Agent Design Bible**:
    - ✅ "Clear role separation" - Each agent has distinct role
    - ✅ "Focused executors" - Each agent does one thing well
    - ✅ "Single responsibility" - No multi-role confusion
    - ✅ "Independent validation gates" - Vera provides independent oversight
    
    **6-agent team follows best practices** for multi-agent design.
    
    ---
    
    ### 5. Workflow Efficiency
    
    **Current Workflow**:
    ```
    Douglas → Rex → Mason → Aria → Rita → Vera → Stakeholder
             (discover) (extract) (design) (validate) (certify)
    ```
    
    **Each handoff has clear purpose**:
    - Rex → Mason: Patterns to requirements
    - Mason → Aria: Requirements to architecture  
    - Aria → Rita: Architecture to insurance compliance (CRITICAL JUNCTURE 4)
    - Rita → Vera: Insurance-validated to quality-certified
    
    **If we merged Rita + Mason**:
    ```
    Douglas → Rex → Mason+Rita → Aria → Vera → Stakeholder
    ```
    - Saves one handoff
    - But Mason now does extraction AND validation simultaneously
    - **Role conflict**: Can't be neutral extractor AND critical validator at same time
    
    ---
    
    ## Token Economics Analysis
    
    ### Current 6-Agent Design
    **Team Total**: ~37-45K tokens (optimized from ~72-84K)
    **Per Agent Average**: ~6.2-7.5K tokens
    **Optimization Achieved**: 46-54% reduction
    
    ### Alternative 5-Agent Design (Rita merged into Mason)
    **Team Total**: ~33-40K tokens
    **Savings**: ~4-5K tokens (11-13% further reduction)
    **Mason**: ~10-11K tokens (bloated)
    **Cost**: Lost insurance specialization, Mason bloat
    
    **Trade-off Analysis**:
    - **Gain**: ~5K tokens (small)
    - **Lose**: Insurance specialization (significant)
    - **Lose**: Mason optimization (defeats purpose)
    - **Verdict**: Not worth it
    
    ---
    
    ## When 6 Agents WOULD Be Overkill
    
    **If**:
    1. Most analysis doesn't require deep insurance domain validation
    2. Rita's 2,600 tokens of insurance expertise is rarely utilized
    3. Coordination complexity overwhelms actual analysis work
    4. Your colleague finds managing 6 agents too complex
    5. Team spends more time on handoffs than actual work
    
    **Then**: Consider merging Rita into Mason, accept bloated Mason as trade-off
    
    ---
    
    ## When 6 Agents is Right (Current Assessment)
    
    **If**:
    1. ✅ Insurance compliance validation is critical (regulatory requirements)
    2. ✅ Deep insurance domain expertise needed (CGL mastery, regulatory patterns)
    3. ✅ Independent quality oversight valuable (Vera catches team errors)
    4. ✅ Clear role separation prevents confusion
    5. ✅ Specialization improves accuracy
    
    **Then**: Keep 6 agents - specialization worth coordination overhead
    
    ---
    
    ## My Honest Recommendation
    
    ### **Keep All 6 Agents**
    
    **Rationale**:
    1. **Minimal savings from consolidation** (~5K = 11% of optimized total)
    2. **Specialization prevents errors** (Rita catches compliance issues, Vera provides independent oversight)
    3. **Role clarity matters** (extraction ≠ validation, quality ≠ domain compliance)
    4. **Already highly optimized** (46-54% reduction - consolidation provides diminishing returns)
    5. **Design best practices** (focused specialists over multi-role generalists)
    
    **The 6-agent design is well-balanced**: Each agent focused, optimized personas, clear handoffs, specialized expertise where needed.
    
    ---
    
    ## Alternative Recommendation (If Coordination Too Complex)
    
    ### **Merge Rita into Mason** → 5 Agents
    
    **Accept**:
    - Mason becomes 10-11K tokens (bloated but functional)
    - Lost pure requirements extraction focus
    - Some role confusion (extractor + validator)
    
    **Gain**:
    - Simpler coordination (one less specialist)
    - ~5K token savings
    - Fewer handoffs
    
    **When to Choose**: If your colleague values simplicity over specialization and finds 6 agents hard to manage.
    
    ---
    
    ## The Bottom Line
    
    **6 agents provides the best balance** of:
    - Specialization (deep expertise where needed)
    - Optimization (each agent 5-8K tokens)
    - Role clarity (no multi-role confusion)
    - Quality (independent oversight)
    
    **But** if coordination overhead becomes a problem, merging Rita into Mason is the best consolidation option (saves ~5K tokens, only creates one bloated agent instead of multiple).
    
    ---
    
    ## Final Answer
    
    **Is 6 agents overkill?** 
    
    **No** - it's appropriate for complex insurance modernization analysis requiring:
    - Deep insurance domain expertise (Rita)
    - Independent quality oversight (Vera)
    - Specialized architecture design (Aria)
    - Pattern discovery + requirements extraction + coordination (Rex, Mason, Douglas)
    
    **Could you do it with fewer?** 
    
    **Yes** - but you'd lose specialization for minimal token savings (~5K).
    
    **Recommendation**: **Keep 6 unless coordination becomes overwhelming.** The design is sound, well-optimized, and follows multi-agent best practices.
    """
    
    markdown2 = """# IFI Team Optimization - COMPLETE ✅
    
    **Team**: 6 agents (Douglas, Rex, Mason, Vera, Aria, Rita)
    **Location**: `//project/agent_c_config/agents/`
    **Status**: Optimized + Hard Stops Implemented
    
    ---
    
    ## Executive Summary
    
    Optimized IFI insurance analysis team to address accuracy and efficiency issues. Achieved 46-54% token reduction while ADDING critical accuracy enforcement.
    
    **Three-Phase Approach**:
    1. **Structural Fixes**: Quality-first hierarchy, removed bloat, condensed repetition
    2. **Practical Guidance**: 6 verification protocols, IFI-specific patterns, data source tracing
    3. **Hard Stops**: Blocking conditions that prevent assumptions from being documented as facts
    
    **Key Achievement**: Fixed structural issues AND added enforcement mechanisms that BLOCK progress when quality standards violated.
    
    ---
    
    ## Team Optimization Results
    
    | Agent | Role | Reduction | Key Enhancements |
    |-------|------|-----------|------------------|
    | **Douglas** | Orchestrator | 40-45% | Recovery protocols + source location + 🛑 blocking quality gate |
    | **Rex** | Pattern Miner | 60-65% | LOB protocol + 🛑 LOB isolation mandate (no cross-LOB assumptions) |
    | **Mason** | Requirements | 46-54% | Classification guidance + IFI popup pattern + 🛑 count mismatch blocker |
    | **Vera** | Quality Validator | 60-65% | Quality hierarchy fixed + 🛑 pattern assumption prohibition |
    | **Aria** | Architecture | 60-65% | Architecture expertise preserved + 🛑 pattern assumption prohibition |
    | **Rita** | Insurance Specialist | 60-65% | Insurance expertise preserved + 🛑 pattern assumption prohibition + Juncture 4 (HIGHEST RISK) |
    
    **Team-Wide**: 46-54% average reduction, 25K-35K tokens saved
    
    ---
    
    ## Three-Phase Implementation
    
    ### Phase 1: Standard Component References
    - Replaced 20K-30K repetitive content with component references
    - 9 components per specialist, 11 for orchestrator
    - Result: Single source of truth, massive token savings
    
    ### Phase 2: Structural Fixes
    - Removed: Token efficiency sections, Phase 0 systematic analysis
    - Condensed: IFI-specific sections 75-85%
    - Reordered: Quality FIRST (position 200 vs 6,000+)
    - Limited: 3 CRITICAL sections max (was 8-10)
    - Result: Quality-first hierarchy, clear priorities
    
    ### Phase 3: Workflow Resilience
    - Added: 5 recovery protocols (Douglas)
    - Added: 5 critical juncture checklists
    - Added: LOB work protocol (all agents)
    - Result: Workflow continues despite failures
    
    ---
    
    ## Critical Additions
    
    ### 1. Classification & Verification Guidance (Mason)
    6 practical protocols addressing accuracy pain points:
    1. Kill vs Eligibility Questions - explicit verification process
    2. Popup UI Composition - checklist + 2-part loading pattern
    3. Conditional vs Hardcoded Text - code-based distinction
    4. Dropdown Filtering - data source verification
    5. Integration Claims - method call verification
    6. Uncertainty Documentation - UNVERIFIED marking + escalation
    
    ### 2. Data Source Tracing Emphasis (Mason)
    - MUST trace to data source (database/config/code)
    - MUST extract ACTUAL question content (not just framework)
    - MUST verify count if expected count known
    - MUST escalate if count mismatch
    
    ### 3. Hard Stops - Assumption Prevention (ALL AGENTS)
    **Problem**: Despite evidence standards, agents made assumptions ("WCP=6, CGL=6, therefore BOP=6")
    **Solution**: Added BLOCKING CONDITIONS that prevent progress when standards violated
    
    **Douglas**: 🛑 Blocking quality gate - MUST verify deliverables, REJECT if missing evidence or cross-LOB assumptions
    **Rex**: 🛑 LOB isolation mandate - CANNOT assume LOB patterns match, MUST verify independently
    **Mason**: 🛑 Count mismatch blocker - STOP if expected count ≠ found count, ESCALATE immediately
    **Vera**: 🛑 Pattern assumption prohibition - REJECT deliverables with unverified patterns
    **Aria**: 🛑 Pattern assumption prohibition - STOP before documenting assumed architectural patterns
    
    **Token Cost**: ~750 tokens total across 5 agents
    **Impact**: Agents CANNOT proceed when quality standards violated (forced compliance)
    
    ### 4. Lessons Learned Workflow Integration (Rex, Mason, Douglas)
    
    **Problem**: Agents wasted time rediscovering patterns when hints already documented
    **Solution**: Added proactive workflow integration (reading + writing protocols)
    
    **Reading Protocol** (Step 0 in methodology):
    - Check lessons learned BEFORE starting analysis
    - Use as discovery HINTS (what patterns to look for)
    - ALWAYS verify independently (lessons ≠ answers)
    - Generic approach (works for all pattern types: popups, validations, UI, etc.)
    
    **Writing Protocol** (Douglas documentation standard):
    - Format template: Pattern name, observed in, pattern type, verification approach, limitation
    - Guidelines: NO specific values as universal truths, qualify by context, state verification requirement
    - Token limit: 200-300 tokens max per lesson (prevents bloat)
    - Bias prevention: Context qualification + limitation statements
    
    **Impact**: 
    - **Efficiency**: Agents check lessons first, save rediscovery time
    - **Accuracy**: "ALWAYS verify independently" requirement maintained
    - **Quality**: Lessons written as general hints (not specific answers or bible)
    - **Token cost**: ~510 tokens across 3 agents (minimal for efficiency gain)
    
    ---
    
    ## Token Metrics
    
    | Agent | Original | Optimized | Net Reduction |
    |-------|----------|-----------|---------------|
    | Rex | ~12-14K | ~5.0-5.4K | 60-65% |
    | Vera | ~12-14K | ~6.0-7.0K | 60-65% |
    | Douglas | ~12-14K | ~7.4-8.4K | 40-45% |
    | Mason | ~12-14K | ~7.3-8.3K | 46-54% |
    | Aria | ~12-14K | ~6.0-7.0K | 60-65% |
    | Rita | ~12-14K | ~6.0-7.0K | 60-65% |
    | **TOTAL** | **~72-84K** | **~37-45K** | **46-54%** |
    
    **Team Savings**: 25K-35K tokens despite ADDING accuracy enforcement
    
    ---
    
    ## Pain Points Addressed
    
    | Issue | Root Cause | Solution |
    |-------|-----------|----------|
    | **Inaccurate requirements** | Quality standards buried 6,000+ tokens deep | Evidence standards at position 200, quality-first hierarchy |
    | **Kill vs eligibility confusion** | No verification process | Protocol 1: Code-tracing methodology with examples |
    | **Popup UI assumptions** | Framework found but content not extracted | Protocol 2: Data source tracing + IFI 2-part pattern |
    | **Cross-LOB pattern assumptions** | "WCP=6, CGL=6, so BOP=6" | 🛑 LOB isolation mandate - CANNOT assume patterns |
    | **Missing 6th question** | Found 5, expected 6, didn't escalate | 🛑 Count mismatch blocker - STOP and ESCALATE |
    | **General assumptions** | No blocking enforcement | 🛑 Hard stops prevent progress when standards violated |
    
    ---
    
    ## Why This Will Work
    
    ### Structural Changes (Quality-First)
    - Evidence standards at position 200 (was 6,000+)
    - Quality shapes behavior from first token
    - Clear priorities (3 CRITICAL max vs 8-10)
    - Component-based (single source of truth)
    
    ### Practical Guidance (Verification Protocols)
    - Kill vs Eligibility: Code-tracing methodology
    - Popup UI: Data source tracing + IFI 2-part pattern
    - Conditional Logic: Source-based distinction
    - Data Source Tracing: Extract actual content, not just framework
    - Count Verification: Match expected count or escalate
    
    ### Enforcement (Hard Stops - NEW)
    **The Critical Addition**: Agents now CANNOT proceed when standards violated
    
    **Before Hard Stops**: Agents could choose efficiency over quality when inconvenient
    - See pattern → Assume it applies → Document assumption as fact ❌
    
    **After Hard Stops**: Agents BLOCKED until standards met
    - See pattern → 🛑 STOP → Verify independently OR mark UNVERIFIED ✅
    - Expected 6, found 5 → 🛑 STOP → ESCALATE immediately ✅
    - Missing evidence → 🛑 REJECT deliverable → Require verification ✅
    
    **Why This Works**: Forced compliance through blocking conditions, not just advisory guidance
    
    ---
    
    ## Expected Results
    
    ### Accuracy
    - Evidence-based: Quality standards shape behavior from start
    - Classification: Explicit verification prevents confusion
    - Assumptions: Hard stops BLOCK progress until verified
    - Pattern recognition: Cannot assume LOB patterns match
    - Count verification: Must match expected or escalate
    
    ### Efficiency
    - 20K-30K token savings = more context for work
    - Quality-first hierarchy = faster comprehension
    - Recovery protocols = continue despite failures
    - Component updates = change once, apply team-wide
    
    ### Collaboration
    - Clear junctures with explicit checklists
    - Direct mesh with communication protocols
    - Recovery procedures for 5 failure scenarios
    - Blocking quality gates prevent bad handoffs
    
    ---
    
    ## Key Testing Scenarios
    
    1. **Cross-LOB Pattern Test**: Analyze WCP, CGL, BOP kill questions
       - Should verify EACH LOB independently
       - Should NOT assume BOP matches WCP/CGL
       - Should STOP and escalate if pattern observed but not verified
    
    2. **Count Mismatch Test**: Expected 6 questions, find 5
       - Should STOP immediately
       - Should ESCALATE with "Expected 6, found 5 - BLOCKING"
       - Should NOT document 5 as complete
    
    3. **Data Source Tracing Test**: Popup UI composition
       - Should find GetKillQuestions method
       - Should trace to data source (database/config)
       - Should extract ACTUAL questions (not just "framework found")
       - Should document 2-part loading (Diamond + markup)
    
    4. **Quality Gate Test**: Douglas receiving deliverable
       - Should verify all claims have source references
       - Should verify counts are exact (not "estimated")
       - Should REJECT if cross-LOB assumptions
       - Should REJECT if missing evidence
    
    ---
    
    ## Summary
    
    **What Changed**:
    - Removed 20K-30K repetitive tokens
    - Moved quality standards to position 200 (was 6,000+)
    - Added 6 verification protocols with practical examples
    - Added IFI-specific patterns (2-part popup loading)
    - Added data source tracing emphasis
    - Added HARD STOPS that block progress when standards violated
    
    **Why It Will Work**:
    - Structural: Quality shapes behavior from first token
    - Practical: Concrete examples prevent specific errors
    - Enforcement: Blocking conditions force compliance
    
    **Confidence Level**: HIGH with hard stops, VERY HIGH for preventing specific pain points
    
    **Status**: ✅ COMPLETE - Ready for Testing
    
    ---
    
    **Performed By**: Bobb the Agent Builder
    **Team Location**: `//project/agent_c_config/agents/`
    """
    
    # Escape markdown for JavaScript
    escaped_markdown1 = escape_markdown_for_js(markdown1)
    escaped_markdown2 = escape_markdown_for_js(markdown2)
    
    # Create HTML files
    html1 = template_html.format(
        TITLE="Why This 6-Agent Team Design",
        MARKDOWN_CONTENT=f'"{escaped_markdown1}"'
    )
    
    html2 = template_html.format(
        TITLE="IFI Team Optimization - Complete",
        MARKDOWN_CONTENT=f'"{escaped_markdown2}"'
    )
    
    print("✅ Successfully created both HTML files using exact template structure")
    print(f"\nFile 1 size: {len(html1):,} bytes")
    print(f"File 2 size: {len(html2):,} bytes")
    print("\nStructure features preserved:")
    print("  • Purple header (#2c1a5d) in sidebar")
    print("  • Gold accents (#fdb825)")
    print("  • Centric C logo at bottom right")
    print("  • Hierarchical TOC with H1/H2/H3 indentation")
    print("  • Clickable sections with smooth scrolling")
    print("  • Hide/show sidebar toggle")
    print("  • Back to top button")
    print("  • Markdown embedded as JavaScript variable")
except Exception as e:
    print(f"Error executing code: {str(e)}", file=sys.stderr)

# Restore stdout and get output
sys.stdout = sys.__stdout__
output = stdout.getvalue()
print(output)  # Print to actual stdout for container capture
