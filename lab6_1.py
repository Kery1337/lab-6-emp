from __future__ import annotations
import csv
import random
from datetime import date, timedelta
from faker import Faker
from pathlib import Path

OUT_PATH = Path(__file__).resolve(
).parents[1] / "lab6_employees" / "employees.csv"
N = 555  # кількість записів

fake = Faker(locale="uk_UA")
random.seed(42)

PATR_MALE = [
    "Ігорович", "Сергійович", "Олександрович", "Володимирович", "Петрович",
    "Андрійович", "Васильович", "Юрійович", "Миколайович", "Богданович",
    "Олегович", "Романович", "Михайлович", "Тарасович", "Денисович",
    "Вікторович", "Артурович", "Степанович", "Ярославович", "Євгенович"
]

PATR_FEMALE = [
    "Ігорівна", "Сергіївна", "Олександрівна", "Володимирівна", "Петрівна",
    "Андріївна", "Василівна", "Юріївна", "Миколаївна", "Євгенівна",
    "Михайлівна", "Романівна", "Олегівна", "Тарасівна", "Денисівна",
    "Вікторівна", "Богданівна", "Степанівна", "Ярославівна", "Артурівна"
]

HEADERS = [
    "Прізвище", "Ім’я", "По батькові", "Стать", "Дата народження",
    "Посада", "Місто проживання", "Адреса проживання", "Телефон", "Email"
]

def random_birthdate(year_from=1938, year_to=2008) -> date:
    start = date(year_from, 1, 1)
    end = date(year_to, 12, 31)
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))

def make_person(gender: str) -> dict:
    if gender == "Ч":
        first = fake.first_name_male()
        last = fake.last_name_male()
        patronymic = random.choice(PATR_MALE)
    else:
        first = fake.first_name_female()
        last = fake.last_name_female()
        patronymic = random.choice(PATR_FEMALE)

    city = fake.city()
    street = fake.street_address()
    email = f"{fake.user_name()}@{fake.free_email_domain()}"
    job = fake.job()  # ← тепер генерує професію через Faker

    return {
        "Прізвище": last,
        "Ім’я": first,
        "По батькові": patronymic,
        "Стать": "Чоловіча" if gender == "Ч" else "Жіноча",
        "Дата народження": random_birthdate().strftime("%Y-%m-%d"),
        "Посада": job,
        "Місто проживання": city,
        "Адреса проживання": street,
        "Телефон": fake.phone_number(),
        "Email": email
    }

def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    males = int(N * 0.60)
    females = N - males
    genders = ["Ч"] * males + ["Ж"] * females
    random.shuffle(genders)

    rows = [make_person(g) for g in genders]

    with OUT_PATH.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Ok. CSV створено: {OUT_PATH} ({len(rows)} записів)")

if __name__ == "__main__":
    main()
