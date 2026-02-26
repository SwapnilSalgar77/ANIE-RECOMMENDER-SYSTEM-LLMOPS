#!/usr/bin/env python
"""
Runner script for data_loader.py
Usage: python run_data_loader.py
"""

import sys
import os

# Add project root to path so imports work
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.data_loader import AnimeDataLoader

if __name__ == "__main__":
    # Define paths
    original_csv = "DATA/anime_with_synopsis.csv"  # Use the CSV with synopsis column
    output_csv = "DATA/anime_processed.csv"
    
    print(f"Loading from: {original_csv}")
    print(f"Output to: {output_csv}")
    print("-" * 60)
    
    # Create loader and process
    loader = AnimeDataLoader(original_csv, output_csv)
    
    try:
        result_path = loader.load_and_process()
        print(f"✓ Successfully processed data!")
        print(f"✓ Output saved to: {result_path}")
        print("-" * 60)
        
        # Show a sample of the output
        import pandas as pd
        df_sample = pd.read_csv(result_path).head(2)
        print("Sample output:")
        print(df_sample.to_string())
        
    except Exception as e:
        print(f"✗ Error: {e}")
        sys.exit(1)
