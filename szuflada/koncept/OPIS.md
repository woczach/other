# Podnoszona podstawa klawiatury — koncept C (skrót)

**Pełna dokumentacja: [`DOKUMENTACJA.md`](DOKUMENTACJA.md)** — tam są wszystkie
parametry, wzory, tabela sił, BOM, decyzje i otwarte pytania.

## W skrócie

- **Mechanizm:** równoległobok (pantograf) — 2 ramiona równoległe × 2 płaszczyzny
  = **4 płaskowniki 30×8 na stronę** (8 szt.), **16 łożysk 6×21×7**, 8 czopów M6.
- **Ruch:** platforma pozioma, ale nie pionowo — po łuku: **skok 174 mm,
  wysuw do przodu 208 mm** (88 → 262 mm nad bazą).
- **Napęd:** śruba **M8×1,25 leży poziomo w kanale bazy** (nie zmienia położenia),
  nakrętka jeździ 168 mm i przez korbowód popycha **dźwignię 110 mm** na osi ramienia.
  Śruba samohamowna (3,3° < tarcie) — platforma stoi bez zasilania.
- **Ograniczenie:** im niżej, tym większy moment. N20 100 obr/min (~0,5 kg·cm)
  uciągnie dopiero od ~50°; na dole potrzebny N20 50 obr/min, przekładnia
  albo sprężyna wyrównująca.

## Rysunki

| plik | zawartość |
|---|---|
| `03_skrajne.png` | **aktualne** — dół/góra, śruba w bazie, tabela sił |
| `04_zasada_sruby.png` | **aktualne** — zasada śruby (3 stany) + poprawiony napęd |
| `01_widoki.png`, `02_detale.png` | widoki ogólne i BOM; **napęd nieaktualny** (siłownik) |
| `00_warianty.png` | porównanie układów A/B/C |

## Odtworzenie liczb

```bash
cd koncept
python3 obliczenia.py     # czyta parametry.json, wypisuje kinematykę i siły
```

## Następny krok

Odpowiedzi na 8 pytań z `DOKUMENTACJA.md` §8 (skok, obciążenie, miejsce montażu,
potwierdzenie łożyska, priorytet: nisko/wolno czy szybko/wyżej) → model FreeCAD.
