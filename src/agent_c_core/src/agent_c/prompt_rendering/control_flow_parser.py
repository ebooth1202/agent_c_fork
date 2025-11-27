"""
Control flow parser for template engine.

Handles parsing and evaluation of:
- {% if %} / {% elif %} / {% else %} / {% endif %}
- {% for %} / {% endfor %}

Uses eval() for condition and iteration expressions, keeping compatibility
with the existing JinjaLikeTemplate expression evaluation.
"""
import re
from typing import Dict, Any, Tuple, List, Optional


class ControlFlowParser:
    """
    Parses and evaluates control flow structures in templates.
    
    This is a pre-processing step that expands control flow blocks
    before the normal expression evaluation happens.
    """
    
    def __init__(self):
        self.safe_builtins = {
            'str': str,
            'int': int,
            'float': float,
            'bool': bool,
            'len': len,
            'sum': sum,
            'min': min,
            'max': max,
            'abs': abs,
            'round': round,
            'sorted': sorted,
            'list': list,
            'dict': dict,
            'set': set,
            'tuple': tuple,
            'enumerate': enumerate,
            'zip': zip,
            'range': range,
            'any': any,
            'all': all,
        }
    
    def _render_expressions(self, text: str, env: Dict[str, Any]) -> str:
        """
        Render {{ }} expressions in text with the given environment.
        This is a simplified expression renderer for use during loop expansion.
        
        Args:
            text: Text containing {{ }} expressions
            env: Environment for evaluation
        
        Returns:
            Text with expressions evaluated
        """
        result = text
        
        # Find all {{ }} expressions
        pattern = r'\{\{\s*([^}]+?)\s*\}\}'
        
        # Process in reverse order to maintain positions
        matches = list(re.finditer(pattern, text))
        matches.reverse()
        
        for match in matches:
            expr = match.group(1).strip()
            
            # Check if this is a slash-notation variable (blocks/foo, skip/blocks/foo)
            # These should be looked up directly, not eval'd
            if '/' in expr and not any(op in expr for op in ['(', ')', '[', ']', '+', '-', '*', '%', '==', '!=', '<', '>', '|', '&']):
                # Simple slash notation - look up directly
                try:
                    value = env.get(expr, "")
                    replacement = str(value) if value is not None else ""
                except Exception as e:
                    replacement = f"~@@ ERROR looking up '{expr}': {e} @@~"
            else:
                # Regular expression - evaluate it
                try:
                    value = eval(expr, {'__builtins__': self.safe_builtins}, env)
                    replacement = str(value) if value is not None else ""
                except Exception as e:
                    # If eval fails, try direct lookup as fallback
                    try:
                        value = env.get(expr, None)
                        if value is not None:
                            replacement = str(value)
                        else:
                            replacement = f"~@@ ERROR evaluating '{expr}': {e} @@~"
                    except:
                        replacement = f"~@@ ERROR evaluating '{expr}': {e} @@~"
            
            result = result[:match.start()] + replacement + result[match.end():]
        
        return result
    
    def extract_raw_blocks(self, template: str) -> Tuple[str, Dict[str, str]]:
        """
        Extract {% raw %}...{% endraw %} blocks before any template processing.
        These blocks should be shown to the model literally without rendering.
        
        Args:
            template: The template string potentially containing raw blocks
        
        Returns:
            Tuple of (processed_template, raw_blocks_dict)
            where raw_blocks_dict maps placeholders to original content
        """
        raw_blocks = {}
        counter = 0
        
        # Pattern to match {% raw %}...{% endraw %} blocks
        pattern = r'\{%\s*raw\s*%\}(.*?)\{%\s*endraw\s*%\}'
        
        def replace_with_placeholder(match):
            nonlocal counter
            placeholder = f'__RAW_BLOCK_{counter}__'
            raw_blocks[placeholder] = match.group(1)
            counter += 1
            return placeholder
        
        processed = re.sub(pattern, replace_with_placeholder, template, flags=re.DOTALL)
        return processed, raw_blocks
    
    def process(self, template: str, env: Dict[str, Any]) -> Tuple[str, Dict[str, str]]:
        """
        Process control flow structures in the template.
        
        Args:
            template: The template string with control flow
            env: The evaluation environment (variables)
        
        Returns:
            Tuple of (template with control flow expanded, raw_blocks_dict)
        """
        # Extract raw blocks FIRST, before any other processing
        template, raw_blocks = self.extract_raw_blocks(template)
        # Process in order: for loops first (innermost), then conditionals
        # This allows nested structures to work correctly
        
        # Keep processing until no more control structures found
        max_iterations = 100  # Prevent infinite loops
        iteration = 0
        
        while iteration < max_iterations:
            # Try to process one control structure
            original = template
            
            # Process innermost for loop first
            template = self._process_one_for_loop(template, env)
            
            # If no for loop was processed, try an if statement
            if template == original:
                template = self._process_one_if_statement(template, env)
            
            # If nothing changed, we're done
            if template == original:
                break
            
            iteration += 1
        
        return template, raw_blocks
    
    def _process_one_for_loop(self, template: str, env: Dict[str, Any]) -> str:
        """Find and process the innermost for loop."""
        # Pattern to match for loops (non-greedy to get innermost first)
        pattern = r'\{%\s*for\s+(.+?)\s+in\s+(.+?)\s*%\}(.*?)\{%\s*endfor\s*%\}'
        
        match = re.search(pattern, template, re.DOTALL)
        if not match:
            return template
        
        loop_var = match.group(1).strip()
        iterable_expr = match.group(2).strip()
        loop_body = match.group(3)
        
        # Evaluate the iterable expression
        try:
            iterable = eval(iterable_expr, {'__builtins__': self.safe_builtins}, env)
        except Exception as e:
            # If evaluation fails, replace with error message
            error_msg = f"~@@ ERROR in for loop: {e} @@~"
            return template[:match.start()] + error_msg + template[match.end():]
        
        # Check if loop variable is a tuple pattern (e.g., "key, value")
        if ',' in loop_var:
            # Tuple unpacking pattern
            var_names = [v.strip() for v in loop_var.split(',')]
        else:
            var_names = [loop_var]
        
        # Build the expanded loop body
        result_parts = []
        
        try:
            for index, item in enumerate(iterable):
                # Create loop context
                loop_env = env.copy()
                
                # Add loop variables
                if len(var_names) == 1:
                    loop_env[var_names[0]] = item
                else:
                    # Tuple unpacking
                    if hasattr(item, '__iter__') and not isinstance(item, str):
                        for i, var_name in enumerate(var_names):
                            try:
                                loop_env[var_name] = list(item)[i]
                            except (IndexError, TypeError):
                                loop_env[var_name] = None
                    else:
                        # Can't unpack, just assign to first variable
                        loop_env[var_names[0]] = item
                
                # Add loop metadata (like Jinja2's loop variable)
                loop_env['loop'] = {
                    'index': index + 1,  # 1-indexed
                    'index0': index,     # 0-indexed
                    'first': index == 0,
                    'last': index == len(list(iterable)) - 1,
                    'length': len(list(iterable)),
                }
                
                # Process the loop body with this iteration's context
                # First, recursively process any nested control structures
                iteration_result = self.process(loop_body, loop_env)
                
                # Then render expressions (now that nested structures are expanded)
                iteration_result = self._render_expressions(iteration_result, loop_env)
                
                result_parts.append(iteration_result)
        except Exception as e:
            error_msg = f"~@@ ERROR iterating: {e} @@~"
            return template[:match.start()] + error_msg + template[match.end():]
        
        # Replace the for loop with the expanded content
        expanded = ''.join(result_parts)
        return template[:match.start()] + expanded + template[match.end():]
    
    def _process_one_if_statement(self, template: str, env: Dict[str, Any]) -> str:
        """Find and process the innermost if statement."""
        # Pattern to match if/elif/else/endif blocks
        # This is complex because we need to handle all variations
        
        # Find an {% if %} tag
        if_pattern = r'\{%\s*if\s+(.+?)\s*%\}'
        if_match = re.search(if_pattern, template)
        
        if not if_match:
            return template
        
        # Now find the matching {% endif %}, handling nesting
        start_pos = if_match.start()
        condition_start = if_match.end()
        
        # Find matching endif by counting nesting level
        endif_pos = self._find_matching_endif(template, start_pos)
        
        if endif_pos is None:
            # No matching endif found
            return template
        
        # Extract the full if block
        if_block = template[start_pos:endif_pos]
        
        # Parse the if/elif/else structure
        condition_expr = if_match.group(1).strip()
        
        # Split the block into sections
        sections = self._split_if_block(if_block)
        
        # Evaluate conditions and find which section to use
        selected_content = None
        
        for section_type, section_condition, section_content in sections:
            if section_type == 'if' or section_type == 'elif':
                try:
                    result = eval(section_condition, {'__builtins__': self.safe_builtins}, env)
                    if result:
                        selected_content = section_content
                        break
                except Exception as e:
                    # If evaluation fails, skip this condition
                    continue
            elif section_type == 'else':
                selected_content = section_content
                break
        
        if selected_content is None:
            selected_content = ""
        
        # Replace the entire if block with the selected content
        return template[:start_pos] + selected_content + template[endif_pos:]
    
    def _find_matching_endif(self, template: str, if_start: int) -> Optional[int]:
        """
        Find the position of the matching {% endif %} for an {% if %} at if_start.
        Handles nested if statements correctly.
        """
        # Start searching after the initial {% if %}
        pos = if_start
        nesting = 0
        
        # First, skip past the opening {% if ... %}
        if_end = template.find('%}', pos)
        if if_end == -1:
            return None
        pos = if_end + 2
        
        while pos < len(template):
            # Look for {% if %}, {% elif %}, {% else %}, or {% endif %}
            tag_match = re.search(r'\{%\s*(if|elif|else|endif)\b', template[pos:])
            
            if not tag_match:
                return None
            
            tag_type = tag_match.group(1)
            tag_start = pos + tag_match.start()
            
            # Find the end of this tag
            tag_end = template.find('%}', tag_start)
            if tag_end == -1:
                return None
            
            if tag_type == 'if':
                nesting += 1
            elif tag_type == 'endif':
                if nesting == 0:
                    # This is our matching endif
                    return tag_end + 2
                else:
                    nesting -= 1
            # elif and else don't affect nesting
            
            pos = tag_end + 2
        
        return None
    
    def _split_if_block(self, if_block: str) -> List[Tuple[str, str, str]]:
        """
        Split an if block into sections: [(type, condition, content), ...]
        
        Returns list of tuples: ('if'|'elif'|'else', condition, content)
        """
        sections = []
        
        # Find all section markers (if, elif, else) but not nested ones
        pos = 0
        nesting = 0
        current_type = None
        current_condition = None
        current_start = None
        
        while pos < len(if_block):
            # Look for control flow tags
            tag_match = re.search(r'\{%\s*(if|elif|else|endif)\b([^%]*?)%\}', if_block[pos:])
            
            if not tag_match:
                break
            
            tag_type = tag_match.group(1)
            tag_args = tag_match.group(2).strip()
            tag_start = pos + tag_match.start()
            tag_end = pos + tag_match.end()
            
            if tag_type == 'if':
                if nesting == 0:
                    # This is our opening if
                    current_type = 'if'
                    current_condition = tag_args if tag_args else if_block[tag_start:tag_end]
                    # Extract condition from the tag
                    cond_match = re.search(r'\{%\s*if\s+(.+?)\s*%\}', if_block[tag_start:tag_end])
                    if cond_match:
                        current_condition = cond_match.group(1).strip()
                    current_start = tag_end
                nesting += 1
                
            elif tag_type == 'elif':
                if nesting == 1:
                    # Save previous section
                    if current_type:
                        content = if_block[current_start:tag_start]
                        sections.append((current_type, current_condition, content))
                    
                    # Start new elif section
                    current_type = 'elif'
                    # Extract condition
                    cond_match = re.search(r'\{%\s*elif\s+(.+?)\s*%\}', if_block[tag_start:tag_end])
                    if cond_match:
                        current_condition = cond_match.group(1).strip()
                    current_start = tag_end
                    
            elif tag_type == 'else':
                if nesting == 1:
                    # Save previous section
                    if current_type:
                        content = if_block[current_start:tag_start]
                        sections.append((current_type, current_condition, content))
                    
                    # Start else section
                    current_type = 'else'
                    current_condition = None
                    current_start = tag_end
                    
            elif tag_type == 'endif':
                if nesting == 1:
                    # This is our closing endif
                    if current_type:
                        content = if_block[current_start:tag_start]
                        sections.append((current_type, current_condition, content))
                    break
                nesting -= 1
            
            pos = tag_end
        
        return sections
