"""Utility functions for data processing."""

import random
from datetime import datetime
from pathlib import Path
from typing import List, Optional, Tuple

import pandas as pd
from faker import Faker


def validate_csv_columns(
    file_path: str, required_columns: Optional[List[str]] = None
) -> bool:
    """
    Validate that a CSV file has the required columns.

    Args:
        file_path: Path to the CSV file
        required_columns: List of required column names. Defaults to
            ['name', 'birthday', 'age']

    Returns:
        True if all required columns are present, False otherwise

    Raises:
        FileNotFoundError: If the file doesn't exist
        ValueError: If the file is not a valid CSV
    """
    if required_columns is None:
        required_columns = ["name", "birthday", "age"]

    if not Path(file_path).exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    try:
        df = pd.read_csv(file_path, nrows=0)  # Read only headers
        missing_columns = set(required_columns) - set(df.columns)
        return len(missing_columns) == 0
    except Exception as e:
        raise ValueError(f"Invalid CSV file: {e}")


def normalize_name(name: str) -> str:
    """
    Normalize a name by capitalizing first letters and handling spaces.

    Args:
        name: The name to normalize

    Returns:
        Normalized name with proper capitalization

    Examples:
        >>> normalize_name("john doe")
        "John Doe"
        >>> normalize_name("MARY jane")
        "Mary Jane"
        >>> normalize_name("bob  smith")
        "Bob Smith"
    """
    if not isinstance(name, str):
        return str(name) if name is not None else ""

    # Remove extra spaces and split into parts
    parts = name.strip().split()

    # Capitalize each part
    normalized_parts = [part.capitalize() for part in parts if part]

    return " ".join(normalized_parts)


def calculate_age_from_birthday(
    birthday: str, reference_date: Optional[datetime] = None
) -> int:
    """
    Calculate age from birthday string.

    Args:
        birthday: Birthday in YYYY-MM-DD format
        reference_date: Reference date for age calculation. Defaults to today.

    Returns:
        Age in years

    Raises:
        ValueError: If birthday format is invalid
    """
    if reference_date is None:
        reference_date = datetime.now()

    try:
        birth_date = datetime.strptime(birthday, "%Y-%m-%d")
        age = reference_date.year - birth_date.year

        # Adjust if birthday hasn't occurred this year
        if (reference_date.month, reference_date.day) < (
            birth_date.month,
            birth_date.day,
        ):
            age -= 1

        return max(0, age)  # Ensure non-negative age
    except ValueError as e:
        raise ValueError(
            f"Invalid birthday format: {birthday}. Expected YYYY-MM-DD. Error: {e}"
        )


def generate_sample_data(
    num_rows: int = 500, output_file: Optional[str] = None
) -> pd.DataFrame:
    """
    Generate sample CSV data with names, birthdays, and ages.

    Args:
        num_rows: Number of rows to generate
        output_file: Optional output file path

    Returns:
        DataFrame with sample data
    """
    fake = Faker()
    data = []

    for _ in range(num_rows):
        # Generate a birthday between 18 and 80 years ago
        birth_date = fake.date_between(start_date="-80y", end_date="-18y")

        # Calculate age
        today = datetime.now().date()
        age = today.year - birth_date.year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1

        # Generate name with potential issues (some lowercase, extra spaces)
        first_name = fake.first_name()
        last_name = fake.last_name()

        # Randomly introduce formatting issues
        if random.random() < 0.3:  # 30% chance of lowercase first name
            first_name = first_name.lower()
        if random.random() < 0.3:  # 30% chance of lowercase last name
            last_name = last_name.lower()
        if random.random() < 0.2:  # 20% chance of extra spaces
            name = f"{first_name}  {last_name}"  # Double space
        else:
            name = f"{first_name} {last_name}"

        data.append(
            {"name": name, "birthday": birth_date.strftime("%Y-%m-%d"), "age": age}
        )

    df = pd.DataFrame(data)

    if output_file:
        df.to_csv(output_file, index=False)

    return df


def get_file_info(file_path: str) -> Tuple[int, List[str]]:
    """
    Get basic information about a CSV file.

    Args:
        file_path: Path to the CSV file

    Returns:
        Tuple of (row_count, column_names)
    """
    df = pd.read_csv(file_path)
    return len(df), list(df.columns)
