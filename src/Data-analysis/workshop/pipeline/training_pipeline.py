from config.config import DROP_COLUMNS
from src.components.data_preprocessing import DataPreprocessing


preprocessing = DataPreprocessing()

# 1. Data Summary
summary = preprocessing.get_data_summary(df)
print(summary)

# 2. Drop unnecessary columns
df = preprocessing.drop_columns(
    df,
    DROP_COLUMNS
)