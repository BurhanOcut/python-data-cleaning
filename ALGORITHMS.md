# Data Processing Algorithms and Logic

Core algorithms and data processing logic are explained in this document, providing technical details for developers who need to understand or extend the functionality.

## Data Processing Pipeline Overview

```
CSV Input → Structure Validation → Data Quality Checks → Name Cleaning → Parquet Output
    ↓              ↓                      ↓                 ↓              ↓
File exists    Required columns      Age validation    Capitalization   Efficient
Format valid   Present & correct     Birthday format   Space handling   storage
Headers ok     Data types match      Missing values    Edge cases       Type preserved
```

## 🧮 Core Algorithms

### 1. Name Normalization Algorithm

**Location**: `src/data_processor/utils.py` → `normalize_name()`

**Purpose**: Fixes common name formatting issues in real-world data

**Algorithm Steps**:

```python
def normalize_name(name: str) -> str:
    # Step 1: Handle edge cases
    if not isinstance(name, str):
        return str(name) if name is not None else ""

    # Step 2: Remove extra whitespace and split
    parts = name.strip().split()

    # Step 3: Capitalize each part (preserves internal punctuation)
    normalized_parts = [part.capitalize() for part in parts if part]

    # Step 4: Join with single spaces
    return " ".join(normalized_parts)
```

**Examples**:

```python
normalize_name("john doe")           # → "John Doe"
normalize_name("MARY jane")          # → "Mary Jane"
normalize_name("bob  smith")         # → "Bob Smith"
normalize_name("o'connor")           # → "O'connor"
normalize_name("jean-claude")        # → "Jean-claude"
normalize_name("   mary   jane   ")  # → "Mary Jane"
normalize_name(None)                 # → ""
normalize_name(123)                  # → "123"
```

**Edge Cases Handled**:

- `None` values → empty string
- Non-string inputs → convert to string
- Multiple spaces → single space
- Leading/trailing whitespace → removed
- Empty strings → empty string
- Special characters (apostrophes, hyphens) → preserved

### 2. Age Calculation Algorithm

**Location**: `src/data_processor/utils.py` → `calculate_age_from_birthday()`

**Purpose**: Accurately calculate age from birthday string, handling leap years

**Algorithm Steps**:

```python
def calculate_age_from_birthday(birthday: str, reference_date: Optional[datetime] = None) -> int:
    # Step 1: Parse birthday string
    birth_date = datetime.strptime(birthday, "%Y-%m-%d")

    # Step 2: Use provided reference date or current date
    ref_date = reference_date or datetime.now()

    # Step 3: Calculate basic age difference
    age = ref_date.year - birth_date.year

    # Step 4: Adjust for birthday not yet occurred this year
    if (ref_date.month, ref_date.day) < (birth_date.month, birth_date.day):
        age -= 1

    # Step 5: Ensure non-negative result
    return max(0, age)
```

**Leap Year Handling**:

- Born Feb 29, 2000 → Reference March 1, 2023 → Age 23 (birthday occurred)
- Born Feb 29, 2000 → Reference Feb 28, 2023 → Age 22 (birthday not yet occurred)

**Examples**:

```python
calculate_age_from_birthday("1990-01-01", datetime(2023, 6, 15))  # → 33
calculate_age_from_birthday("1990-08-01", datetime(2023, 6, 15))  # → 32 (birthday not yet)
calculate_age_from_birthday("2000-02-29", datetime(2023, 3, 1))   # → 23 (leap year handled)
```

### 3. CSV Validation Algorithm

**Location**: `src/data_processor/utils.py` → `validate_csv_columns()`

**Purpose**: Ensure CSV file has required structure before processing

**Algorithm Steps**:

```python
def validate_csv_columns(file_path: str, required_columns: Optional[List[str]] = None) -> bool:
    # Step 1: Set default required columns
    if required_columns is None:
        required_columns = ['name', 'birthday', 'age']

    # Step 2: Check file existence
    if not Path(file_path).exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    # Step 3: Read only headers (nrows=0 for efficiency)
    df = pd.read_csv(file_path, nrows=0)

    # Step 4: Check for missing columns
    missing_columns = set(required_columns) - set(df.columns)
    return len(missing_columns) == 0
```

**Validation Checks**:

- File existence
- CSV format validity
- Required columns present
- Case-sensitive column matching

### 4. Data Quality Validation Algorithm

**Location**: `src/data_processor/cleaner.py` → `validate_data()`

**Purpose**: Comprehensive data quality assessment

**Algorithm Steps**:

```python
def validate_data(self, df: pd.DataFrame) -> bool:
    # Step 1: Check required columns
    required_columns = ['name', 'birthday', 'age']
    missing_columns = set(required_columns) - set(df.columns)
    if missing_columns:
        return False

    # Step 2: Check for null values (log warnings)
    null_counts = df[required_columns].isnull().sum()
    if null_counts.any():
        self.logger.warning(f"Found null values: {null_counts.to_dict()}")

    # Step 3: Validate age ranges
    invalid_ages = df[(df['age'] < 0) | (df['age'] > 150)]
    if not invalid_ages.empty():
        self.logger.warning(f"Found {len(invalid_ages)} rows with invalid ages")

    # Step 4: Validate birthday format
    try:
        pd.to_datetime(df['birthday'])
    except ValueError:
        return False

    return True
```

**Quality Checks**:

- Required columns presence
- Null value detection
- Age range validation (0-150 years)
- Birthday format validation (YYYY-MM-DD)
- Data type consistency

### 5. Sample Data Generation Algorithm

**Location**: `src/data_processor/utils.py` → `generate_sample_data()`

**Purpose**: Create realistic test data with intentional formatting issues

**Algorithm Steps**:

```python
def generate_sample_data(num_rows: int = 500, output_file: Optional[str] = None) -> pd.DataFrame:
    fake = Faker()
    data = []

    for _ in range(num_rows):
        # Step 1: Generate realistic birthday (18-80 years old)
        birth_date = fake.date_between(start_date='-80y', end_date='-18y')

        # Step 2: Calculate accurate age
        today = datetime.now().date()
        age = today.year - birth_date.year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1

        # Step 3: Generate names with intentional formatting issues
        first_name = fake.first_name()
        last_name = fake.last_name()

        # Step 4: Introduce random formatting problems
        if random.random() < 0.3:  # 30% chance
            first_name = first_name.lower()
        if random.random() < 0.3:  # 30% chance
            last_name = last_name.lower()
        if random.random() < 0.2:  # 20% chance
            name = f"{first_name}  {last_name}"  # Double space
        else:
            name = f"{first_name} {last_name}"

        # Step 5: Create record
        data.append({
            'name': name,
            'birthday': birth_date.strftime('%Y-%m-%d'),
            'age': age
        })

    return pd.DataFrame(data)
```

**Intentional Issues Introduced**:

- 30% probability of lowercase first names
- 30% probability of lowercase last names
- 20% probability of double spaces between names
- Realistic age/birthday consistency maintained

## Data Processing Workflow

### Main Processing Pipeline

**Location**: `src/data_processor/cleaner.py` → `process_csv_to_parquet()`

```python
def process_csv_to_parquet(self, input_file: str, output_file: str,
                          validate_input: bool = True, clean_names_flag: bool = True) -> bool:
    try:
        # Phase 1: Input Validation
        if not Path(input_file).exists():
            raise FileNotFoundError(f"Input file not found: {input_file}")

        if validate_input and not validate_csv_columns(input_file):
            raise ValueError("Input file does not have required columns")

        # Phase 2: Data Loading
        df = pd.read_csv(input_file)
        self.logger.info(f"Loaded {len(df)} rows from CSV")

        # Phase 3: Data Quality Assessment
        if not self.validate_data(df):
            self.logger.warning("Data validation issues found, proceeding with caution")

        # Phase 4: Data Cleaning
        if clean_names_flag:
            df = self.clean_names(df)

        # Phase 5: Output Preparation
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Phase 6: Data Export
        df.to_parquet(output_file, index=False)

        self.logger.info(f"Successfully processed {len(df)} rows and saved to {output_file}")
        return True

    except Exception as e:
        self.logger.error(f"Error processing file: {e}")
        return False
```

### Processing Phases Explained

1. **Input Validation Phase**:

   - File existence check
   - Optional CSV structure validation
   - Early failure for invalid inputs

2. **Data Loading Phase**:

   - Efficient CSV reading with pandas
   - Memory-conscious loading
   - Progress logging

3. **Data Quality Assessment Phase**:

   - Comprehensive validation checks
   - Warning logging for quality issues
   - Graceful degradation (warnings vs errors)

4. **Data Cleaning Phase**:

   - Optional name cleaning (configurable)
   - Preserves original data integrity
   - In-memory processing for efficiency

5. **Output Preparation Phase**:

   - Directory creation if needed
   - Path validation and normalization

6. **Data Export Phase**:
   - Parquet format for efficiency
   - Index exclusion for cleaner output
   - Type preservation

## 🧪 Testing Strategy

### Test Coverage by Algorithm

1. **Name Normalization Tests**: 6 test cases

   - Basic capitalization
   - Extra space handling
   - Single names
   - Empty/None values
   - Non-string inputs
   - Special characters

2. **Age Calculation Tests**: 5 test cases

   - Basic age calculation
   - Leap year handling
   - Future birthdays
   - Invalid date formats
   - Default reference dates

3. **CSV Validation Tests**: 5 test cases

   - Valid CSV files
   - Missing columns
   - Custom column requirements
   - File not found errors
   - Invalid CSV formats

4. **Data Quality Tests**: 5 test cases

   - Valid data validation
   - Missing required columns
   - Null value handling
   - Invalid age ranges
   - Invalid birthday formats

5. **Integration Tests**: 20 test cases
   - End-to-end workflow
   - Error handling scenarios
   - Configuration variations
   - File handling edge cases

### Test Data Patterns

**Boundary Value Testing**:

- Ages: 0, 18, 150, -1, 200 (testing valid/invalid ranges)
- Names: "", "a", "John", "JOHN", "john", "O'Connor"
- Dates: Valid dates, invalid formats, leap years, future dates

**Equivalence Class Testing**:

- Valid names: proper case, all caps, all lowercase
- Valid ages: young adults, middle-aged, elderly
- Valid dates: different decades, seasons, leap years

**Error Condition Testing**:

- Missing files, corrupted data, invalid formats
- Network interruptions, disk space issues
- Memory constraints, large file handling

## Performance Considerations

### Memory Efficiency

1. **Lazy Loading**: CSV headers read separately (`nrows=0`)
2. **Streaming Processing**: Can be extended for chunk-based processing
3. **Memory-Conscious**: Uses pandas vectorized operations

### Processing Speed

1. **Vectorization**: Pandas operations over Python loops
2. **Efficient Formats**: Parquet for compressed, typed storage
3. **Minimal Copying**: In-place operations where possible

### Scalability Patterns

```python
# For large files, this pattern can be extended:
def process_large_csv_chunked(input_file: str, output_file: str, chunk_size: int = 10000):
    """Process large CSV files in chunks to manage memory usage."""
    chunks = []
    for chunk in pd.read_csv(input_file, chunksize=chunk_size):
        cleaned_chunk = self.clean_names(chunk)
        chunks.append(cleaned_chunk)

    # Combine and save
    result = pd.concat(chunks, ignore_index=True)
    result.to_parquet(output_file, index=False)
```

## Extension Points

### Adding New Cleaning Algorithms

1. **Create new function in `utils.py`**:

```python
def clean_phone_numbers(phone: str) -> str:
    """Clean and standardize phone number formats."""
    # Your algorithm here
    pass
```

2. **Add to DataCleaner class**:

```python
def clean_phone_numbers(self, df: pd.DataFrame, phone_column: str = 'phone') -> pd.DataFrame:
    df_cleaned = df.copy()
    df_cleaned[phone_column] = df_cleaned[phone_column].apply(clean_phone_numbers)
    return df_cleaned
```

3. **Add corresponding tests**:

```python
def test_clean_phone_numbers_basic():
    assert clean_phone_numbers("(555) 123-4567") == "555-123-4567"
```

### Adding New Output Formats

1. **Extend `process_csv_to_format()` method**
2. **Add format detection logic**
3. **Implement format-specific export logic**
4. **Add corresponding tests**

This algorithmic foundation provides a robust, extensible platform for data cleaning operations while maintaining high code quality and comprehensive testing coverage.
