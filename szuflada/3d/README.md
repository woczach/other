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
  koloruj.py                   kolory w GUI
  eksport/                     STEP złożenia + STEP/STL części
```

## 1. Co się zmieniło

- **2 ramiona** zamiast 4 (po jednym na ogniwo: tylne i przednie), oba w osi Y=0.
- Przekrój **X**: 120 mm szerokości (Y) × 56 mm wysokości (Z), pręty 16 mm,
  tuleja Ø34 na łożyska na obu końcach.
- **Bez blatu** — osobna `Plyta_deski` z **4 otworami Ø5,5** pod deskę użytkownika.
- 8 łożysk w ramionach (po 2 na każdy czop) + 1 w korbowodzie = **9 szt.**

### Dlaczego X ma 56 mm, a nie 120 mm

Dwa ogniwa równoległoboku **zbliżają się do siebie przy składaniu**.
Odstęp osi to 135 mm, więc przy kącie 26° dzieli je
`135 · sin 26° = 59 mm`. Przekrój wyższy niż ~55 mm zachodziłby na siebie.
X 120 × 120 jest kinematycznie niemożliwy przy skoku 73 mm
(przy 120 mm wysokości kąt musiałby być > 63°, czyli skok ~10 mm).

Dlatego X jest **szeroki i płaski**: 120 mm w bok (to daje sztywność
i „jebutność”), 56 mm w pionie (to maksimum przy tym skoku).

## 2. Geometria

| | |
|---|---|
| A / B | (0, −70) / (135, −70) |
| L | 140 mm |
| kąt | 26° … 74° |
| skok pionowy | **73 mm** |
| wysuw | **87 mm** |
| blat (z deską 18 mm) | **43 → 117 mm pod spodem blatu** |
| krok blokady | **~7,3 mm** (8 otworów Ø6 co 10 mm) |
| siła na bolcu | 57 N / 213 N (ręce 150 N) |
| bolec Ø6 | ścinanie 3,8 MPa |

## 3. Części do druku

| część | szt. | gabaryt [mm] | orientacja | objętość |
|---|---|---|---|---|
| `Ramie_A/B` | 2 | 174 × 140 × 56 | **na boku, tuleją do góry** (Y pionowo) | 627 cm³ |
| `Rama` | 1 | 165 × 156 × 87 | na płasko ścianą | 315 cm³ |
| `Wspornik` | 1 | 175 × 156 × 110 | na płasko ścianą | 211 cm³ |
| `Plyta_deski` | 1 | 68 × 172 × 6 | płasko | 69 cm³ |
| `Dzwignia_V` | 1 | 46 × 16 × 132 | płasko | 31 cm³ |
| `Korbowod_V` | 1 | 121 × 40 × 53 | płasko | 12 cm³ |
| `Listwa` | 1 | 152 × 26 × 10 | płasko | 30 cm³ |
| `Prowadnica_A/B` | 2 | 105/125 × 46 × 109 | dnem do stołu | 55/66 cm³ |
| `Bolec` | 1 | Ø6 × 58 | — (stal) | — |

Razem ok. **2,0 dm³** bryły — przy 3 ściankach i 15% wypełnienia to
**~0,8–1,0 kg** filamentu. Same ramiona to ~1,25 dm³, więc drukują się długo
(po ok. 10–15 h na sztukę) — **wydrukuj najpierw jedno ramię**.

### Ramiona — orientacja

Drukuj **stojąco na tulei** (oś Y pionowo): kieszenie łożysk są wtedy pionowe
i wychodzą czyste, a pręty X narastają pod 20° — podpory nie są potrzebne.
(Przy osi X pionowo przekrój byłby stały, ale otwory łożysk wypadłyby poziomo
i wymagałyby podpór w środku.)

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
| Sworzeń Ø12 × 156 (lub M12×160) + nakrętki | 4 |
| Śruba M12×30 + nakrętka (oko dźwigni) | 1 |
| Śruba M6×26 + nakrętka (listwa) | 1 |
| Śruba M6×20 (płyta ↔ wspornik) | 2 |
| Śruba M5 (deska ↔ płyta) | 4 |
| Wkręt do drewna 4×30 | 8 |
| Bolec Ø6 + sprężyna + uchwyt | 1 |
