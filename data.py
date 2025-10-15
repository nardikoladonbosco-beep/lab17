RAW = """Shqipe Kola,17,Tiranë,Python,120
Ardit Hysa,19,Durrës,Excel,80
Elira Daci ,18, Tiranë ,Python, 120
Jon Gega,17,Shkodër,Python,90
Megi Poro,18,Elbasan,Excel,80
,17,Tiranë,Python,120
Erion L,18,Tiranë,Python,abc"""

def parse_csv(raw: str) -> list[tuple[str,int,str,str,float]]:
    rezultat = []
    rreshtat = raw.strip().split('\n')
    for rresht in rreshtat:
        fusha = rresht.split(',')
        if len(fusha) != 5:
            continue
        emri = fusha[0].strip()
        mosha = fusha[1].strip()
        qyteti = fusha[2].strip()
        kursi = fusha[3].strip()
        pagesa = fusha[4].strip()
        if emri == "":
            continue
        try:
            mosha_int = int(mosha)
            pagesa_float = float(pagesa)
        except:
            continue
        rezultat.append((emri, mosha_int, qyteti, kursi, pagesa_float))
    return rezultat

if __name__ == "__main__":
    rows = parse_csv(RAW)
    print(f"Rreshta të vlefshëm: {len(rows)}")
