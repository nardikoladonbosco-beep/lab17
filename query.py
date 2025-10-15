from B_clean import clean_rows
from A_data import parse_csv, RAW

def filter_by_course(rows, course: str) -> list:
    return [r for r in rows if r[3] == course]

def filter_by_city(rows, city: str) -> list:
    return [r for r in rows if r[2] == city]

def sum_payments(rows) -> float:
    total = 0
    for r in rows:
        total += r[4]
    return total

def avg_age(rows) -> float:
    if len(rows) == 0:
        return -1
    total = 0
    for r in rows:
        total += r[1]
    return total / len(rows)

if __name__ == "__main__":
    rows = clean_rows(parse_csv(RAW))
    py = filter_by_course(rows, "Python")
    ex = filter_by_course(rows, "Excel")
    tir = filter_by_city(rows, "Tiranë")

    print(f"Python: {len(py)} regjistrime | Shuma: {sum_payments(py)} EUR")
    print(f"Excel: {len(ex)} regjistrime | Shuma: {sum_payments(ex)} EUR")
    print(f"Tiranë | Mesha e moshës: {round(avg_age(tir), 2)}")
