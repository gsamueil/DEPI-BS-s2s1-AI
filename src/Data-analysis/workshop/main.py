from config.config import DROP_COLUMNS
from src.components.data_preprocessing import DataPreprocessing
from src.components.data_ingestion import DataIngestion
from config.config import settings
import pandas as pd

def main():

    ingestion = DataIngestion(settings.raw_data_path)
    preprocessing = DataPreprocessing()

    df = ingestion.initiate_data_ingestion()

    while True:

        print("\n==========================================")
        print("      Titanic Data Preprocessing")
        print("==========================================")
        print("1. Show Data Summary")
        print("2. Drop Unnecessary Columns")
        print("3. Show Current Data")
        print("4. Exit")
        print("==========================================")

        choice = input("Enter your choice: ")

        if choice == "1":

            summary = preprocessing.get_data_summary(df)
            print("\n", summary)

        elif choice == "2":

            df = preprocessing.drop_columns(
                df,
                DROP_COLUMNS
            )

            print("\nColumns dropped successfully!")

        elif choice == "3":

            print("\n", df.head())

        elif choice == "4":

            print("\nExiting...")
            break

        else:

            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()