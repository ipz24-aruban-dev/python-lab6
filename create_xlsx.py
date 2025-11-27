import csv
import openpyxl
from datetime import date

CSV_FILE = 'employees.csv'
XLSX_FILE = 'employees.xlsx'

def calculate_age_from_dob(dob_str):
    try:
        born = date.fromisoformat(dob_str)
        today = date.today()
        return today.year - born.year - ((today.month, today.day) < (born.month, born.day))
    except ValueError:
        return 0

def main():
    wb = openpyxl.Workbook()
    # Видаляємо стандартний аркуш, щоб створити свої
    wb.remove(wb.active)

    sheets_names = ["all", "younger_18", "18-45", "45-70", "older_70"]
    sheets = {name: wb.create_sheet(name) for name in sheets_names}

    headers = ["№", "Прізвище", "Ім’я", "По батькові", "Дата народження", "Вік"]
    full_headers = ["Прізвище", "Ім’я", "По батькові", "Стать", "Дата народження", 
                    "Посада", "Місто проживання", "Адреса проживання", "Телефон", "Email"]

    for name, sheet in sheets.items():
        sheet.append(full_headers)

    try:
        with open(CSV_FILE, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            
            for row in reader:
                age = int(row["Вік"])
                
                row_values = [
                    row["Прізвище"], row["Ім’я"], row["По батькові"], row["Стать"],
                    row["Дата народження"], row["Посада"], row["Місто проживання"],
                    row["Адреса проживання"], row["Телефон"], row["Email"]
                ]

                sheets["all"].append(row_values)

                if age < 18:
                    sheets["younger_18"].append(row_values)
                elif 18 <= age <= 45:
                    sheets["18-45"].append(row_values)
                elif 45 < age <= 70:
                    sheets["45-70"].append(row_values)
                else:
                    sheets["older_70"].append(row_values)
        
        wb.save(XLSX_FILE)
        print("Ok")

    except FileNotFoundError:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV")
    except Exception as e:
        print(f"Повідомлення про неможливість створення XLSX файлу: {e}")

if __name__ == "__main__":
    main()