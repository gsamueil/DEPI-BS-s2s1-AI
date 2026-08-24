import pandas as pd


class DataIngestion:

    def __init__(self, raw_data_path: str):
        self.raw_data_path = raw_data_path

    def initiate_data_ingestion(self) -> pd.DataFrame:
        """
        Read the raw CSV dataset.

        Returns:
            pd.DataFrame: The loaded dataset.

        Raises:
            FileNotFoundError: If the CSV file does not exist.
            pd.errors.EmptyDataError: If the CSV file is empty.
            pd.errors.ParserError: If the CSV file cannot be parsed.
        """

        try:
            df = pd.read_csv(self.raw_data_path)

            print("Data ingestion completed successfully.")
            print(f"Dataset shape: {df.shape}")

            return df

        except FileNotFoundError as e:
            raise FileNotFoundError(
                f"Dataset not found: {self.raw_data_path}"
            ) from e

        except pd.errors.EmptyDataError as e:
            raise ValueError(
                f"The dataset is empty: {self.raw_data_path}"
            ) from e

        except pd.errors.ParserError as e:
            raise ValueError(
                f"Unable to parse the CSV file: {self.raw_data_path}"
            ) from e