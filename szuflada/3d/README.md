# Podnoszona podstawa klawiatury — wersja CENTRALNA (jeden X na ogniwo)

Model FreeCAD 1.1 pod druk na **Bambu A1 mini (180 × 180 × 180)**.
Mechanizm wisi pod blatem; do wspornika przykręcasz **własną deskę** —
4 otwory Ø5,5. Nie ma drukowanego blatu.

```
3d/
  podnosnik_klawiatury.FCStd   model (złożenie + arkusz Parametry)
  buduj.py                     generator (odtwarza wszystko od zera)
  parametry3d.py               wszystkie wymiary
  obliczenia3d.py              kinematyka, siły, krok
  sprawdz.py                   kolizje + mieszczenie w 180 mm
  podglad.py                   render -> podglad.png
  kinematyka.png               tor dzwigni / korbowodu / listwy
  koloruj.py                   kolory w GUI
  eksport/                     STEP złożenia + STEP/STL części
```

## 1. Co się zmieniło

- **2 ramiona** zamiast 4 (po jednym na ogniwo: tylne i przednie), oba w osi Y=0.
- **Pełny, zaokrąglony profil** 120 × 56 mm (narożniki R14) — gładka belka.
- **Tuleja Ø56** — równa wysokości belki, więc jest z nią zlicowana od góry
  i dołu (belka przechodzi gładko w okrągłe końce). Symetryczna, ±80 mm.
  Po jednej stronie siedzi na niej zacisk dźwigni.
- **3 otwory odchudzające przez wysokość belki** (przez Z, widoczne z góry
  i od dołu): stadium 26 × 60 mm, zaokrąglone końce — zdejmują **19%** masy
  ramienia (1252 → 1014 cm³), a zostawiają 30 mm ścianek po bokach.
- **Bez blatu** — osobna `Plyta_deski` z **4 otworami Ø5,5** pod deskę użytkownika.
- 8 łożysk w ramionach (po 2 na każdy czop) + 1 w korbowodzie = **9 szt.**

### Dlaczego L = 122 mm

Tuleja Ø56 wystaje po 28 mm przed każdy czop, więc ramię ma
`122 + 56 = 178 mm` — maksimum pod stół 180. Przy L = 140 (jak wcześniej)
wychodziło 196 mm, czyli za dużo. Skok spadł z 73 do **64 mm**.

Dwa ogniwa równoległoboku **zbliżają się do siebie przy składaniu**.
Odstęp osi to 135 mm, więc przy kącie 26° dzieli je
`135 · sin 26° = 59 mm`. Wyższy przekrój zachodziłby na siebie —
dlatego 56 mm to maksimum przy skoku 73 mm. Szerokość 120 mm jest dowolna
(mieści się w 180 mm) i daje sztywność na boki.

## 2. Geometria

| | |
|---|---|
| A / B | (0, −70) / (135, −70) |
| L | 122 mm |
| kąt | 26° … 74° |
| skok pionowy | **64 mm** |
| wysuw | **76 mm** |
| blat (z deską 18 mm) | **35 → 99 mm pod spodem blatu** |
| krok blokady | **~9 mm** (8 otworów Ø6 co 10 mm) |
| siła na bolcu | 49 N / 185 N (ręce 150 N) |
| bolec Ø6 | ścinanie 3,3 MPa |

## 3. Części do druku

| część | szt. | gabaryt [mm] | orientacja | objętość |
|---|---|---|---|---|
| `Ramie_A/B` | 2 | 178 × 160 × 56 | **na płasko, najszerszą ścianą do stołu** (Y pionowo) | 1013 cm³ |
| `Rama` | 1 | 165 × 176 × 87 | na płasko ścianą | 315 cm³ |
| `Wspornik` | 1 | 175 × 176 × 110 | na płasko ścianą | 211 cm³ |
| `Plyta_deski` | 1 | 68 × 176 × 6 | płasko | 69 cm³ |
| `Dzwignia_V` | 1 | 72 × 16 × 148 | płasko | 49 cm³ |
| `Korbowod_V` | 1 | 125 × 52 × 55 | płasko | 22 cm³ |
| `Listwa` | 1 | 152 × 26 × 10 | płasko | 30 cm³ |
| `Prowadnica_A/B` | 2 | 105/125 × 58 × 112 | dnem do stołu | 109/127 cm³ |
| `Bolec` | 1 | Ø6 × 58 | — (stal) | — |

Razem ok. **2,8 dm³** bryły — ale to model pełny: przy **3 ściankach i 15–20%
wypełnienia (gyroid)** wychodzi **~0,7–0,9 kg** filamentu. Ramiona są pełne
w środku tylko w modelu — slicer wypełni je siatką. Drukują się długo
(po ok. 8–12 h na sztukę) — **wydrukuj najpierw jedno ramię**.

### Ramiona — orientacja

Drukuj **na płasko najszerszą ścianą** (oś Y pionowo, wysokość 160 mm,
podstawa 174 × 56). Kieszenie łożysk są wtedy pionowe i wychodzą czyste.
Kieszeń od strony stołu (przy y = −60) robi mały mostek Ø21 — włącz
„mostkowanie” w slicerze albo rozwierć po druku. Brim 5 mm.

## 4. Montaż

1. **Rama** do spodu blatu — 6 wkrętów; tylna oś ~**250 mm od krawędzi stołu**
   (wtedy deska wypada przy krawędzi).
2. **Ramiona** na sworznie: sworzeń Ø12 przechodzi przez ścianę ramy, łożysko,
   tuleję ramienia, drugie łożysko i drugą ścianę. Nakrętki po obu stronach.
3. **Wspornik** na końce ramion (te same sworznie).
4. **Plyta_deski** przykręcona do wspornika 2× M6, do niej **Twoja deska**
   4× M5 (otwory Ø5,5; nakrętki od spodu).
5. **Blokada**: prowadnice pod blatem (2 wkręty), listwa, bolec ze sprężyną;
   korbowód z dźwigni (zacisk na tulei ramienia) na sworzeń M6 w listwie.

## 5. Edycja

Wszystko w `parametry3d.py`, potem:

```bash
freecadcmd buduj.py
python3 obliczenia3d.py
python3 sprawdz.py          # 0 kolizji
```

## 6. Sprawdzone

- **0 kolizji** w pozycji montażowej i w skrajnych kątach 26° / 74°.
- Wszystkie części ≤ 180 mm (największa: ramię 174).
- `podglad.png` — render z 4 stron.

## 7. BOM

| element | ilość |
|---|---|
| Łożysko 6801-2RS | 9 (+1 zapas) |
| Sworzeń Ø12 × 176 + nakrętki | 4 |
| Śruba M12×30 + nakrętka (oko dźwigni) | 1 |
| Śruba M6×26 + nakrętka (listwa) | 1 |
| Śruba M6×20 (płyta ↔ wspornik) | 2 |
| Śruba M5 (deska ↔ płyta) | 4 |
| Wkręt do drewna 4×30 | 8 |
| Bolec Ø6 + sprężyna + uchwyt | 1 |
