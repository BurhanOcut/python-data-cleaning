"""Data cleaning and manipulation module."""

import logging
from pathlib import Path

import pandas as pd

from .utils import normalize_name, validate_csv_columns


class DataCleaner:
    """
    A class for cleaning and manipulating CSV data containing names, birthdays,
    and ages.

    This class provides methods to:
    - Clean name formatting (capitalize first letters, remove extra spaces)
    - Validate data integrity
    - Convert CSV to Parquet format
    """

    def __init__(self, log_level: int = logging.INFO):
        """
        Initialize the DataCleaner.

        Args:
            log_level: Logging level (default: INFO)
        """
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(log_level)

        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

    def clean_names(self, df: pd.DataFrame, name_column: str = "name") -> pd.DataFrame:
        """
        Clean names in the DataFrame by fixing capitalization and spaces.

        Args:
            df: Input DataFrame
            name_column: Name of the column containing names

        Returns:
            DataFrame with cleaned names

        Raises:
            KeyError: If the name column doesn't exist
        """
        if name_column not in df.columns:
            raise KeyError(f"Column '{name_column}' not found in DataFrame")

        df_cleaned = df.copy()

        # Apply name normalization
        df_cleaned[name_column] = df_cleaned[name_column].apply(normalize_name)

        self.logger.info(f"Cleaned {len(df_cleaned)} names in column '{name_column}'")

        return df_cleaned

    def validate_data(self, df: pd.DataFrame) -> bool:
        """
        Validate the DataFrame structure and data quality.

        Args:
            df: DataFrame to validate

        Returns:
            True if data is valid, False otherwise
        """
        required_columns = ["name", "birthday", "age"]

        # Check required columns
        missing_columns = set(required_columns) - set(df.columns)
        if missing_columns:
            self.logger.error(f"Missing required columns: {missing_columns}")
            return False

        # Check for null values
        null_counts = df[required_columns].isnull().sum()
        if null_counts.any():
            self.logger.warning(f"Found null values: {null_counts.to_dict()}")

        # Check age values
        invalid_ages = df[(df["age"] < 0) | (df["age"] > 150)]
        if not invalid_ages.empty:
            self.logger.warning(f"Found {len(invalid_ages)} rows with invalid ages")

        # Check birthday format
        try:
            pd.to_datetime(df["birthday"])
        except ValueError as e:
            self.logger.error(f"Invalid birthday format: {e}")
            return False

        self.logger.info("Data validation completed successfully")
        return True

    def process_csv_to_parquet(
        self,
        input_file: str,
        output_file: str,
        validate_input: bool = True,
        clean_names_flag: bool = True,
    ) -> bool:
        """
        Process a CSV file by cleaning data and converting to Parquet format.

        Args:
            input_file: Path to input CSV file
            output_file: Path to output Parquet file
            validate_input: Whether to validate input file structure
            clean_names_flag: Whether to clean name formatting

        Returns:
            True if processing successful, False otherwise

        Raises:
            FileNotFoundError: If input file doesn't exist
            ValueError: If input file is invalid
        """
        try:
            # Validate input file exists
            if not Path(input_file).exists():
                raise FileNotFoundError(f"Input file not found: {input_file}")

            # Validate CSV structure if requested
            if validate_input:
                if not validate_csv_columns(input_file):
                    raise ValueError("Input file does not have required columns")

            # Read CSV data
            self.logger.info(f"Reading CSV file: {input_file}")
            df = pd.read_csv(input_file)
            self.logger.info(f"Loaded {len(df)} rows from CSV")

            # Validate data quality
            if not self.validate_data(df):
                self.logger.warning(
                    "Data validation issues found, proceeding with caution"
                )

            # Clean names if requested
            if clean_names_flag:
                df = self.clean_names(df)

            # Create output directory if it doesn't exist
            output_path = Path(output_file)
            output_path.parent.mkdir(parents=True, exist_ok=True)

            # Save to Parquet
            self.logger.info(f"Saving to Parquet file: {output_file}")
            df.to_parquet(output_file, index=False)

            self.logger.info(
                f"Successfully processed {len(df)} rows and saved to {output_file}"
            )
            return True

        except Exception as e:
            self.logger.error(f"Error processing file: {e}")
            return False

    def get_data_summary(self, file_path: str) -> dict:
        """
        Get a summary of the data in a file.

        Args:
            file_path: Path to the file (CSV or Parquet)

        Returns:
            Dictionary with data summary
        """
        try:
            # Determine file type and read accordingly
            if file_path.endswith(".csv"):
                df = pd.read_csv(file_path)
            elif file_path.endswith(".parquet"):
                df = pd.read_parquet(file_path)
            else:
                raise ValueError("Unsupported file format. Use CSV or Parquet.")

            summary = {
                "total_rows": len(df),
                "columns": list(df.columns),
                "null_values": df.isnull().sum().to_dict(),
                "data_types": df.dtypes.to_dict(),
            }

            if "age" in df.columns:
                summary["age_stats"] = {
                    "min": df["age"].min(),
                    "max": df["age"].max(),
                    "mean": df["age"].mean(),
                    "median": df["age"].median(),
                }

            return summary

        except Exception as e:
            self.logger.error(f"Error getting data summary: {e}")
            return {}
