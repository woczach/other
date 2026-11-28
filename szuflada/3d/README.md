# Podnoszona podstawa klawiatury — model 3D (wersja pod stół)

Model parametryczny w FreeCAD 1.1, przygotowany pod druk na **Bambu A1 mini
(180 × 180 × 180 mm)**. Mechanizm wisi pod blatem, blat klawiatury jest pod
stołem — podnosisz go ręką i blokujesz bolcem.

```
3d/
  podnosnik_klawiatury.FCStd   gotowy model (złożenie + arkusz Parametry)
  buduj.py                     generator modelu (odtwarza wszystko od zera)
  parametry3d.py               wszystkie wymiary — edytuj tutaj
  obliczenia3d.py              kinematyka, siły, krok (bez FreeCAD)
  sprawdz.py                   kontrola kolizji i mieszczenia w 180 mm
  podglad.py                   render podglądowy -> podglad.png
  koloruj.py                   kolory w GUI (headless ich nie zapisuje)
  eksport/                     STEP złożenia + STEP/STL każdej części
```

## 1. Najważniejsze założenia

| | |
|---|---|
| Ograniczenie 180 mm | dotyczy **każdej drukowanej części osobno** (stół A1 mini). Złożenie ma ok. **460 × 575 × 210 mm** — inaczej nie zmieściłaby się klawiatura. |
| Mocowanie | 2 ramy boczne przykręcane **wkrętami do spodu stołu** (po 3 otwory Ø4,5 na stronę) + prowadnica listwy (2 wkręty). |
| Platforma | **wisi na ramionach pod stołem**; jej górna powierzchnia jest 84–176 mm pod spodem blatu. |
| Łożyska | **6801-2RS 12×21×5**, wklejane w kieszenie Ø21,15 × 5,4 (z zapasem na klej). |
| Profile | ramiona: **H** 34×34×6 mm; dźwignia: **V** (trójkątne wycięcie); korbowód: płaski 10×10. |
| Blokada | listwa z **11 otworami Ø6 co 10 mm** + bolec Ø6 z boku, sprężyna dociska. |

## 2. Geometria i zakres

```
A = (0, -45)      czop tylny (w ramie)
B = (90, -45)     czop przedni
L = 140           ramię, czop–czop
φ = 18° … 74°     kąt ramion
```

| parametr | wartość |
|---|---|
| skok platformy (pion) | **91 mm** (84 → 176 mm pod blatem) |
| wysuw (przód) | **95 mm** |
| skok listwy | **108 mm** |
| otwory | 11 × Ø6 co 10 mm |
| krok platformy | **~9 mm** na otwór |
| siła na bolcu | **66 N** (samo) / **246 N** (ręce 150 N) |
| bolec Ø6 stal | ścinanie 4,4 MPa — zapas ogromny |
| szerokość blatu | 400 mm (3 segmenty), głębokość 170 mm |

Wszystko przelicza `obliczenia3d.py`:

```bash
python3 obliczenia3d.py
```

## 3. Części do druku

| # | część | szt. | gabaryt [mm] | orientacja / podpory | objętość |
|---|---|---|---|---|---|
| 1 | `Rama_P/L` | 2 | 124 × 44 × 62 | na płasko ścianą (XZ) do stołu, bez podpór | 109 cm³ |
| 2 | `Ramie_A/B` | 4 | 174 × 34 × 34 | **pionowo**, przekrój H = warstwa; brim 8 mm | 118 cm³ |
| 3 | `Wspornik_P/L` | 2 | 177 × 76 × 47 | na płasko ścianą, bez podpór | 186 cm³ |
| 4 | `Blat_1..3` | 3 | 170 × 133/134 × 16 | płasko, bez podpór | 102 cm³ |
| 5 | `Lacznik_1/2` | 2 | 100 × 30 × 4 | płasko | 12 cm³ |
| 6 | `Dzwignia_V` | 1 | 50 × 8 × 125 | płasko na boku (Y do stołu) | 29 cm³ |
| 7 | `Korbowod_V` | 1 | ~116 × 34 × 71 | płasko | 9 cm³ |
| 8 | `Listwa` | 1 | 172 × 26 × 10 | płasko | 33 cm³ |
| 9 | `Prowadnica_A/B` | 2 | 122 × 46 × 109 | dnem do stołu, bez podpór | 61/65 cm³ |
| 10 | `Bolec` | 1 | Ø6 × 58 + uchwyt | — (stal, nie druk) | — |

Razem ok. **1,6 dm³** bryły. Przy 3 ściankach i 20% wypełnienia to ok.
**0,5–0,6 kg** filamentu (PETG lub ASA; PLA na próbę też wystarczy).

> Ramiona mają jednakowy kształt — 4 szt. z jednego pliku, dwa obrócone o 180°.
> Rama i wspornik występują w wersji P i L (odbicie lustrzane).

### Łożyska — 9 szt. + 1 zapas

8 w przegubach (2 w ramie + 2 we wsporniku, na każdą stronę) + 1 w oku
korbowodu. Montaż:

1. Kieszeń Ø21,15 × 5,4 ma 0,15 mm luzu i 0,4 mm zapasu na klej.
2. Oczyść kieszeń, nałóż klej **na obwód zewnętrzny** łożyska (nie do środka).
3. Wciśnij łożysko **równo do dna** kieszeni (np. przez tulejkę).
4. Nie zaklejaj uszczelki 2RS; po związaniu sprawdź, czy pierścień wewnętrzny
   obraca się swobodnie.
5. Alternatywa „na zatopienie”: podgrzej kieszeń opalarką do ~120 °C i wciśnij
   łożysko — pasowanie zaciskowe bez kleju (PETG/ASA).

## 4. Montaż

1. **Ramy** przykręć do spodu blatu — rozstaw osi ramion **440 mm**
   (otwory w stopce: 3, 45, 87 mm wzdłuż X, linia Y = ±170 mm).
2. Wciśnij **osie M12×70** od strony ramienia: łeb → ramię → tuleja dystansowa
   (Ø16/Ø12,2) → łożysko → podkładka + nakrętka na zewnątrz. Nakrętka dociska
   pierścień wewnętrzny, ramię obraca się na łożysku. Nie dokręcaj na siłę.
3. Załóż **platformę**: wsporniki P/L na końce ramion (te same osie), potem
   przykręć 3 segmenty blatu (M4) i 2 łączniki od spodu.
4. **Blokada**: przykręć prowadnicę (2 wkręty, otwory w wieszakach przy
   y = 294 mm), wsuń listwę, załóż bolec ze sprężyną.
5. Korbowód: oko z łożyskiem na dźwigni (oś M12), drugi koniec na sworzeń M6
   w widelcu listwy.
6. Całość złóż/rozłóż ręcznie — powinno chodzić bez oporów; sprawdź, czy listwa
   nie ociera o prowadnicę.

### Blokada — obsługa

- Podnosisz blat ręką (ok. 4 kg) → dźwignia na tylnym ramieniu pcha korbowód →
  **listwa jedzie poziomo** pod blatem.
- Puszczasz bolec — sprężyna wsuwa go w najbliższy otwór → **zablokowane**.
- Opuszczasz: **ciągniesz bolec na zewnątrz** (ok. 30 mm), listwa wraca,
  puszczasz — bolec wpada w inny otwór.
- Krok ~9 mm; zakres 84–176 mm pod blatem.

## 5. Edycja modelu

Wszystkie wymiary są w **`parametry3d.py`**. Po zmianie:

```bash
freecadcmd buduj.py          # odtwarza .FCStd + eksport/
```

albo w GUI FreeCAD: *Macro → Execute* na `buduj.py`.

Co najczęściej się zmienia:

| parametr | znaczenie |
|---|---|
| `baza.rozstaw_ramion` | rozstaw osi ramion (440) — zwiększ dla szerszej klawiatury |
| `platforma.blat_y` / `segmenty` | szerokość blatu (400) i podział na segmenty ≤ 180 |
| `ramie.L` | długość ramienia (140) — większa = większy skok, ale część > 180 |
| `baza.kat_min/max` | zakres wysokości |
| `blokada.podzialka` / `otworow` | gęstość blokady (10 mm / 11 otworów) |
| `lozysko.*` | średnice łożyska i pasowanie kieszeni |

> Uwaga: `buduj.py` buduje bryły od zera. Po zmianie parametrów **nie**
> edytuj kształtów w drzewie — zmień `parametry3d.py` i uruchom ponownie.

## 6. Co zostało sprawdzone

- `sprawdz.py` — **0 kolizji** w pozycji montażowej; ramiona i dźwignia
  sprawdzone też w skrajnych kątach 18° i 74°.
- Wszystkie 20 drukowanych części **mieści się w 180 × 180 × 180**.
- `podglad.png` — render z 4 stron (`python3 podglad.py`).

## 7. BOM — części kupne

| element | ilość | uwagi |
|---|---|---|
| Łożysko 6801-2RS 12×21×5 | 9 (+1 zapas) | wklejane |
| Śruba M12×70 + nakrętka + podkładka | 8 kpl. | osie ramion |
| Tuleja dystansowa Ø16/Ø12,2 | 8 szt. | dł. 16 mm (rama) i 17 mm (platforma) |
| Śruba M12×40 + nakrętka | 1 kpl. | oko korbowodu na dźwigni |
| Śruba M6×30 + nakrętka | 1 kpl. | sworzeń korbowodu w listwie |
| Wkręt M4×16 | 12 szt. | blat + dźwignia |
| Wkręt do drewna 4×30 | 8 szt. | ramy (6) + prowadnica (2) |
| Bolec Ø6 stal + sprężyna + uchwyt | 1 kpl. | skok wyzwalania ~30 mm |

## 8. Do potwierdzenia przed drukiem

1. **Wysokość montażu** — model zakłada spód blatu jako z = 0 i platformę
   84–176 mm pod nim. Jeśli biurko ma np. 740 mm, klawiatura wypadnie
   564–656 mm nad podłogą — sprawdź, czy to pasuje.
2. **Głębokość stołu** — prowadnica sięga 195 mm w głąb od ramy; potrzebne
   ~250 mm wolnego miejsca pod blatem.
3. **Szerokość klawiatury** — blat 400 mm (mieści 65%). Dla pełnej (440 mm)
   zwiększ `rozstaw_ramion` do ~500 i `blat_y` do 480 (segmenty 3 × 160).
4. **Materiał** — pod 246 N na bolcu listwę lepiej zrobić z aluminium
   (ten sam plik `Listwa.step`), a nie z PLA.
