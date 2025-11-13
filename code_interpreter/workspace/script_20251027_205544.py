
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
    import os
    print("Available input files:")
    if os.path.exists('/mnt/input_files'):
        for item in os.listdir('/mnt/input_files'):
            print(f"  - {item}")
    else:
        print("  /mnt/input_files doesn't exist")
        
    print("\nLet me check the root:")
    print(os.listdir('/'))
except Exception as e:
    print(f"Error executing code: {str(e)}", file=sys.stderr)

# Restore stdout and get output
sys.stdout = sys.__stdout__
output = stdout.getvalue()
print(output)  # Print to actual stdout for container capture
