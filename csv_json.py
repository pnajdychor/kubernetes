import csv
import json

def read_csv_file(filename:str) -> list:
    data = []
    with open(filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data.append(row)
    return data

def write_json_file(data:list, filename:str) -> None:
    with open(filename, "w", encoding="utf8") as output_file:
        json.dump(data, output_file)

try:
    csv_data = read_csv_file('data.csv')
    write_json_file(csv_data, 'data.json')
    print("Data has been successfully converted from CSV to JSON.")
except FileNotFoundError:
    print("File not found.")
except Exception as e:
    print("An error occurred:", e)
