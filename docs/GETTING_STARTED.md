# Getting Started with OCTO-AGI

Welcome to OCTO-AGI! This guide will help you get up and running quickly.

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/GitMonsters/octo-agi.git
cd octo-agi
```

### Step 2: Install Python Dependencies

Make sure you have Python 3.8+ installed, then run:

```bash
pip install -r requirements.txt
```

For development, also install dev dependencies:

```bash
pip install -r requirements-dev.txt
```

### Step 3: Run Setup

```bash
python setup.py
```

This will:
- Verify your Python version
- Check dependencies
- Create necessary directories
- Generate example configuration files

## Running OCTO-AGI

### Basic Usage

To run the system in standard mode:

```bash
python main.py
```

### Interactive Mode

For an interactive experience:

```bash
python main.py --interactive
```

In interactive mode, you can:
- Type `help` to see available commands
- Type `status` to check system status
- Type `exit` to quit

### Additional Options

- `--verbose` or `-v`: Enable verbose output
- `--version`: Display version information
- `--help`: Show all available options

## Project Structure

```
octo-agi/
├── src/              # Core source code
├── tests/            # Test files
├── examples/         # Example configurations
├── docs/             # Documentation
├── main.py           # Main entry point
├── setup.py          # Setup script
├── requirements.txt  # Dependencies
└── README.md         # Project overview
```

## Next Steps

1. **Explore the Code**: Check out the `src/` directory
2. **Read the Documentation**: Browse files in `docs/`
3. **Try Examples**: Look at configurations in `examples/`
4. **Run Tests**: Execute `pytest tests/` (after installing dev dependencies)

## Troubleshooting

### Python Version Issues

If you see Python version errors, ensure you have Python 3.8+:

```bash
python --version
```

### Missing Dependencies

If dependencies are missing:

```bash
pip install -r requirements.txt
```

### Permission Issues

On Unix-like systems, you may need to make scripts executable:

```bash
chmod +x main.py setup.py
```

## Getting Help

- Check the [README.md](../README.md) for project overview
- Read [CONTRIBUTING.md](../CONTRIBUTING.md) for development guidelines
- Open an issue on GitHub for bugs or questions

Happy exploring!
