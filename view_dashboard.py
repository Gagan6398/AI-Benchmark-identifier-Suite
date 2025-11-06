"""
View Dashboard Script
Generates and opens the interactive dashboard in browser
"""

import os
import webbrowser
from pathlib import Path
from src.dashboard_generator import DashboardGenerator


def main():
    print("\n" + "="*70)
    print("GENERATING INTERACTIVE DASHBOARD")
    print("="*70 + "\n")
    
    # Generate dashboard
    results_dir = "./results"
    generator = DashboardGenerator(results_dir)
    dashboard_path = generator.generate_dashboard()
    
    # Open in browser
    abs_path = Path(dashboard_path).resolve()
    print(f"\nOpening dashboard in browser...")
    print(f"Dashboard location: {abs_path}\n")
    
    webbrowser.open(f"file://{abs_path}")
    
    print("="*70)
    print("Dashboard opened! Refresh to see latest reports.")
    print("="*70)


if __name__ == "__main__":
    main()
