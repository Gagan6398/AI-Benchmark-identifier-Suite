"""
Quick Deployment Script
Automates common deployment tasks
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path


def print_header(text):
    """Print formatted header"""
    print("\n" + "="*70)
    print(text)
    print("="*70 + "\n")


def run_command(cmd, description):
    """Run shell command with output"""
    print(f"Running: {description}")
    print(f"Command: {cmd}\n")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode == 0:
        print(f"[OK] {description} completed successfully")
        if result.stdout:
            print(result.stdout)
        return True
    else:
        print(f"[FAIL] {description} failed")
        if result.stderr:
            print(result.stderr)
        return False


def deploy_pip_local():
    """Deploy as local pip package"""
    print_header("DEPLOYING AS LOCAL PIP PACKAGE")
    
    print("This will install the package in editable mode.")
    print("You'll be able to run 'ai-benchmark' from anywhere.\n")
    
    confirm = input("Continue? (y/n): ")
    if confirm.lower() != 'y':
        print("Cancelled.")
        return
    
    success = run_command(
        "pip install -e .",
        "Installing package in editable mode"
    )
    
    if success:
        print("\n[SUCCESS] Package installed!")
        print("\nYou can now run:")
        print("  ai-benchmark --help")
        print("  ai-benchmark --quick")
        print("  ai-benchmark-dashboard")


def deploy_pip_build():
    """Build distributable package"""
    print_header("BUILDING DISTRIBUTABLE PACKAGE")
    
    # Clean previous builds
    print("Cleaning previous builds...")
    for dir in ['build', 'dist', 'ai_benchmark_suite.egg-info']:
        if os.path.exists(dir):
            shutil.rmtree(dir)
            print(f"  Removed {dir}/")
    
    # Build package
    success = run_command(
        "python setup.py sdist bdist_wheel",
        "Building source and wheel distributions"
    )
    
    if success:
        print("\n[SUCCESS] Package built!")
        print("\nDistribution files created in dist/:")
        dist_path = Path("dist")
        if dist_path.exists():
            for file in dist_path.iterdir():
                print(f"  - {file.name}")
        
        print("\nTo install:")
        print("  pip install dist/ai_benchmark_suite-1.0.0-py3-none-any.whl")
        print("\nTo publish to PyPI:")
        print("  pip install twine")
        print("  twine upload dist/*")


def deploy_docker():
    """Build Docker image"""
    print_header("BUILDING DOCKER IMAGE")
    
    print("This will create a Docker container for the application.\n")
    
    confirm = input("Continue? (y/n): ")
    if confirm.lower() != 'y':
        print("Cancelled.")
        return
    
    success = run_command(
        "docker build -t ai-benchmark-suite:latest .",
        "Building Docker image"
    )
    
    if success:
        print("\n[SUCCESS] Docker image built!")
        print("\nTo run:")
        print("  docker run --rm -v $(pwd)/results:/app/results ai-benchmark-suite:latest python main.py --quick")
        print("\nOr use docker-compose:")
        print("  docker-compose up")


def deploy_zip():
    """Create ZIP archive for distribution"""
    print_header("CREATING ZIP ARCHIVE")
    
    print("This will create a ZIP file for easy sharing.\n")
    
    # Determine what to include
    include_results = input("Include results folder? (y/n): ")
    
    # Create archive name
    archive_name = "ai-benchmark-suite-v1.0.0.zip"
    
    # Build exclude list
    excludes = [
        "__pycache__",
        "*.pyc",
        "*.pyo",
        ".git",
        ".gitignore",
        "*.egg-info",
        "build",
        "dist"
    ]
    
    if include_results.lower() != 'y':
        excludes.append("results")
    
    # Create zip using Python
    import zipfile
    
    print(f"Creating {archive_name}...")
    
    with zipfile.ZipFile(archive_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk('.'):
            # Filter directories
            dirs[:] = [d for d in dirs if not any(ex in d for ex in excludes)]
            
            for file in files:
                # Check if file should be excluded
                if any(ex in file or ex in root for ex in excludes):
                    continue
                
                file_path = os.path.join(root, file)
                arcname = file_path.lstrip('./')
                zipf.write(file_path, arcname)
                print(f"  Added: {arcname}")
    
    print(f"\n[SUCCESS] Archive created: {archive_name}")
    print("\nTo distribute:")
    print(f"  1. Share {archive_name} via email, cloud storage, etc.")
    print("  2. Recipients extract and run:")
    print("     - pip install -r requirements.txt")
    print("     - python verify_installation.py")
    print("     - python main.py --quick")


def deploy_git():
    """Initialize Git repository"""
    print_header("INITIALIZING GIT REPOSITORY")
    
    if os.path.exists('.git'):
        print("Git repository already initialized.")
        print("\nTo push to remote:")
        print("  git remote add origin https://github.com/yourusername/ai-benchmark-suite.git")
        print("  git push -u origin main")
        return
    
    print("This will initialize a Git repository.\n")
    
    confirm = input("Continue? (y/n): ")
    if confirm.lower() != 'y':
        print("Cancelled.")
        return
    
    commands = [
        ("git init", "Initializing Git repository"),
        ("git add .", "Adding files"),
        ("git commit -m 'Initial commit: AI Benchmark Suite v1.0.0'", "Creating initial commit"),
    ]
    
    for cmd, desc in commands:
        if not run_command(cmd, desc):
            print("Git initialization failed.")
            return
    
    print("\n[SUCCESS] Git repository initialized!")
    print("\nNext steps:")
    print("  1. Create repository on GitHub/GitLab")
    print("  2. Add remote: git remote add origin <repository-url>")
    print("  3. Push code: git push -u origin main")


def show_menu():
    """Show deployment menu"""
    print_header("AI MODEL BENCHMARKING SUITE - DEPLOYMENT TOOL")
    
    print("Choose deployment option:\n")
    print("1. Install locally (pip install -e .)")
    print("2. Build distributable package (for PyPI or sharing)")
    print("3. Build Docker image")
    print("4. Create ZIP archive (for manual distribution)")
    print("5. Initialize Git repository")
    print("6. Show deployment status")
    print("0. Exit\n")
    
    choice = input("Enter choice (0-6): ")
    return choice


def show_status():
    """Show current deployment status"""
    print_header("DEPLOYMENT STATUS")
    
    # Check pip installation
    result = subprocess.run(
        "pip show ai-benchmark-suite",
        shell=True,
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        print("[OK] Package installed via pip")
    else:
        print("[--] Package not installed")
    
    # Check Docker
    if shutil.which('docker'):
        result = subprocess.run(
            "docker images ai-benchmark-suite",
            shell=True,
            capture_output=True,
            text=True
        )
        if "ai-benchmark-suite" in result.stdout:
            print("[OK] Docker image exists")
        else:
            print("[--] Docker image not built")
    else:
        print("[--] Docker not available")
    
    # Check built packages
    if os.path.exists('dist'):
        files = list(Path('dist').iterdir())
        if files:
            print(f"[OK] {len(files)} distribution file(s) in dist/")
        else:
            print("[--] No distribution files")
    else:
        print("[--] No dist/ directory")
    
    # Check Git
    if os.path.exists('.git'):
        print("[OK] Git repository initialized")
        result = subprocess.run(
            "git remote -v",
            shell=True,
            capture_output=True,
            text=True
        )
        if result.stdout:
            print("     Remotes configured:")
            print("     " + result.stdout.replace('\n', '\n     '))
        else:
            print("     No remotes configured")
    else:
        print("[--] Git not initialized")
    
    print("\nFor full deployment guide, see DEPLOYMENT.md")


def main():
    """Main deployment function"""
    while True:
        choice = show_menu()
        
        if choice == '1':
            deploy_pip_local()
        elif choice == '2':
            deploy_pip_build()
        elif choice == '3':
            deploy_docker()
        elif choice == '4':
            deploy_zip()
        elif choice == '5':
            deploy_git()
        elif choice == '6':
            show_status()
        elif choice == '0':
            print("\nExiting deployment tool.")
            break
        else:
            print("\nInvalid choice. Please try again.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
