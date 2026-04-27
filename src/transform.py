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
