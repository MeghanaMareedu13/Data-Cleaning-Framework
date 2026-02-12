import pandas as pd
import numpy as np
import logging
from typing import List, Dict, Any, Optional

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

class DataCleaningPipeline:
    """
    A reusable Data Cleaning Pipeline for production-ready data processing.
    """
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        logger.info(f"Pipeline initialized with {len(self.df)} rows and {len(self.df.columns)} columns.")

    def drop_duplicates(self, subset: Optional[List[str]] = None):
        """Removes duplicate rows."""
        initial_count = len(self.df)
        self.df.drop_duplicates(subset=subset, inplace=True)
        final_count = len(self.df)
        logger.info(f"Dropped {initial_count - final_count} duplicate rows.")
        return self

    def handle_missing_values(self, strategy: Dict[str, Any]):
        """
        Handles missing values based on a strategy dictionary.
        Example: {'age': 'median', 'category': 'mode', 'price': 0}
        """
        for column, method in strategy.items():
            if column not in self.df.columns:
                continue
            
            if method == 'mean':
                self.df[column].fillna(self.df[column].mean(), inplace=True)
            elif method == 'median':
                self.df[column].fillna(self.df[column].median(), inplace=True)
            elif method == 'mode':
                self.df[column].fillna(self.df[column].mode()[0], inplace=True)
            else:
                self.df[column].fillna(method, inplace=True)
            logger.info(f"Handled missing values in column '{column}' using strategy: {method}.")
        return self

    def standardize_column_names(self):
        """Converts column names to snake_case."""
        self.df.columns = (self.df.columns
                          .str.strip()
                          .str.lower()
                          .str.replace(' ', '_')
                          .str.replace('(', '')
                          .str.replace(')', ''))
        logger.info("Standardized column names to snake_case.")
        return self

    def convert_types(self, type_map: Dict[str, str]):
        """Converts columns to specified data types."""
        for column, dtype in type_map.items():
            if column in self.df.columns:
                if dtype == 'datetime':
                    self.df[column] = pd.to_datetime(self.df[column], errors='coerce')
                else:
                    self.df[column] = self.df[column].astype(dtype)
                logger.info(f"Converted column '{column}' to {dtype}.")
        return self

    def remove_outliers_iqr(self, column: str):
        """Removes outliers using the Interquartile Range (IQR) method."""
        if column not in self.df.columns:
            return self
        
        Q1 = self.df[column].quantile(0.25)
        Q3 = self.df[column].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        initial_count = len(self.df)
        self.df = self.df[(self.df[column] >= lower_bound) & (self.df[column] <= upper_bound)]
        logger.info(f"Removed {initial_count - len(self.df)} outliers from '{column}' using IQR.")
        return self

    def strip_whitespace(self, columns: List[str]):
        """Strips whitespace from string columns."""
        for col in columns:
            if col in self.df.columns and self.df[col].dtype == 'object':
                self.df[col] = self.df[col].str.strip()
                logger.info(f"Stripped whitespace from column '{col}'.")
        return self

    def get_data(self) -> pd.DataFrame:
        """Returns the cleaned DataFrame."""
        return self.df
