DROP_COLUMNS = [
    "PassengerId",
    "Name",
    "Ticket"
]

class Settings:
    def __init__(self):
        self.raw_data_path = "data/raw/titanic.csv"


settings = Settings()