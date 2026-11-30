# Podnoszona podstawa klawiatury — wersja centralna z sektorem na ramieniu

Model FreeCAD 1.1 pod druk na **Bambu A1 mini (180 × 180 × 180)**.
Mechanizm wisi pod blatem; do **dolnej bramy** (platformy) przykręcasz
**własną deskę** — 4 × M5 od spodu, w kwadracie **140 × 140**.

```
3d/
  podnosnik_klawiatury.FCStd   model (złożenie + arkusz Parametry)
  buduj.py                     generator (odtwarza wszystko od zera)
  parametry3d.py               wszystkie wymiary
  obliczenia3d.py              kinematyka, siły, krok
  sprawdz.py                   kolizje + mieszczenie w 180 mm
  PK-L-H45-300-B.stp/.pdf      prowadnica (dane od producenta)
  podglad.py, kinematyka.png   podglądy
  ramie_wymiary.png            rysunek ramienia B (widoki + przekrój)
  platforma_wymiary.png        dolna brama — widok z góry (płyta, otwór, śruby)
  luzy.png, luzy.py            luzy i pasowania czopów (przekroje + detal)
  eksport/                     STEP złożenia + STEP/STL części
```

## 1. Konstrukcja

- **2 ramiona** (tylne i przednie), oba w osi Y = 0 — jedno ogniwo na ramię.
- Profil **pełny, zaokrąglony 120 × 35 mm** (R9), tuleja **Ø35** na łożyska
  (zlicowana z wysokością belki, więc belka przechodzi gładko w okrągłe końce).
- W belce **3 otwory odchudzające przez wysokość** (stadium 26 × 60) — 19% mniej
  materiału, widoczne z góry i od dołu.
- **Blokada: sektor indeksujący zintegrowany z tylnym ramieniem A** + bolec
  w ramie. Sektor ma **9 otworów Ø6 na R60** (wypalone w ramieniu), bolec Ø6
  wchodzi w nie z boku. Sektor jest **symetryczny względem osi ramienia** —
  środkowy otwór leży dokładnie na osi belki. **Bez tarczy, bez wkrętów
  dociskowych, bez poślizgu.**
- **Rama = dwie ściany boczne 10 mm + JEDNA WIELKA PŁYTA 11 mm** u góry, która
  łączy wszystko (bez ściany tylnej, bez uszek — płyta ma pełną grubość w miejscu
  śrub). Jeden wydruk, jedna bryła. Czopy **45 mm pod blatem**.
- **Prześwity:** tuleja ramienia ma **152 mm** → **4 mm do ściany ramy** z każdej
  strony; góra tulei jest **5 mm pod płytą**; belka 120 mm ma **20 mm** do ścian;
  sektor blokady (y 58…76) ma **4 mm** do ściany.
- **Ustalenie osiowe łożysk:** na każdej ścianie (ramy i wspornika) jest
  **pierścień dystansowy Ø14,5 × 4,2 mm** wokół otworu czopa. Dotyka **tylko
  pierścienia wewnętrznego** łożyska (zewnętrzny ma ~Ø18,5 — jest wolny).
  Dzięki temu ramię nie jeździ wzdłuż czopa, a obraca się bez tarcia o ściany.
- **Dolna brama (Wspornik):** dwie ściany **3,1 mm** + **jedna płyta 11,3 mm**
  z **otworem na ramię** (blat go zasłania) i **4 otworami M5** w kwadracie
  **140 × 140** — deska przykręcana **od spodu**. Ściany siedzą wewnątrz ścian
  ramy (76,3…79,4), więc nic nie trzeba wycinać i część jest symetryczna.
- **Oprawa bolca** to **jeden trapez** (44 mm u ściany → 32 mm na dole), który
  pochłania całe mocowanie bolca — bolec siedzi w otworze w tym trapezie,
  **bez żadnego kółka**.
- Łożyska **6801-2RS 12×21×5**: 8 szt. (po 2 na każdy czop) + **2 zapasowe**.

### Dlaczego sektor w ramieniu, a nie tarcza na tulei

Tarcza była osobną częścią zaciskaną na tulei — połączenie cierne, które przy
poluzowaniu mogło się obrócić. Sektor jest teraz **częścią ramienia A**:
obraca się z nim siłą rzeczy, nie ma czego dokręcać i nie ma poślizgu.
Dodatkowo sektor jest symetryczny względem osi ramienia, więc mieści się
w obrysie części (157 mm) i drukuje się jako **jedna część** — na A1 mini
tarcza w tej samej pozycji wymagałaby 205 mm. Bolec siedzi w **wykuszu ramy**
poniżej dolnej krawędzi ściany (34 mm) — to jedyne miejsce, z którego da się
dojść do otworu w ramieniu.

## 2. Geometria

| | |
|---|---|
| A / B | (0, −45,3) / (135, −45,3) |
| L | 122 mm |
| kąt | **26° … 90°** (ramię pionowo na dole) |
| skok pionowy | **68,5 mm** |
| wysuw (przód–tył) | **109,7 mm** |
| blat (z deską 18 mm) | **45 → 114 mm pod spodem blatu** |
| pozycje | **9** (co 8°) |
| krok | **14,7 mm (góra) … 1,2 mm (dół)**, średnio 8,6 |
| siła na bolcu | **73 N / 274 N** (ręce 150 N) |
| bolec Ø6 | ścinanie 4,8 MPa |
| bolec (punkt) | A + R60 pod kątem **−58°** |
| sektor (lokalnie) | **−35° … +35°** (symetryczny do osi ramienia) |

## 3. Części do druku

| część | szt. | gabaryt [mm] | orientacja | objętość |
|---|---|---|---|---|
| `Ramie_A` | 1 | 157 × 152 × 75 | **na płasko** (sektor ±35° wokół osi) | 528 cm³ |
| `Ramie_B` | 1 | 157 × 152 × 35 | tuleją do góry (jak dotąd) | 492 cm³ |
| `Rama` | 1 | 180 × 180 × 95 | na płasko ścianą | 532 cm³ |
| `Wspornik` | 1 | 175 × 159 × 56 | na płasko ścianą | 131 cm³ |
| `Bolec` | 1 | Ø6 × 42 + uchwyt | — (stal) | — |

Razem ok. **1,67 dm³** bryły — przy 3 ściankach i 15–20% wypełnienia
**~0,4–0,5 kg** filamentu.

Wszystkie drukowane części to **pojedyncze bryły** (sprawdzone `Shape.Solids = 1`).

**Ramie_A** — **na płasko**, ale sektor jest teraz symetryczny, więc schodzi
**21 mm pod belkę**: sektor jest szerszy (±35°), więc schodzi niżej — pod belką
potrzeba ~21 mm podpór (albo druk tuleją do góry z podporami pod sektorem).
Kieszenie łożysk są poziome — mostek ok. 6 mm; klej to kryje.
**Ramie_B** — tuleją do góry (kieszenie pionowe, zero podpór), jak dotąd.
Otwory Ø6 w sektorze są przelotowe przez 14 mm — czyste.

## 4. Montaż

1. **Rama** do spodu blatu — 6 wkrętów; tylna oś ~250 mm od krawędzi stołu.
2. **Łożyska wklej** w kieszenie ramion (Ø21,15) na **Loctite 638 / epoxy** —
   tuleja ma teraz **Ø35**, więc ścianka za kieszenią to **6,9 mm**; nie wciskaj
   łożyska na siłę, bo pierścień pęknie.
3. **Ramiona** na sworzniach Ø12: sworzeń przez ścianę ramy, łożysko, tuleję
   ramienia, drugie łożysko i drugą ścianę.
4. **Wspornik** na końcach ramion, potem **Twoja deska** — 4 × M5 od spodu
   (przez otwory Ø5,5 z podfrezowaniem), kwadrat 140 × 140.
5. **Bolec** w wykuszu ramy (pod dolną krawędzią ściany, przy czopie A) —
   sprężyna dociska, uchwyt wyciąga.
   Sektor jest już częścią ramienia — nie ma nic do dokręcania ani ustawiania.

### Blokada — obsługa

- Podnosisz deskę ręką → sektor obraca się razem z ramieniem A (środkowy
  otwór zawsze leży na jego osi).
- Puszczasz bolec — sprężyna wsuwa go w najbliższy otwór → **zablokowane**.
- Opuszczasz: ciągniesz bolec na zewnątrz (~15 mm), ustawiasz, puszczasz.

### Montaż na prowadnicach (PK-L-H45-300-B, 2 z 4 szt., płasko)

Prowadnice leżą **płasko** bezpośrednio pod blatem (45,3 mm w poziomie,
11,3 mm w pionie), po bokach ramy na y = ±84. **Bez żadnych dystansów.**

- **prowadnice do blatu:** wkręty 4×16 prosto w istniejące otwory ścianki
  (wysuwasz prowadnicę i masz dostęp do łbów),
- **rama do prowadnic:** **M4×20 od dołu** — przez wielką płytę (11 mm) i 5,6 mm
  szczeliny do **nitonakrętki M4** w istniejącym otworze prowadnicy
  (rozwiert Ø6, **nie w bieżni kul**). 4 śruby na stronę (x = 10/55/100/140,
  y = ±74,4), główki pod płytą — dostęp swobodny,
- wysuw **296 mm**; 2 prowadnice zostają w zapasie.

Czopy są **45,3 mm pod blatem**, a płyta wspornika leży **35,5 mm nad czopem**,
więc blat (18 mm) wypada **45–114 mm** pod spodem blatu — o 10 mm niżej niż
w wersji z wysuniętą półką. To cena za to, że płyta nie wchodzi w tuleje ramy
przy najwyższym położeniu (26°).

## 5. Edycja

Wszystko w `parametry3d.py`, potem:

```bash
freecadcmd buduj.py
python3 obliczenia3d.py
python3 sprawdz.py
```

## 6. Sprawdzone

- **0 kolizji** w pozycji montażowej i w całym zakresie **26…90°** (sweep co 1°:
  ramiona + sektor vs wspornik i rama; płyta wspornika ma otwór na ramię).
- Bolec trafia w otwór na **wszystkich 9 pozycjach** (0 mm³).
- Bolec trafia w otwór przy **26° (1.), 50° (środkowy, na osi ramienia)
  i 74° (7.)** — 0 mm³.
- Wszystkie części ≤ 180 mm (`Rama` ma dokładnie **180 × 180** mm — drukować na
  boku; jeśli slicer marudzi, zejdę o 1 mm).
- Prowadnice i kątowniki sprawdzone w pozycji montażowej — **0 kolizji**.
- `podglad.png` — render; `kinematyka.png` — sektor i bolec w 3 położeniach.

## 7. BOM

| element | ilość |
|---|---|
| Łożysko 6801-2RS | 8 (+2 zapas) |
| Sworzeń Ø12 × 190 + nakrętki | 4 |
| Bolec Ø6 + sprężyna + uchwyt | 1 |
| Śruba M5 (deska ↔ płyta wspornika, od spodu) | 4 |
| Prowadnica PK-L-H45-300-B | 2 (+2 zapas) |
| Nitonakrętka M4 (dolna ścianka prowadnicy) | 8 |
| M4×20 (płyta ramy → prowadnice) | 8 |
| Wkręt do drewna 4×16 (prowadnice → blat) | 6 |
