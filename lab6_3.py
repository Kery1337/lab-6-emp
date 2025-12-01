from __future__ import annotations
import sys
from pathlib import Path
from datetime import date, datetime
import pandas as pd
import matplotlib.pyplot as plt

# --- Шляхи ---
CSV_PATH = Path(__file__).resolve().parent / "employees.csv"
PLOTS_DIR = Path(__file__).resolve().parent / "plots"
PLOTS_DIR.mkdir(parents=True, exist_ok=True)

# --- Функції ---


def calc_age(birth_str: str) -> int:
    """Обчислює повний вік за датою народження."""
    d = datetime.strptime(birth_str, "%Y-%m-%d").date()
    today = date.today()
    return today.year - d.year - ((today.month, today.day) < (d.month, d.day))


def age_category(age: int) -> str:
    """Повертає назву вікової категорії."""
    if age < 18:
        return "younger_18"
    elif 18 <= age < 45:
        return "18-45"
    elif 45 <= age < 70:
        return "45-70"
    else:
        return "older_70"


def safe_read_csv(path: Path) -> pd.DataFrame | None:
    """Спроба зчитати CSV-файл."""
    try:
        df = pd.read_csv(path, encoding="utf-8-sig")
        print("Ok")
        return df
    except FileNotFoundError:
        print("Помилка: CSV файл не знайдено.")
    except Exception as e:
        print(f"Помилка при відкритті CSV: {e}")
    return None


def bar_plot(series: pd.Series, title: str, filename: str):
    """Побудова діаграми та збереження у файл."""
    ax = series.plot(kind="bar", color=[
                     "#3498db", "#e74c3c", "#2ecc71", "#9b59b6"])
    ax.set_title(title)
    ax.set_xlabel("")
    ax.set_ylabel("Кількість")
    plt.tight_layout()
    out_path = PLOTS_DIR / filename
    plt.savefig(out_path)
    plt.show()
    plt.close()
    print(f"Діаграма збережена: {out_path}")

# --- Основна частина ---


def main():
    df = safe_read_csv(CSV_PATH)
    if df is None:
        sys.exit(1)

    # Додавання віку та категорії
    df["Вік"] = df["Дата народження"].apply(calc_age)
    df["Категорія"] = df["Вік"].apply(age_category)

    # --- 1) Кількість чоловіків та жінок ---
    print("\n1️ Кількість співробітників за статтю:")
    gender_counts = df["Стать"].value_counts()
    print(gender_counts.to_string())
    bar_plot(gender_counts, "Кількість співробітників за статтю",
             "gender_count.png")

    # --- 2) Кількість за віковими категоріями ---
    print("\n2️ Кількість співробітників за віковими категоріями:")
    age_counts = df["Категорія"].value_counts().reindex(
        ["younger_18", "18-45", "45-70", "older_70"], fill_value=0)
    print(age_counts.to_string())
    bar_plot(
        age_counts, "Кількість співробітників за віковими категоріями", "age_count.png")

    # --- 3) Кількість чоловіків і жінок у кожній віковій категорії ---
    print("\n3️ Кількість чоловіків та жінок у кожній віковій категорії:")
    cross_tab = pd.crosstab(df["Категорія"], df["Стать"]).reindex(
        ["younger_18", "18-45", "45-70", "older_70"], fill_value=0)
    print(cross_tab.to_string())

    # Створення діаграм для кожної категорії
    for category, row in cross_tab.iterrows():
        bar_plot(
            row, f"Стать у віковій категорії: {category}", f"gender_in_{category}.png")


if __name__ == "__main__":
    main()