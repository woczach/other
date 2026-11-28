# Podnoszona podstawa klawiatury — koncept C, wersja ręczna (skrót)

**Pełna dokumentacja: [`DOKUMENTACJA.md`](DOKUMENTACJA.md)** — parametry, wzory,
tabela sił, BOM, decyzje i otwarte pytania.

## W skrócie

- **Mechanizm:** równoległobok (pantograf) — 2 ramiona × 2 płaszczyzny =
  **4 płaskowniki 30×8 na stronę** (8 szt.), **18 łożysk 6×21×7**, 10 czopów M6.
- **Ruch:** platforma pozioma po łuku — **skok 174 mm, wysuw 208 mm**
  (88 → 262 mm nad bazą).
- **Napęd:** **ręczny — bez silnika i śruby.** Podnosisz platformę (~4 kg),
  **listwa z 17 otworami Ø6** (w płaszczyźnie poziomej, w miejscu śruby)
  blokuje się **bolcem Ø6** w widelcu. Opuszczanie: uchwyt bolca.
- **Siła na bolcu:** 181 N spokojnie / 680 N gdy ktoś oprze ręce → bolec Ø6 stal,
  ścinanie 12 MPa, nacisk 14 MPa (duży zapas).
- **Krok:** 0,2–33 mm na otwór — drobny przy górze (tam się pracuje),
  gruby przy dole (pozycja złożona).

## Rysunki

| plik | zawartość |
|---|---|
| `09_listwa_otwory.png` | **aktualny** — listwa + bolec, widok z góry, z boku, przekrój |
| `10_miejsce.png` | gdzie umieścić listwę (środek / bok / dwie) |
| `06_reczny_ratchet.png`, `08_blokada_pozioma.png` | alternatywa A: zęby + zapadka |
| `01–04` | **archiwum** (siłownik / śruba) |

## Odtworzenie liczb

```bash
cd koncept
python3 obliczenia.py     # czyta parametry.json
```

## Następny krok

Odpowiedzi z §7 dokumentacji (uchwyt bolca, podziałka otworów, miejsce listwy,
skok, obciążenie, łożysko) → model FreeCAD i rysunki wykonawcze.
