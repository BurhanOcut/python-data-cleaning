"""Tests for the utility functions."""

import tempfile
from datetime import datetime
from pathlib import Path

import pandas as pd
import pytest

from src.data_processor.utils import (
    calculate_age_from_birthday,
    generate_sample_data,
    get_file_info,
    normalize_name,
    validate_csv_columns,
)


class TestNormalizeName:
    """Test cases for the normalize_name function."""

    def test_normalize_name_basic(self):
        """Test basic name normalization."""
        assert normalize_name("john doe") == "John Doe"
        assert normalize_name("MARY JANE") == "Mary Jane"
        assert normalize_name("bob smith") == "Bob Smith"

    def test_normalize_name_extra_spaces(self):
        """Test normalization with extra spaces."""
        assert normalize_name("john  doe") == "John Doe"
        assert normalize_name("  mary   jane  ") == "Mary Jane"
        assert normalize_name("bob    smith") == "Bob Smith"

    def test_normalize_name_single_name(self):
        """Test normalization with single name."""
        assert normalize_name("john") == "John"
        assert normalize_name("MARY") == "Mary"
        assert normalize_name("  bob  ") == "Bob"

    def test_normalize_name_empty_or_none(self):
        """Test normalization with empty or None values."""
        assert normalize_name("") == ""
        assert normalize_name("   ") == ""
        assert normalize_name(None) == ""

    def test_normalize_name_non_string(self):
        """Test normalization with non-string values."""
        assert normalize_name(123) == "123"
        assert normalize_name(12.34) == "12.34"

    def test_normalize_name_special_characters(self):
        """Test normalization with special characters."""
        assert normalize_name("o'connor") == "O'connor"
        assert normalize_name("jean-claude") == "Jean-claude"


class TestCalculateAgeFromBirthday:
    """Test cases for the calculate_age_from_birthday function."""

    def test_calculate_age_basic(self):
        """Test basic age calculation."""
        reference_date = datetime(2023, 8, 15)

        # Born 25 years ago
        age = calculate_age_from_birthday("1998-08-15", reference_date)
        assert age == 25

        # Born 25 years ago but birthday not yet occurred
        age = calculate_age_from_birthday("1998-08-16", reference_date)
        assert age == 24

        # Born 25 years ago but birthday already occurred
        age = calculate_age_from_birthday("1998-08-14", reference_date)
        assert age == 25

    def test_calculate_age_leap_year(self):
        """Test age calculation with leap year birthdays."""
        reference_date = datetime(2023, 3, 1)
        age = calculate_age_from_birthday("2000-02-29", reference_date)
        assert age == 23

    def test_calculate_age_future_birthday(self):
        """Test age calculation with future birthday."""
        reference_date = datetime(2023, 8, 15)
        age = calculate_age_from_birthday("2024-01-01", reference_date)
        assert age == 0  # Should return 0 for future dates

    def test_calculate_age_invalid_format(self):
        """Test age calculation with invalid date format."""
        reference_date = datetime(2023, 8, 15)

        with pytest.raises(ValueError, match="Invalid birthday format"):
            calculate_age_from_birthday("15-08-1998", reference_date)

        with pytest.raises(ValueError, match="Invalid birthday format"):
            calculate_age_from_birthday("invalid-date", reference_date)

    def test_calculate_age_default_reference_date(self):
        """Test age calculation with default reference date."""
        # This test assumes the current date when running
        age = calculate_age_from_birthday("1990-01-01")
        assert isinstance(age, int)
        assert age >= 0


class TestValidateCsvColumns:
    """Test cases for the validate_csv_columns function."""

    def test_validate_csv_columns_valid(self):
        """Test validation with valid CSV file."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
            f.write("name,birthday,age\n")
            f.write("John Doe,1990-01-01,33\n")
            temp_file = f.name

        try:
            result = validate_csv_columns(temp_file)
            assert result is True
        finally:
            Path(temp_file).unlink()

    def test_validate_csv_columns_missing_columns(self):
        """Test validation with missing columns."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
            f.write("name,birthday\n")
            f.write("John Doe,1990-01-01\n")
            temp_file = f.name

        try:
            result = validate_csv_columns(temp_file)
            assert result is False
        finally:
            Path(temp_file).unlink()

    def test_validate_csv_columns_custom_columns(self):
        """Test validation with custom required columns."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
            f.write("first_name,last_name\n")
            f.write("John,Doe\n")
            temp_file = f.name

        try:
            result = validate_csv_columns(temp_file, ["first_name", "last_name"])
            assert result is True

            result = validate_csv_columns(temp_file, ["first_name", "email"])
            assert result is False
        finally:
            Path(temp_file).unlink()

    def test_validate_csv_columns_file_not_found(self):
        """Test validation with non-existent file."""
        with pytest.raises(FileNotFoundError):
            validate_csv_columns("non_existent_file.csv")

    def test_validate_csv_columns_invalid_csv(self):
        """Test validation with invalid CSV file."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
            f.write("This is not a valid CSV file\nwith invalid content")
            temp_file = f.name

        try:
            # This should succeed since pandas can read almost anything as CSV
            # but the columns won't match, so it returns False
            result = validate_csv_columns(temp_file)
            assert (
                result is False
            )  # Should return False due to missing required columns
        finally:
            Path(temp_file).unlink()


class TestGenerateSampleData:
    """Test cases for the generate_sample_data function."""

    def test_generate_sample_data_basic(self):
        """Test basic sample data generation."""
        df = generate_sample_data(10)

        assert len(df) == 10
        assert list(df.columns) == ["name", "birthday", "age"]

        # Check data types
        assert df["name"].dtype == object
        assert df["birthday"].dtype == object
        assert df["age"].dtype in ["int64", "int32"]

        # Check for no null values
        assert not df.isnull().any().any()

    def test_generate_sample_data_with_file(self):
        """Test sample data generation with file output."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
            temp_file = f.name

        try:
            df = generate_sample_data(5, temp_file)

            # Check generated DataFrame
            assert len(df) == 5

            # Check file was created
            assert Path(temp_file).exists()

            # Check file contents
            df_from_file = pd.read_csv(temp_file)
            pd.testing.assert_frame_equal(df, df_from_file)

        finally:
            if Path(temp_file).exists():
                Path(temp_file).unlink()

    def test_generate_sample_data_age_consistency(self):
        """Test that generated ages are consistent with birthdays."""
        df = generate_sample_data(50)

        current_year = datetime.now().year

        for _, row in df.iterrows():
            birthday_year = int(row["birthday"][:4])
            calculated_age = current_year - birthday_year

            # Age should be within 1 year of calculated age (due to month/day differences)
            assert abs(row["age"] - calculated_age) <= 1


class TestGetFileInfo:
    """Test cases for the get_file_info function."""

    def test_get_file_info_basic(self):
        """Test basic file info retrieval."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
            f.write("name,birthday,age\n")
            f.write("John Doe,1990-01-01,33\n")
            f.write("Jane Smith,1985-05-15,38\n")
            temp_file = f.name

        try:
            row_count, columns = get_file_info(temp_file)

            assert row_count == 2
            assert columns == ["name", "birthday", "age"]

        finally:
            Path(temp_file).unlink()

    def test_get_file_info_empty_file(self):
        """Test file info with empty CSV (headers only)."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
            f.write("name,birthday,age\n")
            temp_file = f.name

        try:
            row_count, columns = get_file_info(temp_file)

            assert row_count == 0
            assert columns == ["name", "birthday", "age"]

        finally:
            Path(temp_file).unlink()
