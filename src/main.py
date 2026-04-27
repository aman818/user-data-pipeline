from extract import fetch_data
from transform import transform_data
from load import save_raw, save_clean

def main():
    data = fetch_data()
    save_raw(data)

    records = transform_data(data)
    save_clean(records)


if __name__ == "__main__":
    main();

