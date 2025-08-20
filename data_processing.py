import pandas as pd
from pymongo import MongoClient

class User:
    def __init__(self, db_name='surveyDB', collection_name='users'):
        client = MongoClient("mongodb://localhost:27017/")
        self.collection = client[db_name][collection_name]

    def export_to_csv(self, filename="participants.csv"):
        data = list(self.collection.find({}, {"_id": 0}))
        df = pd.DataFrame(data)

        # If expenses is a dict, expand it into columns
        if "expenses" in df.columns:
            expenses_df = df["expenses"].apply(pd.Series).fillna(0)
            df = pd.concat([df.drop(columns=["expenses"]), expenses_df], axis=1)

        df.to_csv(filename, index=False)
        print(f"Data exported to {filename}")
        print("Preview of data:")
        print(df.head())

if __name__ == "__main__":
    user_data = User()
    user_data.export_to_csv()
