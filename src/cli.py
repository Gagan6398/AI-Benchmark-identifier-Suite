"""
Command-line interface wrapper
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import and run main
from main import main as run_benchmark

def main():
    """Entry point for ai-benchmark command"""
    run_benchmark()

if __name__ == "__main__":
    main()
