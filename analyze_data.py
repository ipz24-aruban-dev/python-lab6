import csv
import matplotlib.pyplot as plt

CSV_FILE = 'employees.csv'

def main():
    gender_counts = {"Чоловік": 0, "Жінка": 0}
    age_categories = {"younger_18": 0, "18-45": 0, "45-70": 0, "older_70": 0}
    gender_age_counts = {
        "younger_18": {"Чоловік": 0, "Жінка": 0},
        "18-45": {"Чоловік": 0, "Жінка": 0},
        "45-70": {"Чоловік": 0, "Жінка": 0},
        "older_70": {"Чоловік": 0, "Жінка": 0}
    }

    try:
        with open(CSV_FILE, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                gender = row['Стать']
                age = int(row['Вік'])

                if gender in gender_counts:
                    gender_counts[gender] += 1

                category = ""
                if age < 18:
                    category = "younger_18"
                elif 18 <= age <= 45:
                    category = "18-45"
                elif 45 < age <= 70:
                    category = "45-70"
                else:
                    category = "older_70"
                
                age_categories[category] += 1

                if gender in gender_age_counts[category]:
                    gender_age_counts[category][gender] += 1
        
        print("Ok")
        print(f"Стать: {gender_counts}")
        print(f"Вікові категорії: {age_categories}")
        print(f"Стать у вікових категоріях: {gender_age_counts}")

        # Діаграма 1: Розподіл статі
        plt.figure(figsize=(10, 6))
        plt.subplot(1, 3, 1)
        plt.pie(gender_counts.values(), labels=gender_counts.keys(), autopct='%1.1f%%', startangle=90)
        plt.title('Розподіл за статтю')

        # Діаграма 2: Вікові категорії
        plt.subplot(1, 3, 2)
        plt.bar(age_categories.keys(), age_categories.values(), color=['blue', 'green', 'orange', 'red'])
        plt.title('Вікові категорії')
        plt.xticks(rotation=45)

        # Діаграма 3: Стать по категоріях
        plt.subplot(1, 3, 3)
        categories = list(gender_age_counts.keys())
        men = [gender_age_counts[cat]["Чоловік"] for cat in categories]
        women = [gender_age_counts[cat]["Жінка"] for cat in categories]
        
        x = range(len(categories))
        plt.bar(x, men, width=0.4, label='Чоловіки', align='center')
        plt.bar(x, women, width=0.4, label='Жінки', bottom=men, align='center')
        plt.xticks(x, categories, rotation=45)
        plt.legend()
        plt.title('Стать у категоріях')

        plt.tight_layout()
        plt.show()

    except FileNotFoundError:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV")
    except Exception as e:
        print(f"Помилка: {e}")

if __name__ == "__main__":
    main()