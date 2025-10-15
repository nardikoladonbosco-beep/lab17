from A_data import parse_csv, RAW

def normalize_city(city: str) -> str:
    return city.strip().capitalize()

def normalize_course(course: str) -> str:
    return course.replace(" ", "").capitalize()

def clean_rows(rows: list[tuple[str,int,str,str,float]]) -> list[tuple[str,int,str,str,float]]:
    pastruar = []
    for emri, mosha, qyteti, kursi, pagesa in rows:
        emri = emri.strip()
        if len(emri.replace(" ", "")) < 2:
            continue
        qyteti = normalize_city(qyteti)
        kursi = normalize_course(kursi)
        pastruar.append((emri, mosha, qyteti, kursi, pagesa))
    return pastruar

if __name__ == "__main__":
    rows = parse_csv(RAW)
    clean = clean_rows(rows)
    for r in clean[:3]:
        print(r)
