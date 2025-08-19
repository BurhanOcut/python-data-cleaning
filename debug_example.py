"""Debug example script for testing the data processing functionality."""

import logging
from pathlib import Path

from src.data_processor import DataCleaner, generate_sample_data


def main():
    """Main function for debugging the data processing workflow."""
    # Set up logging for debugging
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    logger = logging.getLogger(__name__)
    logger.info("Starting debug session")
    
    # Create directories if they don't exist
    Path("data/input").mkdir(parents=True, exist_ok=True)
    Path("data/output").mkdir(parents=True, exist_ok=True)
    
    # Step 1: Generate sample data
    logger.info("Step 1: Generating sample data")
    sample_file = "data/input/debug_sample.csv"
    df = generate_sample_data(50, sample_file)
    logger.info(f"Generated {len(df)} rows of sample data")
    
    # Add a breakpoint here to inspect the generated data
    print("Sample data preview:")
    print(df.head())
    
    # Step 2: Create cleaner instance
    logger.info("Step 2: Creating DataCleaner instance")
    cleaner = DataCleaner(log_level=logging.DEBUG)
    
    # Step 3: Process the data
    logger.info("Step 3: Processing CSV to Parquet")
    output_file = "data/output/debug_cleaned.parquet"
    
    # Add a breakpoint here to step into the processing
    success = cleaner.process_csv_to_parquet(sample_file, output_file)
    
    if success:
        logger.info("Processing completed successfully")
        
        # Step 4: Get summary
        logger.info("Step 4: Getting data summary")
        summary = cleaner.get_data_summary(output_file)
        
        # Add a breakpoint here to inspect the summary
        print("\nData Summary:")
        for key, value in summary.items():
            print(f"{key}: {value}")
    else:
        logger.error("Processing failed")
    
    logger.info("Debug session completed")


if __name__ == "__main__":
    main()
