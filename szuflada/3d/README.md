# Szuflada 1.0 — podnoszona podstawa klawiatury

Model FreeCAD 1.1 pod druk na **Bambu A1 mini (180 × 180 × 180)**.
Mechanizm wisi pod blatem; do **dolnej bramy** (platformy) przykręcasz
**własną deskę** — 8 insertów **M4** od spodu (kwadraty **130** i **100**).

**Wersja 1.0** — dwie bramy 180 × 180 (rama + wspornik jako lustro), jedno ramię
na ogniwo, blokada sektorem **5 × Ø10**, wałki **Ø12** zamykane płytkami na
inserty M3, blat na 8 insertach M4.

```
3d/
  podnosnik_klawiatury.FCStd   model (złożenie + arkusz Parametry)
  buduj.py                     generator (odtwarza wszystko od zera)
  parametry3d.py               wszystkie wymiary
  obliczenia3d.py              kinematyka, siły, krok
  sprawdz.py                   kolizje + mieszczenie w 180 mm
  podglad.py, podglad.png      render 4 widoków
  wymiary.png, wymiary.py      rysunek poglądowy ze wszystkimi wymiarami (kody S/R/K/W/H)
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
  w ramie. Sektor ma **5 otworów Ø10 na R60** (wypalone w ramieniu), bolec **Ø10**
  wchodzi w nie z boku (co 16°, bez potrzeby mikrodokładności). Sektor jest **symetryczny względem osi ramienia** —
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
- **Dolna brama (Wspornik) = lustro ramy:** dwie ściany **10 mm** + **jedna
  płyta 11,3 mm na dole**, 180 × 180, bez trapezu. Czopy 19,8 mm pod górną
  krawędzią ścian, 22,5 mm nad płytą (5,0 mm pod tulejami). **8 gniazd pod
  inserty M4** (Ø6,2 × 7,5, wiercone **od spodu**): kwadrat **130 × 130**
  (25 mm od krawędzi) + kwadrat **100 × 100** na jego przekątnych.
- **Zabezpieczenie wałków:** wałek to **zwykły pręt Ø12** przycięty **na równo
  ze ścianami (180 mm)**, bez łba i bez nakrętki. Na zewnętrznej stronie każdej
  ściany jest **jedna wielka płytka 180 × 43 × 4**, która zamyka **oba wałki**
  danej bramy. **2 śruby M3 na płytkę** — po jednej na czop, od wewnętrznej
  strony, **10 mm od powierzchni wałka** (16 mm od osi) → **4 płytki**
  (2 rama + 2 wspornik), **8 gniazd M3**.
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
| blat (z deską 18 mm) | **103 → 172 mm pod spodem blatu** |
| pozycje | **5** (co 16°) |
| krok | **28,2 mm (góra) … 4,7 mm (dół)**, średnio 17,1 |
| siła na bolcu | **73 N / 274 N** (ręce 150 N) |
| bolec Ø10 | ścinanie 1,7 MPa |
| bolec (punkt) | A + R60 pod kątem **−58°** |
| sektor (lokalnie) | **−40° … +40°** (symetryczny do osi ramienia) |

## 3. Części do druku

| część | szt. | gabaryt [mm] | orientacja | objętość |
|---|---|---|---|---|
| `Ramie_A` | 1 | 157 × 152 × 87 | **na płasko** (sektor ±40° wokół osi) | 536 cm³ |
| `Ramie_B` | 1 | 157 × 152 × 87 | tuleją do góry (sektor wykadrowany) | 492 cm³ |
| `Rama` | 1 | 180 × 180 × 95 | na płasko ścianą | 518 cm³ |
| `Wspornik` | 1 | 180 × 180 × 54 | na płasko ścianą | 512 cm³ |
| `KeeperRama` | 2 | 180 × 43 × 4 | płasko | 30,9 cm³ |
| `KeeperWsp` | 2 | 180 × 43 × 4 | płasko | 30,7 cm³ |
| `Bolec` | 1 | Ø10 × 42 + uchwyt Ø20 | — (stal) | — |

Razem ok. **2,18 dm³** bryły — przy 3 ściankach i 15–20% wypełnienia
**~0,55–0,65 kg** filamentu.

Wszystkie drukowane części to **pojedyncze bryły** (sprawdzone `Shape.Solids = 1`).

**Ramie_A** — **na płasko**, ale sektor jest symetryczny, więc schodzi
**~26 mm pod belkę** — pod sektorem potrzeba ~26 mm podpór (albo druk tuleją
do góry z podporami pod sektorem).
Kieszenie łożysk są poziome — mostek ok. 6 mm; klej to kryje.
**Ramie_B** — tuleją do góry (kieszenie pionowe, zero podpór), jak dotąd.
Otwory Ø10 w sektorze są przelotowe przez 18 mm — czyste.

## 4. Montaż

1. **Rama** do spodu blatu — **6 insertów M4** w płycie (od góry), śruby M4
   wchodzą od góry przez blat; tylna oś ~250 mm od krawędzi stołu.
2. **Łożyska wklej** w kieszenie ramion (Ø21,15) na **Loctite 638 / epoxy** —
   tuleja ma teraz **Ø35**, więc ścianka za kieszenią to **6,9 mm**; nie wciskaj
   łożyska na siłę, bo pierścień pęknie.
3. **Ramiona** na sworzniach Ø12: sworzeń przez ścianę ramy, łożysko, tuleję
   ramienia, drugie łożysko i drugą ścianę.
4. **Wspornik** na końcach ramion, potem **Twoja deska** — wkręcana od spodu
   w 8 insertów M4 (kwadraty 130 i 100).
5. **Bolec** w wykuszu ramy (pod dolną krawędzią ściany, przy czopie A) —
   sprężyna dociska, uchwyt wyciąga.
   Sektor jest już częścią ramienia — nie ma nic do dokręcania ani ustawiania.

### Blokada — obsługa

- Podnosisz deskę ręką → sektor obraca się razem z ramieniem A (środkowy
  otwór zawsze leży na jego osi).
- Puszczasz bolec — sprężyna wsuwa go w najbliższy otwór → **zablokowane**.
- Opuszczasz: ciągniesz bolec na zewnątrz (~15 mm), ustawiasz, puszczasz.

### Mocowanie do blatu (bez prowadnic)

Prowadnice **wypadły z projektu** — rama wisi bezpośrednio pod blatem.

- **rama do blatu:** **6 insertów M4** wtopionych od góry w płytę ramy —
  gniazda **Ø6,2 × 7,5** (zostaje 2,5 mm materiału). Rzędy **35 / 51 / 131 mm
  od przedniej krawędzi**, w dwóch rzędach **y = ±65** (25 mm od boku).
  Śruba M4 wchodzi od góry (przez blat) w insert.
- nic nie jeździ w poziomie — cały mechanizm jest przykręcony na stałe,
  a blat klawiatury podnosisz ramionami.

Czopy są **45,3 mm pod blatem**, a płyta wspornika leży **22,5 mm pod czopem**
— czyli **5,0 mm pod tulejami ramion (Ø35)**, symetrycznie do 5,3 mm u góry.
Blat (18 mm) na płycie wypada **103–172 mm** pod spodem blatu.

## 5. Edycja

Wszystko w `parametry3d.py`, potem:

```bash
freecadcmd buduj.py
python3 obliczenia3d.py
python3 sprawdz.py
```

## 6. Sprawdzone

- **0 kolizji** w pozycji montażowej i w całym zakresie **26…90°** (sweep co 1°:
  ramiona + sektor vs wspornik i rama).
- Bolec trafia w otwór na **wszystkich 5 pozycjach** (26 / 42 / 58 / 74 / 90°)
  — 0 mm³ na każdej.
- Wszystkie części ≤ 180 mm (`Rama` ma dokładnie **180 × 180** mm — drukować na
  boku; jeśli slicer marudzi, zejdę o 1 mm).
- `podglad.png` — render 4 widoków; `wymiary.png` — rysunek z kodami; `luzy.png` — przekroje czopów.

## 7. BOM

| element | ilość |
|---|---|
| Łożysko 6801-2RS | 8 (+2 zapas) |
| Pręt Ø12 h6 × 180 (na 4 wałki: 72 cm) | 4 |
| Bolec Ø10 + sprężyna + uchwyt (Ø20) | 1 |
| Insert M4 do druku (wspornik ↔ deska) | 8 |
| Śruba M4 (deska ↔ insert) | 8 |
| Insert M3 do druku (płytki zabezpieczające) | 8 |
| Wkręt M3 × 16 (płytka → insert) | 8 |
| Insert M4 do druku (rama → blat) | 6 |
| Śruba M4 (blat → insert) | 6 |
