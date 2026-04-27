import requests
import pandas as pd
import os
def fetch_data():
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    return response.json()


def transform_data(data):
    records = []

    for user in data:
        record = {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "city": user["address"]["city"]
        }
        records.append(record)

    return records


def save_to_csv(records):
    os.makedirs("data", exist_ok=True)
    df = pd.DataFrame(records)
    df.to_csv("data/users.csv", index=False)

def main():
    data = fetch_data()
    records = transform_data(data)
    save_to_csv(records)

if __name__ == "__main__":
    main()