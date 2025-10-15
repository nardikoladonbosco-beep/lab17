from C_query import filter_by_city, filter_by_course, sum_payments, avg_age
from B_clean import clean_rows
from A_data import parse_csv, RAW

def as_money(v: float) -> str:
    return f"{v:.2f}"

def city_summary(rows, city: str) -> str:
    data = filter_by_city(rows, city)
    total = sum_payments(data)
    mes = avg_age(data)
    return f"Qyteti: {city} | Regjistrime: {len(data)} | Shuma: {as_money(total)} EUR | Mesha moshës: {round(mes, 2)}"

def course_summary(rows, course: str) -> str:
    data = filter_by_course(rows, course)
    total = sum_payments(data)
    return f"Kursi: {course} | Regjistrime: {len(data)} | Shuma: {as_money(total)} EUR"

if __name__ == "__main__":
    rows = clean_rows(parse_csv(RAW))
    print(course_summary(rows, "Python"))
    print(course_summary(rows, "Excel"))
    print(city_summary(rows, "Tiranë"))
    print(city_summary(rows, "Durrës"))
