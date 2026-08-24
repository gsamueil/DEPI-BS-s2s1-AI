import pandas as pd


class DataPreprocessing:

    def get_data_summary(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Generate a summary of data types and unique values.

        Args:
            df: Input DataFrame.

        Returns:
            DataFrame containing data types and number of unique values.
        """
        return pd.DataFrame({
            "Dtype": df.dtypes,
            "Num_Unique": df.nunique()
        })

    def drop_columns(
        self,
        df: pd.DataFrame,
        columns: list[str]
    ) -> pd.DataFrame:
        """
        Drop specified columns from the DataFrame.

        Args:
            df: Input DataFrame.
            columns: Columns to remove.

        Returns:
            DataFrame after removing the specified columns.
        """
        return df.drop(columns=columns)