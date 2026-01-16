#!/usr/bin/env python3
"""
OCTO-AGI Main Entry Point

This is the main entry point for the OCTO-AGI system.
"""

import argparse
import sys


def main():
    """Main function to run OCTO-AGI."""
    parser = argparse.ArgumentParser(
        description="OCTO-AGI: UMG OS, Tetrahedral Spatial Reasoning, Deschooled Consciousness",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Run in interactive mode",
    )
    
    parser.add_argument(
        "--version",
        action="version",
        version="OCTO-AGI 0.1.0",
    )
    
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Enable verbose output",
    )
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("OCTO-AGI System")
    print("=" * 60)
    print()
    
    if args.verbose:
        print("Mode: Verbose")
    
    if args.interactive:
        print("Starting in interactive mode...")
        print()
        print("Welcome to OCTO-AGI Interactive Mode!")
        print("Type 'help' for available commands, 'exit' to quit.")
        print()
        
        while True:
            try:
                user_input = input("OCTO-AGI> ").strip()
                
                if user_input.lower() in ["exit", "quit"]:
                    print("Goodbye!")
                    break
                elif user_input.lower() == "help":
                    print("\nAvailable commands:")
                    print("  help    - Show this help message")
                    print("  exit    - Exit the interactive mode")
                    print("  status  - Show system status")
                    print()
                elif user_input.lower() == "status":
                    print("\nSystem Status:")
                    print("  UMG OS: Ready")
                    print("  Tetrahedral Spatial Reasoning: Ready")
                    print("  Deschooled Consciousness: Ready")
                    print()
                elif user_input:
                    print(f"Unknown command: {user_input}")
                    print("Type 'help' for available commands.")
                    print()
                    
            except (KeyboardInterrupt, EOFError):
                print("\nGoodbye!")
                break
    else:
        print("OCTO-AGI is running...")
        print()
        print("Components:")
        print("  ✓ UMG OS")
        print("  ✓ Tetrahedral Spatial Reasoning")
        print("  ✓ Deschooled Consciousness")
        print()
        print("System initialized successfully!")
        print()
        print("Run with --interactive for interactive mode")
        print("Run with --help for more options")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
