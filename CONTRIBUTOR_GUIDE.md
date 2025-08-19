# Complete Codebase Documentation and File Reference

Comprehensive explanation of every file, directory, and component in the data processing codebase. Whether you're a junior developer just starting or a senior contributor, this guide will help you understand the entire system quickly.

## Table of Contents

1. [Overview](#overview)
2. [Directory Structure](#directory-structure)
3. [Core Source Code](#core-source-code)
4. [Testing Framework](#testing-framework)
5. [Configuration Files](#configuration-files)
6. [VS Code Integration](#vs-code-integration)
7. [Development Tools](#development-tools)
8. [Data Files](#data-files)
9. [Getting Started Guide](#getting-started-guide)
10. [Development Workflow](#development-workflow)

---

## Overview

A **data cleaning and manipulation system** that:

- Reads CSV files containing person data (name, birthday, age)
- Cleans name formatting issues (capitalization, extra spaces)
- Validates data quality and structure
- Outputs cleaned data in efficient Parquet format
- Provides comprehensive testing and debugging capabilities

**Target Use Case**: Processing messy CSV data with name formatting issues, commonly found in real-world datasets.

---

## Directory Structure

```
/home/burhan/github/python/
├── .vscode/                     # VS Code workspace configuration
├── src/                         # Main source code
├── tests/                       # Unit and integration tests
├── data/                        # Input and output data files
├── .venv/                       # Python virtual environment (auto-generated)
├── data_processor.egg-info/     # Package metadata (auto-generated)
├── .pytest_cache/               # Pytest cache (auto-generated)
└── [configuration files]       # Various config files explained below
```

---

## Core Source Code

### `src/__init__.py`

**Purpose**: Makes `src` a Python package
**Content**: Package metadata (version, author, email)
**When to modify**: When updating package information

```python
"""Data processing package for cleaning and manipulating CSV data."""
__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"
```

### `src/main.py`

**Purpose**: Command-line interface (CLI) entry point
**What it does**:

- Provides 3 main commands: `generate`, `process`, `summary`
- Handles command-line arguments parsing
- Sets up logging configuration
- Orchestrates the data processing workflow

**Key Functions**:

- `main()`: Main entry point with argument parsing
- `setup_logging()`: Configures logging levels
- Command handlers for each CLI operation

**Usage Examples**:

```bash
python src/main.py generate --rows 500                    # Generate sample data
python src/main.py process input.csv output.parquet       # Process data
python src/main.py summary data.parquet                   # Get data summary
```

**When to modify**:

- Adding new CLI commands
- Changing command-line interface
- Adding new features to the main workflow

### `src/data_processor/__init__.py`

**Purpose**: Makes `data_processor` a Python package and defines public API
**Content**: Imports main classes and functions that users should access
**What it exports**:

- `DataCleaner`: Main data processing class
- `validate_csv_columns`: CSV validation function
- `generate_sample_data`: Sample data generation function

**When to modify**: When adding new public functions or classes

### `src/data_processor/cleaner.py`

**Purpose**: Core data cleaning and manipulation logic
**Main Class**: `DataCleaner`

**Key Methods**:

- `clean_names()`: Fixes name capitalization and spacing
- `validate_data()`: Checks data quality and structure
- `process_csv_to_parquet()`: Main processing pipeline
- `get_data_summary()`: Generates data statistics

**Features**:

- Configurable logging
- Error handling with informative messages
- Progress tracking
- Type hints for better code documentation

**Example Usage**:

```python
from src.data_processor import DataCleaner

cleaner = DataCleaner()
success = cleaner.process_csv_to_parquet('input.csv', 'output.parquet')
summary = cleaner.get_data_summary('output.parquet')
```

**When to modify**:

- Adding new data cleaning algorithms
- Changing validation rules
- Adding new output formats

### `src/data_processor/utils.py`

**Purpose**: Utility functions used across the codebase
**Key Functions**:

1. **`normalize_name(name: str) -> str`**

   - Fixes capitalization and spacing in names
   - Handles edge cases (None, empty strings, non-strings)
   - Example: "john doe" → "John Doe"

2. **`validate_csv_columns(file_path, required_columns) -> bool`**

   - Checks if CSV has required columns
   - Validates file existence and format
   - Returns True if valid, False otherwise

3. **`calculate_age_from_birthday(birthday, reference_date) -> int`**

   - Calculates age from birthday string
   - Handles leap years correctly
   - Returns age in years

4. **`generate_sample_data(num_rows, output_file) -> DataFrame`**

   - Creates realistic sample data with intentional formatting issues
   - Uses Faker library for realistic names and dates
   - Introduces 30% lowercase names and 20% extra spaces

5. **`get_file_info(file_path) -> Tuple[int, List[str]]`**
   - Returns basic CSV file information
   - Returns (row_count, column_names)

**When to modify**:

- Adding new utility functions
- Changing data generation logic
- Adding new validation rules

---

## Testing Framework

### `tests/__init__.py`

**Purpose**: Makes `tests` a Python package
**Content**: Minimal package initialization

### `tests/test_cleaner.py`

**Purpose**: Tests for the `DataCleaner` class
**Test Coverage**:

- Name cleaning functionality
- Data validation
- CSV to Parquet conversion
- Data summary generation
- Error handling scenarios
- Integration workflows

**Test Classes**:

- `TestCleanNames`: Tests name cleaning methods
- `TestValidateData`: Tests data validation
- `TestProcessCsvToParquet`: Tests main processing pipeline
- `TestGetDataSummary`: Tests summary generation
- `TestDataCleanerIntegration`: End-to-end workflow tests

**Key Testing Patterns**:

- Uses pytest fixtures for setup/teardown
- Creates temporary files for safe testing
- Tests both success and failure scenarios
- Uses parameterized tests for multiple inputs

### `tests/test_utils.py`

**Purpose**: Tests for utility functions
**Test Coverage**:

- Name normalization edge cases
- Age calculation accuracy
- CSV validation scenarios
- Sample data generation
- File information retrieval

**Test Classes**:

- `TestNormalizeName`: Tests name cleaning algorithm
- `TestCalculateAgeFromBirthday`: Tests age calculation
- `TestValidateCsvColumns`: Tests CSV validation
- `TestGenerateSampleData`: Tests data generation
- `TestGetFileInfo`: Tests file information extraction

**Testing Best Practices Used**:

- Descriptive test names
- Clear test documentation
- Isolated test cases
- Proper exception testing
- Temporary file cleanup

---

## Configuration Files

### `requirements.txt`

**Purpose**: Lists all Python package dependencies
**Content**:

```
pandas==2.1.4      # Data manipulation and analysis
pyarrow==14.0.2     # Parquet file support
pytest==7.4.3      # Testing framework
pytest-cov==4.1.0  # Test coverage reporting
black==23.12.1     # Code formatting
flake8==6.1.0      # Code linting
isort==5.13.2      # Import sorting
faker==20.1.0      # Fake data generation
```

**When to modify**: When adding, removing, or updating dependencies

### `setup.py`

**Purpose**: Package installation and distribution configuration
**What it defines**:

- Package metadata (name, version, description)
- Dependencies and optional dependencies
- Python version requirements
- Package classifiers for PyPI

**Key Sections**:

- `install_requires`: Runtime dependencies
- `extras_require`: Development dependencies
- `python_requires`: Minimum Python version
- `packages`: Which packages to include

**When to modify**: When changing package metadata or dependencies

### `pytest.ini`

**Purpose**: Pytest configuration
**Configuration Options**:

- Test discovery patterns
- Default command-line options
- Custom markers for test organization
- Test paths

**When to modify**: When changing test organization or adding new test types

### `pyproject.toml`

**Purpose**: Modern Python configuration (used by Black formatter)
**Configuration for**:

- Black code formatting rules
- Line length settings (88 characters)
- File inclusion/exclusion patterns

**When to modify**: When changing code formatting rules

### `.flake8`

**Purpose**: Flake8 linter configuration
**Configuration Options**:

- Maximum line length
- Error codes to ignore
- Files to exclude from linting
- Per-file ignore rules

**When to modify**: When adjusting code quality rules

### `.isort.cfg`

**Purpose**: Import sorting configuration
**Configuration Options**:

- Black profile compatibility
- Line length settings
- Import grouping rules

**When to modify**: When changing import organization rules

### `.gitignore`

**Purpose**: Tells Git which files to ignore
**Ignores**:

- Python cache files (`__pycache__/`, `*.pyc`)
- Virtual environments (`.venv/`, `venv/`)
- IDE files (`.vscode/settings.json`, `.idea/`)
- Test artifacts (`.pytest_cache/`, `.coverage`)
- Generated data files (but keeps directory structure)

**When to modify**: When adding new types of generated files to ignore

---

## VS Code Integration

### `.vscode/launch.json`

**Purpose**: Debug configurations for VS Code
**Debug Scenarios**:

1. **"Python: Run Main Application"**: Debug main CLI with arguments
2. **"Python: Process CSV to Parquet"**: Debug data processing workflow
3. **"Python: Run Current Test File"**: Debug tests in current file
4. **"Python: Run All Tests"**: Debug entire test suite
5. **"Python: Run Tests with Coverage"**: Debug tests with coverage
6. **"Python: Debug Specific Test"**: Debug individual test method
7. **"Python: Debug Data Processing"**: Debug example workflow

**Each configuration includes**:

- Program/module to run
- Command-line arguments
- Environment variables (PYTHONPATH)
- Console settings

**When to modify**: When adding new debug scenarios or changing arguments

### `.vscode/settings.json`

**Purpose**: VS Code workspace settings
**Configuration Areas**:

- **Python Environment**: Points to virtual environment
- **Testing**: Enables pytest, disables unittest
- **Linting**: Enables Flake8, disables Pylint
- **Formatting**: Sets Black as formatter
- **Auto-actions**: Format on save, organize imports
- **File Exclusions**: Hides generated files from explorer

**When to modify**: When changing development tools or preferences

### `.vscode/tasks.json`

**Purpose**: Automated tasks for common development actions
**Available Tasks**:

1. **"Run Tests"**: Execute all tests (default test task)
2. **"Run Tests with Coverage"**: Execute tests with coverage report
3. **"Generate Sample Data"**: Create sample CSV data
4. **"Process CSV to Parquet"**: Run data processing pipeline
5. **"Format Code (Black)"**: Format all code files
6. **"Lint Code (Flake8)"**: Check code quality
7. **"Sort Imports (isort)"**: Organize import statements

**Task Features**:

- Uses virtual environment Python
- Sets proper environment variables
- Configures output presentation
- Groups related tasks

**When to modify**: When adding new development tasks or changing build processes

---

## Development Tools

### `debug_example.py`

**Purpose**: Example script demonstrating debugging workflow
**What it does**:

1. Sets up debug-level logging
2. Generates sample data with formatting issues
3. Creates DataCleaner instance
4. Processes data with step-by-step logging
5. Gets summary of processed data

**Debugging Features**:

- Strategic breakpoint locations in comments
- Detailed logging at each step
- Data inspection points
- Error handling examples

**Usage**:

- Run directly: `python debug_example.py`
- Debug in VS Code: Use "Python: Debug Data Processing" configuration

**When to modify**: When demonstrating new features or debugging scenarios

---

## Data Files

### `data/input/`

**Purpose**: Storage for input CSV files
**Contents**:

- `.gitkeep`: Keeps empty directory in Git
- `sample.csv`: Generated sample data (500 rows by default)
- `debug_sample.csv`: Smaller sample for debugging (50 rows)

**Data Format**: CSV with columns: name, birthday, age
**Example Issues in Generated Data**:

- Lowercase names: "john doe"
- Extra spaces: "mary jane"
- Mixed case: "ALICE smith"

### `data/output/`

**Purpose**: Storage for processed output files
**Contents**:

- `.gitkeep`: Keeps empty directory in Git
- `cleaned.parquet`: Main processed output
- `debug_cleaned.parquet`: Debug processed output

**Output Format**: Parquet with cleaned data
**Improvements Made**:

- Proper capitalization: "John Doe"
- Normalized spacing: "Mary Jane"
- Validated data structure

---

## Getting Started Guide

### For New Contributors

1. **Clone and Setup**:

   ```bash
   git clone <repository-url>
   cd python
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   pip install -e .
   ```

2. **Verify Installation**:

   ```bash
   pytest tests/ -v              # Run tests
   python src/main.py --help     # Check CLI
   ```

3. **Generate and Process Sample Data**:

   ```bash
   python src/main.py generate --rows 100
   python src/main.py process data/input/sample.csv data/output/cleaned.parquet
   python src/main.py summary data/output/cleaned.parquet
   ```

4. **Open in VS Code**:
   ```bash
   code .                        # Opens workspace with all configurations
   ```

### For Code Review

**Key Areas to Review**:

1. **Logic**: `src/data_processor/cleaner.py` - Main business logic
2. **Utilities**: `src/data_processor/utils.py` - Helper functions
3. **Tests**: `tests/` - Test coverage and quality
4. **CLI**: `src/main.py` - User interface
5. **Config**: Various config files - Development setup

**Quality Checks**:

```bash
pytest tests/ --cov=src           # Test coverage
black --check src tests          # Code formatting
flake8 src tests                 # Code linting
```

---

## Development Workflow

### Daily Development

1. **Start Development Session**:

   ```bash
   source .venv/bin/activate     # Activate virtual environment
   code .                        # Open VS Code
   ```

2. **Run Tests During Development**:

   - Use VS Code Task: `Ctrl+Shift+P` → "Tasks: Run Task" → "Run Tests"
   - Or terminal: `pytest tests/ -v`

3. **Debug Issues**:

   - Set breakpoints in code
   - Press `F5` in VS Code
   - Choose appropriate debug configuration

4. **Code Quality Checks**:
   - Use VS Code Tasks for formatting and linting
   - Or run manually: `black src tests && flake8 src tests`

### Adding New Features

1. **Write Tests First** (TDD approach):

   - Add test cases in appropriate `tests/test_*.py` file
   - Run tests to see them fail: `pytest tests/test_new_feature.py -v`

2. **Implement Feature**:

   - Add code in appropriate `src/` module
   - Run tests to see them pass

3. **Update Documentation**:

   - Update docstrings in code
   - Update this documentation if adding new files
   - Update README.md if changing user interface

4. **Quality Assurance**:
   - Run full test suite: `pytest tests/ --cov=src`
   - Check code formatting: `black --check src tests`
   - Check linting: `flake8 src tests`

### Debugging Workflow

1. **For Application Issues**:

   - Use "Python: Debug Data Processing" configuration
   - Set breakpoints in `debug_example.py` or main code
   - Step through workflow

2. **For Test Issues**:

   - Open failing test file
   - Use "Python: Run Current Test File" configuration
   - Set breakpoints in test methods

3. **For Specific Functions**:
   - Use "Python: Debug Specific Test" configuration
   - Modify test name in launch configuration
   - Debug individual test methods

### Best Practices Enforced

1. **Code Quality**:

   - Black formatting (88 character lines)
   - Flake8 linting rules
   - Type hints throughout
   - Comprehensive docstrings

2. **Testing**:

   - High test coverage (99%+ for core modules)
   - Both unit and integration tests
   - Edge case testing
   - Proper test isolation

3. **Documentation**:

   - Clear docstrings with examples
   - Type hints for all functions
   - README and documentation
   - Inline comments for complex logic

4. **Version Control**:
   - Meaningful commit messages
   - Proper .gitignore configuration
   - No generated files in repository

This documentation provides everything needed for contributors at any level to understand, use, and extend the codebase effectively.
