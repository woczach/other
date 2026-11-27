# Obudowa NodeMCU v3 + AHT20/BMP280 + CCS811

Wersja finalna: **jeden korpus** z mocowaniem płytek i **kwadratowym przepustem
kablowym**. Stare wersje (v1–v4) zostały usunięte.

## Układ

- `KORPUS` — jeden wydruk:
  - komora NodeMCU (przód),
  - komora czujników (tył),
  - podwójna ścianka **2,5 + 10 + 2,5 mm**,
  - słupki montażowe płytek (przekrój diamentu – druk bez podpór),
  - **wzmocnione narożniki z otworami na inserty M3** do pokryw,
  - **kwadratowy przepust kablowy 20 × 20 mm**.
- `POKRYWA_PRZOD` — grill nad NodeMCU.
- `POKRYWA_TYL` — siatka wentylacyjna nad czujnikami.

Wymiary zewnętrzne: **100 × 65 × 66 mm**.

## Mocowanie płytek (w korpusie)

- NodeMCU: 4 słupki Ø8 z insertami M3, płytka na Y = 17,5 mm.
- CCS811: 4 słupki Ø6, wkręty M3 samogwintujące.
- AHT20/BMP280: 2 słupki Ø4, wkręty M2 samogwintujące.

Słupki mają przekrój diamentu (45°), więc przy druku korpusu na bocznej
ścianie nie wymagają podpór.

## Narożniki i inserty pokryw

- W każdym narożniku korpusu są **wzmocnione słupki** (przekrój diamentu)
  z otworem **Ø4,2 × 5 mm** na insert M3.
- Po 4 inserty na komorę: przód i tył — razem **8 insertów M3**.
- Pokrywy mocowane **8× M3×8** (3 mm pokrywa + 5 mm insert).
- Śruby pokryw są krótkie i nie przechodzą przez pustkę podwójnej ścianki.

## Przepust kablowy

- **Kwadratowy tunel 20 × 20 mm** przez obie płyty i pustkę podwójnej ścianki.
- Położenie: **X = -26, Z = 16**.
- Po obu stronach **gniazdo 26 × 26 × 1,5 mm** na kwadratową uszczelkę
  (gumę lub piankę).
- To jedyne połączenie powietrzne między komorami — uszczelnij je.

## Pliki

- `Obudowa_NodeMCU_AHT_CCS811.FCStd`
- `Obudowa_NodeMCU_AHT_CCS811_korpus.step` / `.stl`
- `Obudowa_NodeMCU_AHT_CCS811_pokrywa_przod.step` / `.stl`
- `Obudowa_NodeMCU_AHT_CCS811_pokrywa_tyl.step` / `.stl`
- `Obudowa_NodeMCU_AHT_CCS811_preview.png`
- `build_sensor_enclosure.py`

## Druk

Korpus:

- drukuj **na bocznej ścianie** (np. lewej, X = -50), nie na podstawie,
- 100 mm wysokości — użyj **brima**,
- bez podpór; górna ścianka boczna mostkuje 22 mm nad komorami,
- jeśli drukarka słabo mostkuje, dodaj podpory tylko pod górną ścianką.

Pokrywy:

- drukuj **zewnętrzną stroną do stołu**,
- grill/siatka i gniazda śrub są w płytce, bez podpór.

Zalecenia: 0,2 mm, 3 obrysy, 15–20% wypełnienia.

## Montaż

1. 8× insert M3 w **narożnych słupkach korpusu** (4 przód + 4 tył).
2. 4× insert M3 w słupkach NodeMCU w korpusie.
3. Przykręć NodeMCU od strony komory (4× M3).
4. Przykręć CCS811 (4× M3 samogwintujące) i AHT20 (2× M2).
5. Przeprowadź przewody przez kwadratowy przepust 20 × 20 i załóż uszczelkę.
6. Przykręć pokrywy **8× M3×8** w inserty w narożnikach.

## Termika

- Podwójna ścianka 2,5 + 10 + 2,5 mm oddziela komory.
- NodeMCU grzeje przednią komorę i wyrzuca ciepło grillem i bocznymi otworami.
- Czujniki mają tylną komorę z siatką i bocznymi wlotami.
- AHT20 jest z dala od NodeMCU i od grzałki CCS811.
- Przepust 20 × 20 jest jedynym mostkiem powietrznym — uszczelka obowiązkowa.

## Regeneracja

```bash
freecadcmd build_sensor_enclosure.py
```
