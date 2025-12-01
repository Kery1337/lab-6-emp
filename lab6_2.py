from __future__ import annotations
import sys
from pathlib import Path
from datetime import date, datetime
import pandas as pd

# Шляхи до файлів
CSV_PATH = Path(__file__).resolve(
).parents[1] / "lab6_employees" / "employees.csv"
XLSX_PATH = Path(__file__).resolve(
).parents[1] / "lab6_employees" / "employees.xlsx"

# Колонки з CSV, які нас цікавлять
COLS = [
    "Прізвище", "Ім’я", "По батькові", "Дата народження"
]


def calc_age(birth_str: str) -> int:
    """Обчислює повний вік на поточну дату."""
    d = datetime.strptime(birth_str, "%Y-%m-%d").date()
    today = date.today()
    return today.year - d.year - ((today.month, today.day) < (d.month, d.day))


def categorize(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Розподіл по вікових категоріях."""
    bins = {
        "younger_18": df[df["Вік"] < 18],
        "18-45": df[(df["Вік"] >= 18) & (df["Вік"] < 45)],
        "45-70": df[(df["Вік"] >= 45) & (df["Вік"] < 70)],
        "older_70": df[df["Вік"] >= 70],
    }
    return bins


def simplify(df: pd.DataFrame) -> pd.DataFrame:
    """Створює спрощену таблицю для категорійних аркушів."""
    simplified = df[COLS + ["Вік"]].copy()
    simplified.insert(0, "№", range(1, len(simplified) + 1))
    return simplified


def main():
    # 1. Спроба відкрити CSV
    try:
        df = pd.read_csv(CSV_PATH, encoding="utf-8-sig")
    except FileNotFoundError:
        print("Помилка: CSV файл не знайдено.")
        sys.exit(1)
    except Exception as e:
        print(f"Помилка при відкритті CSV: {e}")
        sys.exit(1)

    try:
        # 2. Додати вік
        df["Вік"] = df["Дата народження"].apply(calc_age)

        # 3. Створити Excel з 5 аркушами
        with pd.ExcelWriter(XLSX_PATH, engine="openpyxl") as writer:
            # Усі дані
            df.to_excel(writer, sheet_name="all", index=False)

            # Вікові категорії (спрощена таблиця)
            for name, part in categorize(df).items():
                simplified = simplify(part)
                simplified.to_excel(writer, sheet_name=name, index=False)

        print("Ok")
    except PermissionError:
        print("Неможливо створити XLSX (файл зайнятий або немає доступу).")
    except Exception as e:
        print(f"Помилка при створенні XLSX: {e}")


if __name__ == "__main__":
    main()