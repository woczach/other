# DOKUMENTACJA KONCEPCJI — podnoszona podstawa klawiatury

> **Status:** koncept kierunkowo zatwierdzony („idea dobra i słuszna”).
> Wymiary są **przykładowe** — czekają na dane wejściowe użytkownika.
> Dokument opisuje wersję **C: równoległobok + śruba poziomo w bazie + dźwignia**
> (czyli ostatnią, poprawioną). Wersje 01/02 z siłownikiem teleskopowym są nieaktualne.

| | |
|---|---|
| Projekt | Podnoszona podstawa klawiatury (szuflada / pod blat) |
| Wersja | 0.1-koncept, 2026-11-27 |
| Jednostki | mm, N, stopnie |
| Plik parametrów | `parametry.json` |
| Obliczenia | `obliczenia.py` (odtwarza wszystkie liczby z tego dokumentu) |

---

## 1. Cel i wymagania

- podnoszenie i opuszczanie klawiatury z poziomu szuflady/biurka,
- napęd **N20 12 V + śruba gwintowana**,
- **4 płaskowniki 30×8 na stronę** (2 płaszczyzny × 2 ramiona), razem 8 szt.,
- przeguby na **łożyskach 6×21×7**,
- platforma pozioma, mechanizm w miarę płaski po złożeniu.

Założone obciążenie: **Fv = 40 N** (platforma ~2 kg + klawiatura ~1,5 kg + zapas).
Ręce (10–15 kg) przenoszą ramiona i czopy — nie silnik (śruba samohamowna trzyma).

---

## 2. Wybór mechanizmu — historia decyzji

| Wariant | Ocena | Powód |
|---|---|---|
| **A. Nożyce (X)** | odrzucone | siła pozioma `F = Fv·d/h` rośnie do ∞ przy składaniu; duży skok, ale ogromne siły na dole |
| **B. Trapez** (ramiona się nie krzyżują, platforma na czopach, wózki symetryczne) | odrzucone | asymetria napędu, platforma na 2 czopach, trudniejsze prowadzenie |
| **C. Równoległobok (pantograf)** | **WYBRANE** | platforma pozostaje pozioma, ramiona przenoszą tylko siły osiowe, ruch „w górę i do przodu” jak winda TV |
| Siłownik teleskopowy w osi baza–platforma | odrzucone | **śruba nie zmienia długości** — zespół ze śrubą 200 mm ma min. ~230 mm i nie mieści się przy złożeniu; dodatkowo siła → ∞ przy płaskim |
| **Śruba poziomo w bazie + dźwignia** | **WYBRANE** | śruba nigdy się nie przesuwa (zawsze w bazie), dźwignia daje moment wprost na oś, mechanizm rusza nawet z 0° |

**Kluczowy fakt techniczny (wyjaśniony w trakcie):** śruba się nie wydłuża.
Kręcąc się, przesuwa po sobie **nakrętce**; wydłuża się zespół (nakrętka + korbowód).
Śruba 200 mm + silnik + końcówki = zespół min. ~230 mm.

---

## 3. Kinematyka

### 3.1 Geometria (płaszczyzna Y–Z, jeden bok)

```
A = (0, 30)      czop bazy — ramię tylne
B = (180, 30)    czop bazy — ramię przednie
L = 220          długość ramienia (czop–czop)
φ                kąt ramienia od poziomu (0° = poziomo, 90° = pion)
P1 = A + L·(cosφ, sinφ)      czop platformy (tylne ramię)
P2 = B + L·(cosφ, sinφ)      czop platformy (przednie ramię)
```

Platforma jest równoległa do bazy → **zawsze pozioma**.
Wysokość platformy: `z = 30 + L·sinφ + 12` (12 mm dystansu nad czopem).
Wysuw: `y = L·cosφ` (maleje ze wzrostem φ → platforma jedzie do przodu).

### 3.2 Zakres ruchu

| parametr | wartość |
|---|---|
| kąt dolny | **168°** (12° nad poziomem) |
| kąt górny | **92°** (2° od pionu) |
| platforma nad bazą | **88 → 262 mm** |
| skok | **174 mm** |
| wysuw do przodu | **208 mm** |
| baza | 640 × 560 mm |
| platforma | 540 × 240 × 18 mm |

### 3.3 Sprawdzenie wytrzymałości (szacunkowo)

Ramiona to **dwusiłowniki** (przeguby na obu końcach) → przenoszą tylko siłę osiową,
nie zginanie. Przy 15 kg (150 N) i 12°: `F_ramienia ≈ 150/(4·sin12°) ≈ 180 N`.
Płaskownik 30×8 (Al) — naprężenie ~1 MPa. Czopy M6 — ścinanie ~5 MPa.
**Struktura ma duży zapas**; wąskim gardłem jest napęd, nie ramiona.

---

## 4. Napęd

### 4.1 Układ

```
N20 ── sprzęgło 3→8 ── śruba M8×1,25 (poziomo, w kanale bazy)
                              │
                          nakrętka (jeździ 168 mm)
                              │  korbowód r = 140
                              │
                     dźwignia a = 110 na osi ramienia (A)
```

- Śruba leży **poziomo w kanale bazy** (245 × 44 mm), na wysokości `z = 20 mm`,
  podpórki/łożyska na obu końcach. **Nie zmienia położenia** w żadnej pozycji.
- Nakrętka POM/brąz jeździ **-244 → -76 mm** (skok 167,6 mm).
- Korbowód łączy nakrętkę z końcem dźwigni (przeguby).
- Dźwignia jest **w osi X = 0** (między płaszczyznami), na wspólnej osi z tylnym ramieniem
  — na rysunku z boku pokrywa się z ramieniem.
- Kanał można zabudować osłoną → śruba niewidoczna w obu położeniach.

### 4.2 Wzory

```
M_A      = Fv · L · cosφ                    moment od ciężaru na osi A
E        = A + a·(cosφ, sinφ)               koniec dźwigni
y_n      = E_x − √(r² − (E_z − z_s)²)       położenie nakrętki
ramię    = |(E−N) × (A−N)| / r              ramię momentu korbowodu
F_korb   = |M_A| / ramię                    siła w korbowodzie
T_śruby  = F_korb · p / (2π·η)              moment na śrubie (η = 0,30)
```

### 4.3 Wyniki (`obliczenia.py`)

| kąt | platforma | moment śruby | N20 100 (~0,5) | N20 50 (~1,0) |
|---|---|---|---|---|
| 0° | 42 mm | 7,57 kg·cm | nie | nie |
| 5° | 61 mm | 2,39 kg·cm | nie | nie |
| 12° | 88 mm | 1,23 kg·cm | nie | granica |
| 20° | 117 mm | 0,79 kg·cm | nie | OK |
| 30° | 152 mm | 0,55 kg·cm | granica | OK |
| 88° | 262 mm | 0,03 kg·cm | OK | OK |

**Wniosek:** N20 100 obr/min **sam nie podniesie z dołu** — potrzebna sprężyna
wyrównująca (~30 N), mocniejszy silnik/przekładnia albo dłuższa dźwignia.
N20 50 obr/min pracuje od ~20° (platforma ~117 mm).

### 4.4 Śruba

- M8×1,25, długość ~230–250 mm (skok nakrętki 168 + końcówki).
- Kąt wzniosu gwintu **3,3° < kąt tarcia ~8,5°** → **samohamowna**
  (platforma stoi po wyłączeniu zasilania).
- Prędkość: `v = n·p` = 125 mm/min przy 100 obr/min → pełny skok ~81 s
  (przy 50 obr/min ~2,7 min).

---

## 5. Przeguby i łożyska

Jeden czop (na jednym boku):

```
[ płaskownik 8 mm + łożysko 6×21×7 ]  [ wspornik 18 mm ]  [ płaskownik 8 mm + łożysko ]
                 ────────────── śruba M6 (trzpień Ø6 h9) ──────────────
```

- rozstaw płaszczyzn **26 mm** (oś–oś), rozstaw zewnętrzny **526 mm**,
- 4 czopy na stronę × 2 strony = **8 czopów M6**, po **2 łożyska** na czop = **16 łożysk**,
- łożysko wciśnięte w płaskownik (H7), pracuje na pierścieniu zewnętrznym,
  wspornik dociska pierścienie wewnętrzne,
- kasowanie luzu: nakrętka samohamowna + podkładka sprężysta.

**Uwaga:** 6×21×7 jest nietypowe. Standardowe zamienniki: **626 = 6×19×6**,
**636 = 6×22×7**. Jeśli otwór ma dokładnie 21,0 mm — projektować pod 21 H7.

---

## 6. Skrajne pozycje i ograniczenia

- **„Totalnie na dół”** = 168° (12° nad poziomem) → platforma **88 mm** nad bazą.
  Niżej można, ale moment rośnie: 5° → 2,4 kg·cm, 0° → 7,6 kg·cm.
- **„Totalnie w górę”** = 92° → platforma **262 mm**, silnik prawie nic nie trzyma
  (moment 0,03 kg·cm), ale trzeba krancowy ogranicznik (przechył za pion).
- Platforma + klawiatura po złożeniu: ~88 + 18 + ~20 = **~125 mm**.

---

## 7. BOM (przykład)

| # | Element | Wymiar / uwaga | Ilość |
|---|---|---|---|
| 1 | Płaskownik Al 30×8 | L≈256 (czopy 220) | 8 |
| 2 | Łożysko 6×21×7 | potwierdzić (626 = 6×19×6) | 16 |
| 3 | Śruba M6, trzpień Ø6 h9 | L≈45 + nakrętka samohamowna | 8 |
| 4 | Podkładka sprężysta M6 | | 8 |
| 5 | Wspornik czopu | Al 18 mm między płaszczyznami | 8 |
| 6 | Baza | Al 640×560×8 (lub sklejka 12) | 1 |
| 7 | Platforma | Al 540×240×6 + pianka | 1 |
| 8 | Kanał bazy | Al 245×44 (osłona śruby) | 1 |
| 9 | Śruba M8×1,25 | L≈250, kl. 8.8 | 1 |
| 10 | Nakrętka POM/brąz | z kasowaniem luzu | 1 |
| 11 | Łożyska śruby | 608ZZ + podkładki oporowe | 2 + 4 |
| 12 | N20 12 V | 50–100 obr/min, przekładnia metalowa | 1 |
| 13 | Sprzęgło 3→8 mm | elastyczne | 1 |
| 14 | Korbowód | Al 20×5 + 2 łożyska 6×21×7 | 1 |
| 15 | Dźwignia | Al 30×8, L=110 | 1 |
| 16 | Sterownik | DRV8871/TB6612 + ESP32 | 1 |
| 17 | Krańcówki | góra/dół | 2 |
| 18 | Sprężyna wyrównująca | ~30 N (opcjonalnie, zalecana) | 1–2 |

---

## 8. Otwarte pytania (do odpowiedzi przed projektowaniem 3D)

1. **Ruch po łuku** — platforma wysuwa się ~208 mm do przodu. OK, czy ma iść tylko w górę?
2. **Miejsce montażu** — szuflada / pod blatem / szafa? Potrzebne ~560 mm głębokości.
3. **Skok** — 60 / 100 / 150 / 174 mm?
4. **Obciążenie** — sama klawiatura, czy ręce (10–15 kg)?
5. **Łożysko** — czy to naprawdę 6×21×7?
6. **Napęd** — własny układ z N20 czy gotowy siłownik liniowy?
7. **Sterowanie** — przyciski / pilot / czujnik obecności?
8. **Priorytet** — nisko i wolno (mocniejszy silnik/sprężyna) czy szybciej i wyżej?

---

## 9. Ryzyka

- 16 przegubów = 16 potencjalnych luzów → platforma może się kiwać.
  Kasować luz i kontrolować tolerancje.
- N20 100 obr/min jest za słaby na dół zakresu → sprężyna/przekładnia/mocniejszy silnik.
- Śruba pozioma w kanale: trzeba ją uszczelnić/osłonić (kurz, palce).
- Baza 640×560 mm jest duża — sprawdzić, czy wejdzie w szufladę.
- Przy składaniu ramiona idą płasko — osłony, uważać na palce.

---

## 10. Pliki i reprodukcja

```
koncept/
  00_warianty.png        porównanie A/B/C (wybrano C)
  01_widoki.png          widoki ogólne (UWAGA: napęd nieaktualny — siłownik)
  02_detale.png          przegub, BOM, założenia (napęd nieaktualny)
  03_skrajne.png         AKTUALNE: dół/góra + śruba w bazie + tabela sił
  04_zasada_sruby.png    AKTUALNE: zasada śruby i poprawiony napęd
  OPIS.md                krótkie streszczenie (start)
  DOKUMENTACJA.md        ten dokument (master)
  parametry.json         wszystkie parametry wejściowe
  obliczenia.py          kinematyka + siły (czyta parametry.json)
  rysuj_warianty.py      generuje 00
  rysuj_schemat.py       generuje 01
  rysuj_detale.py        generuje 02
  rysuj_skrajne.py       generuje 03
  rysuj_zasade.py        generuje 04
```

Odtworzenie:

```bash
cd koncept
python3 obliczenia.py            # tabele i siły
python3 rysuj_warianty.py        # 00
python3 rysuj_schemat.py         # 01
python3 rysuj_detale.py          # 02
python3 rysuj_skrajne.py         # 03
python3 rysuj_zasade.py          # 04
```

Zmiana parametrów: edytuj `parametry.json` → uruchom `obliczenia.py` →
zaktualizuj liczby w rysunkach (stałe na górze skryptów `rysuj_*.py`).

**Do uporządkowania przy następnym kroku:** ujednolicić stałe w skryptach
rysunkowych z `parametry.json` (teraz są wpisane ręcznie) i przegenerować 01/02
na aktualny napęd i zakres 168…92°.

---

## 11. Następne kroki

1. Zebrać odpowiedzi z sekcji 8 (wymiary, skok, obciążenie, miejsce montażu).
2. Zdecydować napęd: N20 + sprężyna / mocniejszy silnik / gotowy siłownik.
3. Model parametryczny w FreeCAD (szkic + wyciągnięcia, arkusze parametrów).
4. Rysunki wykonawcze (płaskowniki, wsporniki, platforma, kanał) + STEP/STL.
5. Dobór łożysk i śruby pod potwierdzony wymiar; sprawdzenie luzów.
6. Prototyp: wydruk 3D wsporników + Al płaskowniki; test siły i sztywności.
