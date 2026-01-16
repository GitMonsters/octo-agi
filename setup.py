#!/usr/bin/env python3
"""
Setup script for OCTO-AGI
"""

import os
import sys


def check_python_version():
    """Check if Python version meets requirements."""
    if sys.version_info < (3, 8):
        print("Error: Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✓ Python version: {sys.version.split()[0]}")
    return True


def check_dependencies():
    """Check if required dependencies are available."""
    print("\nChecking dependencies...")
    
    # Map package names to their import names
    required = {
        "numpy": "numpy",
        "scipy": "scipy", 
        "pyyaml": "yaml"
    }
    missing = []
    
    for package_name, import_name in required.items():
        try:
            __import__(import_name)
            print(f"  ✓ {package_name}")
        except ImportError:
            print(f"  ✗ {package_name} (missing)")
            missing.append(package_name)
    
    if missing:
        print("\nMissing dependencies detected.")
        print("Please install them with:")
        print("  pip install -r requirements.txt")
        return False
    
    return True


def create_directories():
    """Create necessary directories."""
    print("\nCreating project directories...")
    
    dirs = ["src", "tests", "examples", "docs", "logs"]
    
    for directory in dirs:
        os.makedirs(directory, exist_ok=True)
        print(f"  ✓ {directory}/")
    
    return True


def create_example_config():
    """Create example configuration file."""
    print("\nCreating example configuration...")
    
    config_content = """# OCTO-AGI Configuration Example
# Copy this file to .env and modify as needed

# System Settings
DEBUG=false
LOG_LEVEL=INFO

# UMG OS Settings
UMG_ENABLED=true

# Tetrahedral Spatial Reasoning Settings
TSR_ENABLED=true

# Deschooled Consciousness Settings
DC_ENABLED=true
"""
    
    config_path = os.path.join("examples", "config.example")
    with open(config_path, "w") as f:
        f.write(config_content)
    
    print(f"  ✓ {config_path}")
    return True


def main():
    """Main setup function."""
    print("=" * 60)
    print("OCTO-AGI Setup")
    print("=" * 60)
    print()
    
    steps = [
        ("Checking Python version", check_python_version),
        ("Checking dependencies", check_dependencies),
        ("Creating directories", create_directories),
        ("Creating example configuration", create_example_config),
    ]
    
    for step_name, step_func in steps:
        if not step_func():
            print(f"\n✗ Setup failed at: {step_name}")
            return 1
    
    print("\n" + "=" * 60)
    print("✓ Setup completed successfully!")
    print("=" * 60)
    print()
    print("Next steps:")
    print("  1. Review the example configuration in examples/config.example")
    print("  2. Run the system with: python main.py")
    print("  3. Try interactive mode: python main.py --interactive")
    print()
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
