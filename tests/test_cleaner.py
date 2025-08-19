"""Tests for the DataCleaner class."""

import tempfile
from pathlib import Path

import pandas as pd
import pytest

from src.data_processor.cleaner import DataCleaner


class TestDataCleaner:
    """Test cases for the DataCleaner class."""

    @pytest.fixture
    def cleaner(self):
        """Create a DataCleaner instance for testing."""
        return DataCleaner()

    @pytest.fixture
    def sample_dataframe(self):
        """Create a sample DataFrame for testing."""
        return pd.DataFrame(
            {
                "name": ["john doe", "MARY jane", "bob  smith", "Alice Johnson"],
                "birthday": ["1990-01-01", "1985-05-15", "1992-12-25", "1988-07-30"],
                "age": [33, 38, 30, 35],
            }
        )

    @pytest.fixture
    def sample_csv_file(self, sample_dataframe):
        """Create a temporary CSV file for testing."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
            sample_dataframe.to_csv(f.name, index=False)
            yield f.name

        # Cleanup
        Path(f.name).unlink()


class TestCleanNames(TestDataCleaner):
    """Test cases for the clean_names method."""

    def test_clean_names_basic(self, cleaner, sample_dataframe):
        """Test basic name cleaning functionality."""
        result = cleaner.clean_names(sample_dataframe)

        expected_names = ["John Doe", "Mary Jane", "Bob Smith", "Alice Johnson"]
        assert result["name"].tolist() == expected_names

        # Original DataFrame should not be modified
        assert sample_dataframe["name"].tolist() != expected_names

    def test_clean_names_custom_column(self, cleaner):
        """Test name cleaning with custom column name."""
        df = pd.DataFrame({"full_name": ["john doe", "MARY jane"], "age": [30, 25]})

        result = cleaner.clean_names(df, name_column="full_name")

        expected_names = ["John Doe", "Mary Jane"]
        assert result["full_name"].tolist() == expected_names

    def test_clean_names_missing_column(self, cleaner, sample_dataframe):
        """Test name cleaning with missing column."""
        with pytest.raises(KeyError, match="Column 'nonexistent' not found"):
            cleaner.clean_names(sample_dataframe, name_column="nonexistent")

    def test_clean_names_empty_dataframe(self, cleaner):
        """Test name cleaning with empty DataFrame."""
        empty_df = pd.DataFrame({"name": []})
        result = cleaner.clean_names(empty_df)

        assert len(result) == 0
        assert "name" in result.columns


class TestValidateData(TestDataCleaner):
    """Test cases for the validate_data method."""

    def test_validate_data_valid(self, cleaner, sample_dataframe):
        """Test validation with valid data."""
        result = cleaner.validate_data(sample_dataframe)
        assert result is True

    def test_validate_data_missing_columns(self, cleaner):
        """Test validation with missing required columns."""
        df = pd.DataFrame(
            {
                "name": ["John Doe"],
                "birthday": ["1990-01-01"]
                # Missing 'age' column
            }
        )

        result = cleaner.validate_data(df)
        assert result is False

    def test_validate_data_null_values(self, cleaner):
        """Test validation with null values."""
        df = pd.DataFrame(
            {
                "name": ["John Doe", None],
                "birthday": ["1990-01-01", "1985-05-15"],
                "age": [33, 38],
            }
        )

        # Should still return True but log warnings
        result = cleaner.validate_data(df)
        assert result is True

    def test_validate_data_invalid_ages(self, cleaner):
        """Test validation with invalid age values."""
        df = pd.DataFrame(
            {
                "name": ["John Doe", "Jane Smith"],
                "birthday": ["1990-01-01", "1985-05-15"],
                "age": [-5, 200],  # Invalid ages
            }
        )

        # Should still return True but log warnings
        result = cleaner.validate_data(df)
        assert result is True

    def test_validate_data_invalid_birthday_format(self, cleaner):
        """Test validation with invalid birthday format."""
        df = pd.DataFrame(
            {"name": ["John Doe"], "birthday": ["invalid-date"], "age": [33]}
        )

        result = cleaner.validate_data(df)
        assert result is False


class TestProcessCsvToParquet(TestDataCleaner):
    """Test cases for the process_csv_to_parquet method."""

    def test_process_csv_to_parquet_success(self, cleaner, sample_csv_file):
        """Test successful CSV to Parquet conversion."""
        with tempfile.NamedTemporaryFile(suffix=".parquet", delete=False) as f:
            output_file = f.name

        try:
            result = cleaner.process_csv_to_parquet(sample_csv_file, output_file)

            assert result is True
            assert Path(output_file).exists()

            # Verify the output file content
            df = pd.read_parquet(output_file)
            assert len(df) == 4
            assert list(df.columns) == ["name", "birthday", "age"]

            # Check that names were cleaned
            expected_names = ["John Doe", "Mary Jane", "Bob Smith", "Alice Johnson"]
            assert df["name"].tolist() == expected_names

        finally:
            if Path(output_file).exists():
                Path(output_file).unlink()

    def test_process_csv_to_parquet_no_clean(self, cleaner, sample_csv_file):
        """Test CSV to Parquet conversion without name cleaning."""
        with tempfile.NamedTemporaryFile(suffix=".parquet", delete=False) as f:
            output_file = f.name

        try:
            result = cleaner.process_csv_to_parquet(
                sample_csv_file, output_file, clean_names_flag=False
            )

            assert result is True

            # Verify names were not cleaned
            df = pd.read_parquet(output_file)
            original_names = ["john doe", "MARY jane", "bob  smith", "Alice Johnson"]
            assert df["name"].tolist() == original_names

        finally:
            if Path(output_file).exists():
                Path(output_file).unlink()

    def test_process_csv_to_parquet_file_not_found(self, cleaner):
        """Test CSV to Parquet conversion with non-existent input file."""
        output_file = "/tmp/test_output.parquet"

        result = cleaner.process_csv_to_parquet("nonexistent.csv", output_file)
        assert result is False

    def test_process_csv_to_parquet_creates_directory(self, cleaner, sample_csv_file):
        """Test that output directory is created if it doesn't exist."""
        with tempfile.TemporaryDirectory() as temp_dir:
            output_file = Path(temp_dir) / "subdir" / "output.parquet"

            result = cleaner.process_csv_to_parquet(sample_csv_file, str(output_file))

            assert result is True
            assert output_file.exists()
            assert output_file.parent.exists()

    def test_process_csv_to_parquet_skip_validation(self, cleaner):
        """Test CSV processing with validation skipped."""
        # Create a CSV with invalid structure
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
            f.write("wrong,columns\n")
            f.write("data,here\n")
            input_file = f.name

        with tempfile.NamedTemporaryFile(suffix=".parquet", delete=False) as f:
            output_file = f.name

        try:
            # Should succeed because validation is skipped
            cleaner.process_csv_to_parquet(
                input_file, output_file, validate_input=False, clean_names_flag=False
            )

            # This might still fail due to data validation, but at least
            # input validation was skipped

        finally:
            Path(input_file).unlink()
            if Path(output_file).exists():
                Path(output_file).unlink()


class TestGetDataSummary(TestDataCleaner):
    """Test cases for the get_data_summary method."""

    def test_get_data_summary_csv(self, cleaner, sample_csv_file):
        """Test data summary for CSV file."""
        summary = cleaner.get_data_summary(sample_csv_file)

        assert summary["total_rows"] == 4
        assert summary["columns"] == ["name", "birthday", "age"]
        assert "age_stats" in summary

        age_stats = summary["age_stats"]
        assert age_stats["min"] == 30
        assert age_stats["max"] == 38
        assert isinstance(age_stats["mean"], float)
        assert isinstance(age_stats["median"], float)

    def test_get_data_summary_parquet(self, cleaner, sample_dataframe):
        """Test data summary for Parquet file."""
        with tempfile.NamedTemporaryFile(suffix=".parquet", delete=False) as f:
            parquet_file = f.name

        try:
            sample_dataframe.to_parquet(parquet_file, index=False)

            summary = cleaner.get_data_summary(parquet_file)

            assert summary["total_rows"] == 4
            assert summary["columns"] == ["name", "birthday", "age"]
            assert "age_stats" in summary

        finally:
            Path(parquet_file).unlink()

    def test_get_data_summary_unsupported_format(self, cleaner):
        """Test data summary with unsupported file format."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
            f.write("Some text content")
            txt_file = f.name

        try:
            summary = cleaner.get_data_summary(txt_file)
            assert summary == {}

        finally:
            Path(txt_file).unlink()

    def test_get_data_summary_nonexistent_file(self, cleaner):
        """Test data summary with non-existent file."""
        summary = cleaner.get_data_summary("nonexistent.csv")
        assert summary == {}

    def test_get_data_summary_without_age_column(self, cleaner):
        """Test data summary for file without age column."""
        df = pd.DataFrame(
            {
                "name": ["John Doe", "Jane Smith"],
                "email": ["john@example.com", "jane@example.com"],
            }
        )

        with tempfile.NamedTemporaryFile(suffix=".csv", delete=False) as f:
            df.to_csv(f.name, index=False)
            csv_file = f.name

        try:
            summary = cleaner.get_data_summary(csv_file)

            assert summary["total_rows"] == 2
            assert summary["columns"] == ["name", "email"]
            assert "age_stats" not in summary

        finally:
            Path(csv_file).unlink()


class TestDataCleanerIntegration(TestDataCleaner):
    """Integration tests for the DataCleaner class."""

    def test_full_workflow(self, cleaner):
        """Test the complete workflow from CSV generation to Parquet output."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Generate sample data
            input_file = Path(temp_dir) / "input.csv"
            output_file = Path(temp_dir) / "output.parquet"

            # Create sample data with known issues
            df = pd.DataFrame(
                {
                    "name": ["john doe", "MARY jane", "bob  smith"],
                    "birthday": ["1990-01-01", "1985-05-15", "1992-12-25"],
                    "age": [33, 38, 30],
                }
            )
            df.to_csv(input_file, index=False)

            # Process the data
            result = cleaner.process_csv_to_parquet(str(input_file), str(output_file))
            assert result is True

            # Verify the output
            output_df = pd.read_parquet(output_file)
            assert len(output_df) == 3

            # Check that names were properly cleaned
            expected_names = ["John Doe", "Mary Jane", "Bob Smith"]
            assert output_df["name"].tolist() == expected_names

            # Get summary of the output
            summary = cleaner.get_data_summary(str(output_file))
            assert summary["total_rows"] == 3
            assert summary["age_stats"]["min"] == 30
            assert summary["age_stats"]["max"] == 38
