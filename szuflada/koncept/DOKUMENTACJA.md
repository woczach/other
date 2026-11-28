# DOKUMENTACJA KONCEPCJI — podnoszona podstawa klawiatury (wersja ręczna)

> **Status:** koncept zatwierdzony kierunkowo. **Bez silnika i bez śruby** —
> podnoszenie ręką, blokada **listwą z otworami + bolcem** w płaszczyźnie poziomej.
> Wymiary przykładowe; czekają na dane wejściowe użytkownika.
> Wersje z siłownikiem (01/02) i ze śrubą (03/04) są **archiwalne**.

| | |
|---|---|
| Projekt | Podnoszona podstawa klawiatury (szuflada / pod blat) |
| Wersja | 0.2-koncept (ręczna), 2026-11-28 |
| Jednostki | mm, N, stopnie |
| Parametry | `parametry.json` |
| Obliczenia | `obliczenia.py` (odtwarza wszystkie liczby z tego dokumentu) |

---

## 1. Cel i wymagania

- podnoszenie i opuszczanie klawiatury z poziomu szuflady/biurka,
- **napęd ręczny** — bez silnika, sterownika i zasilania,
- **4 płaskowniki 30×8 na stronę** (2 płaszczyzny × 2 ramiona), razem 8 szt.,
- przeguby na **łożyskach 6×21×7**,
- platforma pozioma, mechanizm w miarę płaski po złożeniu,
- blokada **w płaszczyźnie poziomej, w miejscu gdzie wcześniej była śruba**,
  połączona z pantografem dźwignią + korbowodem.

Obciążenie: **Fv = 40 N** (platforma ~2 kg + klawiatura ~1,5 kg + zapas).
Ręce (10–15 kg) przenoszą ramiona i bolec — nie ma silnika, więc nie ma problemu
z momentem na dole.

---

## 2. Historia decyzji

| Wariant | Ocena | Powód |
|---|---|---|
| Nożyce (X) | odrzucone | siła pozioma rośnie do ∞ przy składaniu |
| Trapez | odrzucone | asymetria, platforma na 2 czopach |
| **Równoległobok** | **wybrany** | platforma pozioma, ramiona przenoszą tylko siły osiowe |
| Siłownik teleskopowy | odrzucone | śruba nie zmienia długości; nie mieści się przy złożeniu |
| Śruba poziomo + dźwignia + N20 | odrzucone | na dole N20 jest za słaby (1,2–7,6 kg·cm) |
| Zawiasy zapadkowe (sofa) | odrzucone | za grube skoki, brak danych o obciążeniu |
| Blokada na osi ramienia | odrzucone | użytkownik nie chce na osi ramienia |
| **Listwa z otworami + bolec (poziomo)** | **WYBRANY** | prosta, mechaniczna, bez prądu, w miejscu śruby |

---

## 3. Kinematyka (bez zmian)

```
A = (0, 30)      czop bazy — ramię tylne
B = (180, 30)    czop bazy — ramię przednie
L = 220          ramię (czop–czop)
φ                kąt ramienia (0° = poziomo)
P1 = A + L·(cosφ, sinφ)      czop platformy (tylne ramię)
P2 = B + L·(cosφ, sinφ)      czop platformy (przednie ramię)
```

Platforma zawsze pozioma. Wysokość: `h = 30 + 220·sinφ + 12`.

| parametr | wartość |
|---|---|
| kąt dolny / górny | **168° / 92°** |
| platforma nad bazą | **88 → 262 mm** |
| skok | **174 mm** |
| wysuw do przodu | **208 mm** |
| baza / platforma | 640×560 / 540×240 mm |

Ramiona to dwusiłowniki — przenoszą tylko siłę osiową (przy 150 N i 12° ~180 N),
więc struktura ma duży zapas. Wąskim gardłem nie jest już silnik, tylko **bolec**.

---

## 4. Blokada: listwa z otworami + bolec

### 4.1 Układ

```
platforma → ramię → dźwignia 110 mm → korbowód 140 mm → listwa z otworami
                                                              ↑
                                                        bolec Ø6 w widelcu
```

- Listwa **30×8×200 mm** leży **poziomo w prowadnicy bazy** (z = 20 mm),
  w tym samym miejscu, gdzie wcześniej była śruba.
- **17 otworów Ø6 co 10 mm**; skok listwy **167,6 mm**.
- Bolec **Ø6 (stal)** wsuwany w widelec (2×6 mm) — sprężyna dociska, uchwyt wyciąga.
- Dźwignia **110 mm** na osi tylnego ramienia, **w osi X = 0** (między płaszczyznami).
- Korbowód **140 mm** z przegubami (łożyska 6×21×7).

### 4.2 Obsługa

1. Podnosisz platformę ręką (~**4 kg**) — dźwignia popycha korbowód, listwa jedzie.
2. Puszczasz bolec / sprężyna wsuwa go w najbliższy otwór — **zablokowane**.
3. Opuszczasz: ciągniesz uchwyt bolca, listwa wraca, puszczasz — bolec wpada w inny otwór.
4. Wszystko w płaszczyźnie poziomej, bez prądu.

### 4.3 Liczby (`obliczenia.py`)

| kąt ramion | platforma | siła na bolcu | krok (10 mm) |
|---|---|---|---|
| 92° (pion) | 262 mm | 5 N | 0,2 mm |
| 110° | 249 mm | 33 N | 4,5 mm |
| 120° | 233 mm | 42 N | 6,6 mm |
| 130° | 211 mm | 52 N | 9,0 mm |
| 150° | 152 mm | 82 N | 16,6 mm |
| 168° (dół) | 88 mm | **181 N** | 33,1 mm |

- Z rękami (150 N): siła na bolcu rośnie do **680 N** w dolnym położeniu.
- Bolec Ø6: ścinanie **12 MPa**, nacisk **14,2 MPa** → stal z dużym zapasem.
- **Krok 0,2–33 mm**: drobny przy górze (tam gdzie się pracuje), gruby przy dole
  (pozycja złożona). Jeśli dół ma być drobniejszy — otwory Ø4 co 6 mm (28 szt.).

---

## 5. Przeguby i łożyska

```
[ płaskownik 8 + łożysko 6×21×7 ]  [ wspornik 18 ]  [ płaskownik 8 + łożysko ]
                 ────── śruba M6 (Ø6 h9) ──────
```

- rozstaw płaszczyzn 26 mm, zewnętrzny 526 mm,
- 4 czopy na stronę × 2 = **8 czopów** + **2 czopy korbowodu** = 10,
- 16 łożysk w ramionach + 2 w korbowodzie = **18**,
- kasowanie luzu: nakrętki samohamowne + podkładki sprężyste.

**Uwaga:** 6×21×7 jest nietypowe (standard: 626 = 6×19×6, 636 = 6×22×7).

---

## 6. BOM (przykład)

| # | Element | Wymiar / uwaga | Ilość |
|---|---|---|---|
| 1 | Płaskownik Al 30×8 | L≈256 (czopy 220) | 8 |
| 2 | Łożysko 6×21×7 | potwierdzić (626 = 6×19×6) | 18 |
| 3 | Śruba M6, trzpień Ø6 h9 | L≈45 + nakrętka | 10 |
| 4 | Podkładka sprężysta M6 | | 10 |
| 5 | Wspornik czopu | Al 18 mm | 8 |
| 6 | Baza | Al 640×560×8 (lub sklejka 12) | 1 |
| 7 | Platforma | Al 540×240×6 + pianka | 1 |
| 8 | **Listwa 30×8×200** | 17 otworów Ø6 co 10 mm | 1 |
| 9 | **Bolec Ø6 + sprężyna + uchwyt** | stal | 1 |
| 10 | Widelec 2×6 mm | prowadzi bolec | 1 |
| 11 | Prowadnica listwy | 2 kątowniki 20×20 | 1 kpl |
| 12 | Dźwignia 30×8, L=110 | na osi ramienia | 1 |
| 13 | Korbowód 20×5, L=140 | + 2 łożyska | 1 |
| 14 | Śruby M6/M5, nakrętki | | kpl |

Bez silnika, sterownika, zasilacza i krańcówek — koszt napędu spada z ~300 zł
do **~50–90 zł** (listwa + bolec + sprężyna + widelec + uchwyt).

---

## 7. Otwarte pytania

1. **Uchwyt bolca** — z boku bazy czy na drążku wyprowadzonym do przodu?
2. **Podziałka otworów** — 10 mm/Ø6 (17 szt.) czy 6 mm/Ø4 (28 szt., drobniej)?
3. **Umiejscowienie listwy** — środek czy bok (rys. 10)?
4. **Montaż** — szuflada / pod blatem / szafa? (głębokość ≥ 560 mm)
5. **Skok** — 60 / 100 / 150 / 174 mm?
6. **Obciążenie** — klawiatura + ręce (10–15 kg chwilowo)?
7. **Łożysko** — potwierdzić 6×21×7.

---

## 8. Ryzyka

- **Krok na dole jest gruby** (33 mm przy 168°) — to pozycja złożona, nie robocza.
  Górny zakres (tam gdzie się pracuje) ma 0,2–9 mm.
- **Bolec i listwa** muszą być ze stali/Al — druk 3D może pełzać pod 680 N.
- **16 przegubów** = potencjalne luzy → platforma może się kiwać; kasować luz.
- Baza 640×560 mm jest duża — sprawdzić, czy wejdzie w szufladę.
- Przy składaniu ramiona idą płasko — osłony, uważać na palce.
- Uchwyt bolca musi być w zasięgu, gdy platforma jest na dole.

---

## 9. Pliki

> **Model 3D:** [`../3d/README.md`](../3d/README.md) — FreeCAD, łożyska 6801,
> profile H/V, części ≤ 180 mm, mocowanie do stołu.

```
koncept/
  01_widoki.png        ARCHIWUM (siłownik teleskopowy)
  02_detale.png        ARCHIWUM (siłownik teleskopowy)
  03_skrajne.png       ARCHIWUM (napęd śrubowy)
  04_zasada_sruby.png  ARCHIWUM (zasada śruby)
  05_alternatywy.png   porównanie napędów (kontekst)
  06_reczny_ratchet.png  wariant A — zęby + zapadka
  07_zapadki_na_osi.png  odrzucony — blokada na osi ramienia
  08_blokada_pozioma.png wariant A — listwa z zębami + zapadka
  09_listwa_otwory.png   **AKTUALNY** — listwa z otworami + bolec
  10_miejsce.png         gdzie umieścić listwę (środek / bok)
  DOKUMENTACJA.md        ten dokument (master)
  OPIS.md                krótkie streszczenie
  parametry.json         parametry (wersja ręczna)
  obliczenia.py          kinematyka + siły + krok + bolec
  rysuj_*.py             generatory rysunków
```

Odtworzenie:

```bash
cd koncept
python3 obliczenia.py
python3 rysuj_otwory.py      # 09 (aktualny)
python3 rysuj_miejsce.py     # 10
```

> Rysunki 01–04 pokazują stary napęd (siłownik / śruba) — zostawione jako historia.
> Aktualny mechanizm: **09** (+ 10 dla umiejscowienia).

---

## 10. Następne kroki

1. Odpowiedzi z sekcji 7.
2. Model parametryczny w FreeCAD (szkic + wyciągnięcia).
3. Rysunki wykonawcze: ramiona, wsporniki, listwa, widelec, platforma + STEP/STL.
4. Prototyp: Al + wydruk 3D wsporników; test sztywności i luzów.
