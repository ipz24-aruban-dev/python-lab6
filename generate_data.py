import csv
import random
from faker import Faker
from datetime import date

fake = Faker(locale='uk_UA')

male_patronymics = [
    "Олександрович", "Іванович", "Дмитрович", "Сергійович", "Андрійович",
    "Миколайович", "Володимирович", "Петрович", "Олексійович", "Юрійович",
    "Васильович", "Григорович", "Михайлович", "Ярославович", "Вікторович",
    "Богданович", "Степанович", "Романович", "Максимович", "Анатолійович"
]

female_patronymics = [
    "Олександрівна", "Іванівна", "Дмитрівна", "Сергіївна", "Андріївна",
    "Миколаївна", "Володимирівна", "Петрівна", "Олексіївна", "Юріївна",
    "Василівна", "Григорівна", "Михайлівна", "Ярославівна", "Вікторівна",
    "Богданівна", "Степанівна", "Романівна", "Максимівна", "Анатоліївна"
]

NUMBER_OF_EMPLOYEES = 500
FILENAME = 'employees.csv'

def calculate_age(born):
    today = date.today()
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))

def generate_employee():
    # 60% чоловіків, 40% жінок
    if random.random() <= 0.6:
        gender = 'Чоловік'
        first_name = fake.first_name_male()
        last_name = fake.last_name_male()
        patronymic = random.choice(male_patronymics)
    else:
        gender = 'Жінка'
        first_name = fake.first_name_female()
        last_name = fake.last_name_female()
        patronymic = random.choice(female_patronymics)

    # Дата народження 1938-2008
    birth_date = fake.date_of_birth(minimum_age=2024-2008, maximum_age=2024-1938)
    age = calculate_age(birth_date)
    
    return {
        "Прізвище": last_name,
        "Ім’я": first_name,
        "По батькові": patronymic,
        "Стать": gender,
        "Дата народження": birth_date.isoformat(),
        "Вік": age,
        "Посада": fake.job(),
        "Місто проживання": fake.city(),
        "Адреса проживання": fake.address().replace('\n', ', '),
        "Телефон": fake.phone_number(),
        "Email": fake.email()
    }

def main():
    with open(FILENAME, mode='w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ["Прізвище", "Ім’я", "По батькові", "Стать", "Дата народження", 
                      "Вік", "Посада", "Місто проживання", "Адреса проживання", "Телефон", "Email"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for _ in range(NUMBER_OF_EMPLOYEES):
            writer.writerow(generate_employee())
    
    print(f"Дані успішно згенеровано у файл {FILENAME}")

if __name__ == "__main__":
    main()