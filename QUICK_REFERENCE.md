# Quick Reference Card

This is a handy reference for common tasks and commands in the data processing project.

## 🏃‍♂️ Quick Commands

### Setup (One Time)

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
```

### Daily Development

```bash
source .venv/bin/activate           # Activate environment
code .                              # Open VS Code
pytest tests/ -v                    # Run tests
python src/main.py generate         # Generate sample data
python src/main.py process data/input/sample.csv data/output/cleaned.parquet
```

### Code Quality

```bash
black src tests                     # Format code
flake8 src tests                    # Lint code
isort src tests                     # Sort imports
pytest tests/ --cov=src             # Test with coverage
```

## Main Components at a Glance

| File                            | Purpose       | Key Functions                                |
| ------------------------------- | ------------- | -------------------------------------------- |
| `src/main.py`                   | CLI interface | `generate`, `process`, `summary` commands    |
| `src/data_processor/cleaner.py` | Core logic    | `DataCleaner.process_csv_to_parquet()`       |
| `src/data_processor/utils.py`   | Utilities     | `normalize_name()`, `generate_sample_data()` |
| `tests/test_cleaner.py`         | Main tests    | Tests for DataCleaner class                  |
| `tests/test_utils.py`           | Utility tests | Tests for utility functions                  |
| `debug_example.py`              | Debug demo    | Complete workflow example                    |

## 🐛 Debug Shortcuts

### In VS Code:

1. Press `F5` → Choose debug configuration
2. Set breakpoints by clicking in left margin
3. Use Debug Console to inspect variables

### Debug Configurations:

- **"Python: Debug Data Processing"** → Step through complete workflow
- **"Python: Run Current Test File"** → Debug tests in current file
- **"Python: Debug Specific Test"** → Debug one test method

## Sample Data Examples

### Input CSV (with issues):

```csv
name,birthday,age
john doe,1990-01-01,33
MARY jane,1985-05-15,38
bob  smith,1992-12-25,30
```

### Output Parquet (cleaned):

```
     Name    Birthday  Age
John Doe   1990-01-01   33
Mary Jane  1985-05-15   38
Bob Smith  1992-12-25   30
```

## Configuration Files Quick Guide

| File                    | Controls         | Modify When                |
| ----------------------- | ---------------- | -------------------------- |
| `requirements.txt`      | Dependencies     | Adding/updating packages   |
| `setup.py`              | Package metadata | Changing project info      |
| `pytest.ini`            | Test settings    | Changing test organization |
| `.flake8`               | Code linting     | Adjusting quality rules    |
| `pyproject.toml`        | Black formatting | Changing formatting rules  |
| `.vscode/launch.json`   | Debug configs    | Adding debug scenarios     |
| `.vscode/settings.json` | VS Code settings | Changing editor behavior   |
| `.vscode/tasks.json`    | Automated tasks  | Adding development tasks   |

## 🎓 Learning Path

### For Beginners:

1. Start with `README.md` → Overview and quick start
2. Run the commands in "Quick Commands" section
3. Explore `debug_example.py` to understand workflow
4. Read `CONTRIBUTOR_GUIDE.md` for detailed explanations

### For Experienced Developers:

1. Review `PROJECT_STRUCTURE.md` → Architecture overview
2. Examine test files to understand expected behavior
3. Look at VS Code configurations for development setup
4. Review code quality configurations

### For Code Review:

1. Check `src/data_processor/cleaner.py` → Main business logic
2. Verify test coverage: `pytest tests/ --cov=src`
3. Run quality checks: `black --check src tests && flake8 src tests`
4. Test debugging setup: Open VS Code and press F5

## 🚨 Troubleshooting

### Common Issues:

#### "ModuleNotFoundError"

```bash
pip install -e .                    # Install package in development mode
export PYTHONPATH=$(pwd)            # Or set PYTHONPATH
```

#### "Command not found: python"

```bash
python3 src/main.py generate        # Use python3 instead of python
```

#### "Virtual environment not activated"

```bash
source .venv/bin/activate           # Linux/Mac
.venv\Scripts\activate              # Windows
```

#### "Tests failing"

```bash
pytest tests/ -v --tb=short         # Run with detailed output
pytest tests/test_specific.py -v    # Run specific test file
```

#### "VS Code debugging not working"

1. Ensure Python extension is installed
2. Check that `.venv/bin/python` exists
3. Verify `launch.json` configurations are valid
4. Restart VS Code if needed

## 📈 Performance Tips

### For Large Datasets:

- Use `chunksize` parameter in pandas for memory efficiency
- Process data in batches for very large files
- Monitor memory usage during processing

### For Development:

- Use smaller sample sizes for testing: `--rows 100`
- Use `debug_example.py` with fewer rows for quick iteration
- Run specific tests instead of full suite during development

## Next Steps

### To Extend the Project:

1. Add new data cleaning algorithms in `utils.py`
2. Add new output formats in `cleaner.py`
3. Add new CLI commands in `main.py`
4. Add corresponding tests for all new functionality

### To Deploy:

1. Review and update `setup.py` with production metadata
2. Create proper package distribution: `python setup.py sdist bdist_wheel`
3. Add environment-specific configuration
4. Set up CI/CD pipeline using the existing test framework

---

**Pro Tip**: Keep this file open in a separate tab while working for quick reference!
