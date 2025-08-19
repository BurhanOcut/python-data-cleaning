# Data Cleaning and Manipulation Project

A production-ready Python project that demonstrates enterprise-level data cleaning and manipulation using pandas, with comprehensive testing, debugging setup, and development best practices.

## Quick Start

```bash
# Setup
git clone https://github.com/BurhanOcut/python-data-cleaning.git
cd python-data-cleaning
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .

# Generate sample data
python src/main.py generate --rows 500

# Process data
python src/main.py process data/input/sample.csv data/output/cleaned.parquet

# View results
python src/main.py summary data/output/cleaned.parquet
```

## ✨ Features

- **Data Processing Pipeline**: Reads CSV → Cleans data → Outputs Parquet
- **Name Cleaning Algorithm**: Fixes capitalization and spacing issues
- **Data Validation**: Comprehensive quality checks and error handling
- **CLI Interface**: Easy-to-use command-line tools
- **Testing Suite**: 41 unit tests with 99% code coverage
- **VS Code Integration**: Complete debugging and development setup
- **Development Tools**: Black, Flake8, isort, pytest configured
- **Documentation**: Comprehensive guides for all skill levels

## 📁 Project Structure

```
├── src/                         # Main source code
│   ├── __init__.py             # Package metadata
│   ├── data_processor/         # Core data processing module
│   │   ├── __init__.py        # Public API exports
│   │   ├── cleaner.py         # DataCleaner class (main logic)
│   │   └── utils.py           # Utility functions
│   └── main.py                # CLI entry point
├── tests/                      # Comprehensive test suite
│   ├── __init__.py
│   ├── test_cleaner.py        # Tests for DataCleaner
│   └── test_utils.py          # Tests for utilities
├── data/                       # Data storage
│   ├── input/                 # Input CSV files
│   └── output/                # Processed Parquet files
├── .vscode/                   # VS Code configuration
│   ├── launch.json           # Debug configurations
│   ├── settings.json         # Workspace settings
│   └── tasks.json            # Development tasks
├── requirements.txt           # Dependencies
├── setup.py                  # Package configuration
├── pytest.ini               # Test configuration
├── pyproject.toml           # Black formatter config
├── .flake8                  # Linter configuration
├── .isort.cfg               # Import sorting config
├── .gitignore               # Git ignore rules
└── debug_example.py         # Debugging example script
```

## Development Setup

### Prerequisites

- Python 3.8+
- VS Code (recommended for debugging)
- Git

### Installation

1. **Clone and setup virtual environment**:

```bash
git clone https://github.com/BurhanOcut/python-data-cleaning.git
cd python-data-cleaning
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. **Install dependencies**:

```bash
pip install -r requirements.txt
pip install -e .
```

3. **Verify installation**:

```bash
pytest tests/ -v              # Run tests
python src/main.py --help     # Check CLI
```

4. **Open in VS Code** (for debugging support):

```bash
code .
```

## 💻 Usage

### Command Line Interface

The project provides three main commands:

#### Generate Sample Data

```bash
python src/main.py generate --rows 500 --output data/input/sample.csv
```

Creates realistic sample data with intentional formatting issues:

- Lowercase names: `"john doe"`
- Extra spaces: `"mary  jane"`
- Mixed case: `"ALICE smith"`

#### Process Data

```bash
python src/main.py process data/input/sample.csv data/output/cleaned.parquet
```

Cleans the data and converts to Parquet format:

- Fixes capitalization: `"john doe"` → `"John Doe"`
- Removes extra spaces: `"mary  jane"` → `"Mary Jane"`
- Validates data quality and structure

#### Get Data Summary

```bash
python src/main.py summary data/output/cleaned.parquet
```

Displays statistics about the processed data:

- Row count and column information
- Age statistics (min, max, mean, median)
- Data quality metrics

### Programmatic Usage

```python
from src.data_processor import DataCleaner

# Create cleaner instance
cleaner = DataCleaner()

# Process CSV to Parquet
success = cleaner.process_csv_to_parquet(
    'data/input/sample.csv',
    'data/output/cleaned.parquet'
)

# Get data summary
summary = cleaner.get_data_summary('data/output/cleaned.parquet')
print(f"Processed {summary['total_rows']} rows")
```

## 🧪 Testing

### Run All Tests

```bash
pytest tests/ -v
```

### Run Tests with Coverage

```bash
pytest tests/ --cov=src --cov-report=html
```

Generates HTML coverage report in `htmlcov/` directory.

### Run Specific Tests

```bash
pytest tests/test_cleaner.py::TestCleanNames::test_clean_names_basic -v
```

### Test Organization

- **`tests/test_cleaner.py`**: Tests for DataCleaner class (20 tests)
- **`tests/test_utils.py`**: Tests for utility functions (21 tests)
- **Coverage**: 99% for core modules, 41 total tests

## 🐛 Debugging

### VS Code Debug Configurations

Press `F5` in VS Code and choose from:

1. **"Python: Debug Data Processing"**: Step through complete workflow
2. **"Python: Run Current Test File"**: Debug tests in current file
3. **"Python: Debug Specific Test"**: Debug individual test method
4. **"Python: Run All Tests"**: Debug entire test suite

### Debug Example Script

```bash
python debug_example.py
```

Runs a complete workflow with debug logging and strategic breakpoint locations.

### Setting Breakpoints

1. Open any `.py` file in VS Code
2. Click in the left margin to set breakpoints
3. Press `F5` and choose debug configuration
4. Use Debug Console to inspect variables

## 🛠 Development Tools

### Code Formatting

```bash
black src tests                # Format code
isort src tests               # Sort imports
flake8 src tests              # Check linting
```

### VS Code Tasks

Use `Ctrl+Shift+P` → "Tasks: Run Task":

- **Run Tests**: Execute test suite
- **Format Code (Black)**: Auto-format all files
- **Lint Code (Flake8)**: Check code quality
- **Process CSV to Parquet**: Run data processing

## Data Flow

```
Input CSV → Validation → Name Cleaning → Quality Checks → Parquet Output
    ↓           ↓            ↓              ↓              ↓
sample.csv  Structure   Capitalization  Data Types   cleaned.parquet
            Columns     Extra Spaces    Age Ranges
            File Format Missing Values  Birthday Format
```

## Key Components Explained

### DataCleaner Class (`src/data_processor/cleaner.py`)

The heart of the application that orchestrates the data processing pipeline:

- **`clean_names()`**: Fixes name formatting issues
- **`validate_data()`**: Ensures data quality and structure
- **`process_csv_to_parquet()`**: Main processing workflow
- **`get_data_summary()`**: Generates data statistics

### Utility Functions (`src/data_processor/utils.py`)

Helper functions used throughout the project:

- **`normalize_name()`**: Core name cleaning algorithm
- **`validate_csv_columns()`**: CSV structure validation
- **`generate_sample_data()`**: Creates realistic test data
- **`calculate_age_from_birthday()`**: Age calculation with leap year handling

### CLI Interface (`src/main.py`)

Command-line interface providing three main operations:

- Argument parsing with detailed help
- Logging configuration
- Error handling and user feedback

## 📚 Documentation

Comprehensive documentation is available for contributors at all levels:

- **[README.md](README.md)** ← You are here - Project overview and quick start
- **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** - Handy command reference and troubleshooting
- **[CONTRIBUTOR_GUIDE.md](CONTRIBUTOR_GUIDE.md)** - Complete explanation of every file and component
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - Architecture overview and workflows
- **[ALGORITHMS.md](ALGORITHMS.md)** - Technical details of data processing algorithms
- **[FILE_INVENTORY.md](FILE_INVENTORY.md)** - Complete file listing with usage guide

**Quick Navigation**:

- **New to the codebase?** Start with this README, then check [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
- **Need to understand a specific file?** See [CONTRIBUTOR_GUIDE.md](CONTRIBUTOR_GUIDE.md)
- **Want to extend the algorithms?** Read [ALGORITHMS.md](ALGORITHMS.md)
- **Looking for a specific file?** Check [FILE_INVENTORY.md](FILE_INVENTORY.md)

## 🔍 Code Quality Standards

Enterprise-level Python development practices are followed:

- **Code Formatting**: Black (88 character lines)
- **Linting**: Flake8 with proper configuration
- **Import Sorting**: isort with Black compatibility
- **Type Hints**: Throughout codebase
- **Testing**: 99% coverage with pytest
- **Documentation**: Comprehensive docstrings and guides
- **Version Control**: Proper .gitignore and commit practices

## Production Readiness

Production-ready patterns are demonstrated:

- **Error Handling**: Comprehensive exception handling
- **Logging**: Configurable logging levels
- **Configuration**: Externalized settings
- **Testing**: High coverage with edge cases
- **Documentation**: Complete contributor guides
- **Debugging**: Full VS Code integration

## 🤝 Contributing

1. **For New Contributors**: Start with [CONTRIBUTOR_GUIDE.md](CONTRIBUTOR_GUIDE.md)
2. **For Architecture Overview**: See [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
3. **For Code Changes**:
   - Write tests first (TDD approach)
   - Run `pytest tests/ --cov=src` before committing
   - Use VS Code debug configurations for testing
   - Follow existing code patterns and documentation

## License

Licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

Educational example demonstrating Python best practices for data processing, testing, and development workflows.

---

**For detailed explanations of every file and component, see [CONTRIBUTOR_GUIDE.md](CONTRIBUTOR_GUIDE.md)**
