# Codebase Structure

This Python data processing codebase follows best practices for organization, testing, and debugging. Here's the complete structure:

```
/home/burhan/github/python/
├── .vscode/
│   ├── launch.json          # Debug configurations for VS Code
│   ├── settings.json        # VS Code workspace settings
│   └── tasks.json          # Build and test tasks
├── src/
│   ├── __init__.py
│   ├── data_processor/
│   │   ├── __init__.py
│   │   ├── cleaner.py       # Main DataCleaner class
│   │   └── utils.py         # Utility functions
│   └── main.py              # CLI entry point
├── tests/
│   ├── __init__.py
│   ├── test_cleaner.py      # Tests for DataCleaner
│   └── test_utils.py        # Tests for utility functions
├── data/
│   ├── input/
│   │   ├── .gitkeep
│   │   └── sample.csv       # Generated sample data
│   └── output/
│       ├── .gitkeep
│       └── cleaned.parquet  # Processed output
├── .venv/                   # Python virtual environment
├── requirements.txt         # Dependencies
├── setup.py                # Package setup configuration
├── pytest.ini             # Pytest configuration
├── pyproject.toml          # Black formatter configuration
├── .flake8                 # Flake8 linter configuration
├── .isort.cfg              # Import sorting configuration
├── .gitignore              # Git ignore patterns
├── debug_example.py        # Example script for debugging
└── README.md               # Documentation
```

## Key Features Implemented

### 1. **Data Processing Pipeline**

- **CSV Input**: Reads CSV files with name, birthday, and age columns
- **Data Cleaning**: Fixes capitalization issues and removes extra spaces from names
- **Validation**: Validates data structure and quality
- **Parquet Output**: Converts cleaned data to efficient Parquet format

### 2. **Name Cleaning Algorithm**

- Capitalizes first letters of names and surnames
- Removes extra spaces between words
- Handles edge cases (empty strings, None values, non-strings)
- Preserves special characters like apostrophes and hyphens

### 3. **Comprehensive Testing**

- **41 unit tests** covering all functionality
- **99% code coverage** for core modules
- Test fixtures and parameterized tests
- Integration tests for complete workflow
- Temporary file handling for safe testing

### 4. **Development Tools & Best Practices**

- **Black** code formatting (88 character line length)
- **Flake8** linting with proper configuration
- **isort** import sorting with Black compatibility
- **Type hints** throughout the codebase
- **Proper logging** with configurable levels
- **Error handling** with informative messages

### 5. **VS Code Integration & Debugging**

- **Debug configurations** for multiple scenarios:
  - Run main application with arguments
  - Process CSV to Parquet
  - Run current test file
  - Run all tests
  - Run tests with coverage
  - Debug specific test methods
  - Debug data processing workflow
- **Tasks** for common development actions
- **Settings** for Python environment and formatting

### 6. **CLI Interface**

Three main commands available:

```bash
# Generate sample data
python src/main.py generate --rows 500 --output data/input/sample.csv

# Process CSV to Parquet
python src/main.py process input.csv output.parquet

# Get data summary
python src/main.py summary data.parquet
```

## How to Debug

### 1. **Using VS Code Debug Configuration**

1. Open the codebase in VS Code
2. Set breakpoints in the code
3. Press F5 or use the Debug panel
4. Choose from available configurations:
   - "Python: Debug Data Processing" - runs debug_example.py
   - "Python: Debug Specific Test" - runs a specific test method
   - "Python: Run Current Test File" - runs tests in the current file

### 2. **Debugging Tests**

1. Open a test file (e.g., `tests/test_cleaner.py`)
2. Set breakpoints in test methods
3. Use "Python: Run Current Test File" configuration
4. Or debug specific test: "Python: Debug Specific Test"

### 3. **Step-by-step Debugging**

The `debug_example.py` script provides a complete workflow example:

1. Generates sample data with formatting issues
2. Creates DataCleaner instance
3. Processes CSV to Parquet (with breakpoints for inspection)
4. Gets summary of processed data

### 4. **Debugging Tips**

- Set breakpoints at key points: data loading, name cleaning, validation
- Use the Debug Console to inspect variables
- Watch expressions to monitor data changes
- Step into functions to see detailed execution

## Running the Complete Workflow

1. **Setup Environment**:

   ```bash
   pip install -r requirements.txt
   pip install -e .
   ```

2. **Generate Sample Data**:

   ```bash
   python src/main.py generate --rows 500
   ```

3. **Process Data**:

   ```bash
   python src/main.py process data/input/sample.csv data/output/cleaned.parquet
   ```

4. **Run Tests**:

   ```bash
   pytest tests/ -v --cov=src
   ```

5. **Debug in VS Code**:
   - Open VS Code
   - Press F5
   - Choose "Python: Debug Data Processing"
   - Set breakpoints and step through code

Enterprise-level Python development practices are demonstrated with proper structure, testing, and debugging capabilities.
