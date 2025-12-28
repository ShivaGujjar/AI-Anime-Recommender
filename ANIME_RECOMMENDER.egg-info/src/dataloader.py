"""
Data loader module for anime recommendation system.
This module handles loading and processing anime data from CSV files.
"""

# Import pandas library for data manipulation and CSV operations
import pandas as pd

# Define the anime_data_loader class to handle data loading and processing
class anime_data_loader:
    # Constructor method to initialize the data loader with file paths
    def __init__(self,original_csv:str,processed_csv:str):
        # Store the path to the original CSV file containing raw anime data
        self.original_csv = original_csv
        # Store the path where the processed CSV file will be saved
        self.processed_csv = processed_csv

    # Method to load data from CSV, process it, and save the processed version
    def load_and_process_data(self):
        # Read the CSV file with UTF-8 encoding, skip bad lines, and remove rows with missing values
        df = pd.read_csv(self.original_csv,encoding="utf-8",on_bad_lines='skip').dropna()
        # Define the set of column names that are required for processing
        required_columns = {'Name','Genres','sypnopsis'}
        # Find which required columns are missing from the dataframe
        missing=required_columns - set(df.columns)
        # Check if any required columns are missing
        if missing:
            # Raise an error with details about which columns are missing
            raise ValueError(f"Missing required columns: {missing}")
        # Create a new column 'combined_info' by concatenating title, synopsis, and genres
        df['combined_info'] =(
            # Combine title, synopsis, and genres into a single string with labels
            "Title:" + df["Name"] + "..Overview:" + df["sypnopsis"] + "Genres:"+ df["Genres"])
        
        # Save only the 'combined_info' column to a new CSV file without row indices
        df[['combined_info']].to_csv(self.processed_csv, index=False, encoding="utf-8")
        # Return the path to the processed CSV file for further use
        return self.processed_csv


        