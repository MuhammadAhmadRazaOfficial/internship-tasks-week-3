import csv
import json 
CSV_FILE = "data.csv"
JSON_FILE = "data.json"
def csv_to_json():
    try:
        with open(CSV_FILE, "r", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)  
            data = list(reader)  
        with open(JSON_FILE, "w", encoding="utf-8") as jsonfile:
            json.dump(data, jsonfile, indent=4)
        print(f"CSV data from '{CSV_FILE}' converted to JSON in '{JSON_FILE}'.")
    except FileNotFoundError:
        print(f"Error: CSV file '{CSV_FILE}' not found.")
csv_to_json()
