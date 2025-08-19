"""Main entry point for the data processing application."""

import argparse
import logging
import sys
from pathlib import Path

from data_processor import DataCleaner, generate_sample_data


def setup_logging(verbose: bool = False) -> None:
    """Setup logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )


def main() -> int:
    """Main function to run the data processing application."""
    parser = argparse.ArgumentParser(
        description="Clean and manipulate CSV data with names, birthdays, and ages"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Generate sample data command
    generate_parser = subparsers.add_parser("generate", help="Generate sample CSV data")
    generate_parser.add_argument(
        "--rows",
        type=int,
        default=500,
        help="Number of rows to generate (default: 500)",
    )
    generate_parser.add_argument(
        "--output",
        type=str,
        default="data/input/sample.csv",
        help="Output CSV file path (default: data/input/sample.csv)",
    )

    # Process data command
    process_parser = subparsers.add_parser("process", help="Process CSV to Parquet")
    process_parser.add_argument("input_file", help="Input CSV file path")
    process_parser.add_argument("output_file", help="Output Parquet file path")
    process_parser.add_argument(
        "--no-validate", action="store_true", help="Skip input validation"
    )
    process_parser.add_argument(
        "--no-clean", action="store_true", help="Skip name cleaning"
    )

    # Summary command
    summary_parser = subparsers.add_parser("summary", help="Get data summary")
    summary_parser.add_argument("file_path", help="File path (CSV or Parquet)")

    # Global arguments
    parser.add_argument(
        "--verbose", "-v", action="store_true", help="Enable verbose logging"
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    setup_logging(args.verbose)

    try:
        if args.command == "generate":
            # Create output directory
            output_path = Path(args.output)
            output_path.parent.mkdir(parents=True, exist_ok=True)

            print(f"Generating {args.rows} rows of sample data...")
            df = generate_sample_data(args.rows, args.output)
            print(f"Sample data saved to: {args.output}")
            print(f"Generated {len(df)} rows with columns: {list(df.columns)}")

        elif args.command == "process":
            cleaner = DataCleaner()

            print(f"Processing {args.input_file} -> {args.output_file}")
            success = cleaner.process_csv_to_parquet(
                args.input_file,
                args.output_file,
                validate_input=not args.no_validate,
                clean_names_flag=not args.no_clean,
            )

            if success:
                print("Processing completed successfully!")
            else:
                print("Processing failed. Check logs for details.")
                return 1

        elif args.command == "summary":
            cleaner = DataCleaner()

            print(f"Getting summary for: {args.file_path}")
            summary = cleaner.get_data_summary(args.file_path)

            if summary:
                print("\nData Summary:")
                print(f"Total rows: {summary.get('total_rows', 'N/A')}")
                print(f"Columns: {summary.get('columns', [])}")

                if "age_stats" in summary:
                    age_stats = summary["age_stats"]
                    print("Age statistics:")
                    print(f"  Min: {age_stats.get('min', 'N/A')}")
                    print(f"  Max: {age_stats.get('max', 'N/A')}")
                    print(f"  Mean: {age_stats.get('mean', 'N/A'):.2f}")
                    print(f"  Median: {age_stats.get('median', 'N/A')}")

                null_values = summary.get("null_values", {})
                if any(null_values.values()):
                    print(f"Null values: {null_values}")
            else:
                print("Failed to get summary. Check logs for details.")
                return 1

        return 0

    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        return 1
    except Exception as e:
        print(f"Error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
