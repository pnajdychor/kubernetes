import csv
import json

def read_csv_file(filename:str) -> list:
    data = []
    with open(filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data.append(row)
        for line in reader:
            print(f"Imię: {line.get('first_name')}, Email: {line.get('email')}, Opis: {line.get('description')}")
    return data

def write_csv_file():
    first_name = input("Imię: ")
    email = input("Adres e-mail: ")
    description = input("Opis: ")
    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="", encoding="utf8") as file:
        fieldnames=['first_name', 'email', 'description']
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            'first_name': first_name, 
            'email': email, 
            'description': description
        })

try:
    read_file()
except FileNotFoundError:
    pass
write_csv_file()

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
