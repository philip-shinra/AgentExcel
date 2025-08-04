import pandas as pd
import logging
from dataclasses import dataclass
from typing import Dict
from pydantic import BaseModel, Field
from src.agent.logger_config import get_logger
from io import BytesIO

# Get logger for this module
logger = get_logger(__name__)

@dataclass
class DataFrameModel:
    df:pd.DataFrame


class FinalResponse(BaseModel):
    final_result: str = Field(
        ...,
        description="The final result of the agent's response, which is a string representation of the DataFrame or any other final output."
    )
    reasoning: str = Field(
        ...,
        description="The reasoning behind the final result, explaining how the result was derived from the DataFrame or user query."
    )

    code:str = Field(
        ...,
        description="The code used to get the answer"
    )


def load_excel(file_path: str):
    """
    To load an excel file and return the ExcelFile object
    """
    excel_file = pd.ExcelFile(file_path)
    logger.info(f"Sheet names: {excel_file.sheet_names}")
    return excel_file

def get_sheet_names(excel_file: pd.ExcelFile) -> list:
    """
    To get the names of the sheets in an excel file
    """
    return excel_file.sheet_names

def load_sheet_as_dataframe(excel_file: pd.ExcelFile, sheet_name: str = None) -> pd.DataFrame:
    """
    Load a specific sheet as a DataFrame
    If sheet_name is None, loads the first sheet
    """
    if sheet_name is None:
        sheet_name = excel_file.sheet_names[0]
    
    return pd.read_excel(excel_file, sheet_name=sheet_name)

def load_all_sheets_as_dataframes(file_path: str) -> list[pd.DataFrame]:
    """
    Load all sheets from an Excel file and return as a list of DataFrames
    
    Args:
        file_path: Path to the Excel file
        
    Returns:
        List of DataFrames, one for each sheet
    """
    excel_file = pd.ExcelFile(file_path)
    dataframes = []
    
    logger.info(f"Found {len(excel_file.sheet_names)} sheets: {excel_file.sheet_names}")
    
    for sheet_name in excel_file.sheet_names:
        try:
            df = pd.read_excel(excel_file, sheet_name=sheet_name)
            dataframes.append(df)
            logger.info(f"Loaded sheet '{sheet_name}' with shape {df.shape}")
        except Exception as e:
            logger.error(f"Error loading sheet '{sheet_name}': {e}")
            continue
    
    return dataframes

def load_all_sheets_as_dataframes_from_bytes(file_bytes: bytes) -> list[pd.DataFrame]:
    """
    Load all sheets from an Excel file in memory (as bytes) and return them as DataFrames.
    
    Args:
        file_bytes: The raw content of the Excel file in bytes.
        
    Returns:
        List of DataFrames, one for each sheet.
    """
    excel_file = pd.ExcelFile(BytesIO(file_bytes))
    dataframes = []

    logger.info(f"Found {len(excel_file.sheet_names)} sheets: {excel_file.sheet_names}")

    for sheet_name in excel_file.sheet_names:
        try:
            df = pd.read_excel(excel_file, sheet_name=sheet_name)
            dataframes.append(df)
            logger.info(f"Loaded sheet '{sheet_name}' with shape {df.shape}")
        except Exception as e:
            logger.error(f"Error loading sheet '{sheet_name}': {e}")
            continue

    return dataframes

# Example usage functions
def example_usage():
    """Example of how to use the functions"""
    filename = r"C:\Users\HGF1KOR\Documents\EXCEL\excel\data\medical_representative_sales_data.xlsx"
    
    logger.info("=== Loading all sheets as DataFrames ===")
    all_dataframes = load_all_sheets_as_dataframes(filename)
    
    logger.info(f"Loaded {len(all_dataframes)} DataFrames:")
    for i, df in enumerate(all_dataframes):
        logger.info(f"- DataFrame {i}: {df.shape} (rows, columns)")
        logger.info(f"  Columns: {list(df.columns)}")
        logger.info("  First few rows:")
        logger.info(f"\n{df.head(2)}")
        logger.info("-" * 50)
    
    return all_dataframes

if __name__ == "__main__":
    example_usage()


