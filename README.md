# NFC-SW – Leistungsplatine für das FrSky Remote NFC Panel

Nachbau der nicht mehr lieferbaren Leistungsplatine aus dem Set **FrSky NFC Wireless Power Switch**.
Zusammen mit dem weiterhin erhältlichen **FrSky Remote NFC Panel** lässt sich die RC-Anlage eines Modells
per NFC-Schlüssel oder per Schalter am ETHOS-Sender ein- und ausschalten, ohne den Akku abzustecken.
Ein großer FrSky-Empfänger oder eine Power Switch im Modell ist dafür nicht nötig; die Platine funktioniert mit jedem Empfänger.

![Aufgebaute Platine mit FrSky Remote NFC Panel](docs/aufbau.jpg)

*Aufgebaute Platine mit angeschlossenem Remote NFC Panel: Ausgang eingeschaltet (grüne LED).*

---

## Funktion

Das Remote NFC Panel hat einen eigenen Funkempfänger und gibt seinen Schaltzustand auf dem Pin **SW** aus:

| SW | Bedeutung |
|---|---|
| 3,3 V | Ausgang EIN |
| 0 V | Ausgang AUS |

Das Panel arbeitet **nur**, wenn an SW eine Gegenstelle mit Pull-up auf 3,3 V hängt; ohne Pull-up bleibt es nach dem Start inaktiv.
Diese Platine stellt genau das bereit und schaltet mit dem SW-Signal die Versorgung der RC-Anlage.

```
BEC / 2S-Akku ──► [ NFC-SW ] ──► Empfänger + Servos
                      ▲
          JST-SH ─────┘
   FrSky Remote NFC Panel  ◄── NFC-Schlüssel / ETHOS-Sender
```

## Schaltung

![Schaltplan](docs/schaltplan.png)

**Leistungspfad:** Der High-Side-Controller **LM74502** steuert zwei N-Kanal-MOSFETs **AON7400A**, die mit gemeinsamer Source
gegeneinander geschaltet sind („back-to-back“). Die Ladungspumpe des LM74502 erzeugt rund 12 V Gate-Spannung, die MOSFETs sind
damit voll durchgeschaltet. Durch die Back-to-back-Anordnung sperrt der Schalter in beide Richtungen; das ergibt einen
verlustarmen **Verpolschutz**. Der langsame Gate-Anstieg wirkt als Sanftanlauf für Kondensatoren in Empfänger und Servos.

**Ansteuerung:** Das SW-Signal des Panels geht direkt auf den EN-Eingang des LM74502 (Schwelle ca. 1,24 V).
R1 (100 kΩ) zieht SW auf 3,3 V, C7 (1 nF) filtert Störungen.

**Panel-Versorgung:** Das Panel bekommt die Eingangsspannung über die Schottky-Diode D1 (Verpolschutz).
Der LDO **HT7533-1** (U2) erzeugt die 3,3 V für den Pull-up (Eigenverbrauch ca. 2,5 µA).

**Überspannungsabschaltung:** Der Teiler R3/R4 am OV-Eingang schaltet bei ca. 10 V ab, z. B. bei einem versehentlich angesteckten 3S-Akku.

**Weitere Details:** Der Impuls S wird von Eingang zu Ausgang direkt durchverbunden, Minus ist durchgehend.
Die grüne LED zeigt an, dass der Ausgang eingeschaltet ist.

## Eckdaten

| Parameter | Wert |
|---|---|
| Eingangsspannung | 5–8,4 V (BEC 5–5,5 V oder 2S LiPo/LiFe) |
| Überspannungsabschaltung | ca. 10 V (Wiedereinschalten ca. 9,2 V) |
| Strom | ca. 5 A dauernd, 7 A Spitze (Grenze: Servostecker und Leiterbahn; MOSFETs je 15 A dauernd / 100 A Puls) |
| Durchlasswiderstand | max. ca. 15 mΩ (2 × AON7400A in Reihe) |
| Verpolschutz | ja, Leistungspfad und Panel |
| Ruhestrom | max. 10 mA |
| Verhalten bei abgerissenem SW-Kabel | Ausgang bleibt EIN |
| Abmessungen | 38 × 17 mm, 2 Lagen, 1,6 mm |

> Ruhestrom max. 10 mA. Akku nach dem Flugtag entfernen.

## Anschlüsse

![Platine](docs/vorschau.png)


**Eingang J1 und Ausgang J2:** Lötaugen im Raster 2,54 mm für Servostecker bzw. direkt angelötete Kabel.
Belegung von oben gesehen, an beiden Seiten gleich:

| Lötauge | Signal |
|---|---|
| oben | – (Masse) |
| Mitte | + |
| unten | S (Impuls, durchverbunden) |

Das eckige Lötauge markiert nur Pin 1 des Stecker-Footprints (Eingang: S, Ausgang: –) und hat keine elektrische Bedeutung.

**Panel J3:** JST-SH, 1,0 mm, 3-polig (SM03B-SRSS-TB)

| Kabel | Signal |
|---|---|
| rot | + (VCC/BAT des Panels) |
| schwarz | GND |
| gelb | SW |

S.Port und AGN des Panels werden nicht benötigt.

## Fertigung (JLCPCB)

| Datei | Inhalt |
|---|---|
| `fertigung/NFC-SW_Gerber.zip` | Gerber- und Bohrdaten |
| `fertigung/NFC-SW_BOM.csv` | Stückliste mit LCSC-Teilenummern |
| `fertigung/NFC-SW_CPL.csv` | Bestückungsplan (nur SMD, Oberseite) |

Die Stiftleisten J1/J2 sind nicht in der Stückliste; Kabel werden direkt eingelötet.
Bei der Bestellung „Confirm Parts Placement“ wählen; die Drehwinkel stammen aus KiCad und können je nach Gehäuse von JLC abweichen.

### Stückliste

| Ref | Bauteil | LCSC |
|---|---|---|
| U1 | LM74502DDFR, TSOT-23-8 | C3236215 |
| Q1, Q2 | AON7400A, N-MOSFET 30 V, DFN 3×3 | C85734 |
| U2 | HT7533-1, LDO 3,3 V, SOT-89 | C14289 |
| D1 | B5819W, Schottky, SOD-123 | C8598 |
| LED1 | KT-0603G, grün, 0603 | C12624 |
| R1 | 100 kΩ (Pull-up SW) | C25803 |
| R3 / R4 | 330 kΩ / 47 kΩ (OV-Teiler) | C23137 / C25819 |
| R5 | 3,3 kΩ (LED) | C22978 |
| C1, C4 | 10 µF 25 V, 0805 | C15850 |
| C2 | 100 nF | C14663 |
| C3 | 220 nF (VCAP) | C21120 |
| C5, C6 | 1 µF | C15849 |
| C7 | 1 nF | C21122 |
| J3 | JST SM03B-SRSS-TB | C160403 |

## Inbetriebnahme

1. Zuerst ohne RC-Anlage an ein Labornetzteil mit Strombegrenzung (z. B. 7,4 V, 100 mA) anschließen.
2. Panel anstecken, an den Sender binden und den Remote-Schalter in ETHOS einrichten.
3. Per Sender bzw. NFC-Schlüssel schalten: Ausgangsspannung und LED prüfen.
4. Gegentest: SW-Kabel abziehen, der Ausgang muss eingeschaltet bleiben.
5. Erst danach Empfänger und Servos anschließen.

## Repository

```
README.md
LICENSE
docs/        Schaltplan (PNG/PDF), Platinenvorschau
fertigung/   Gerber, BOM, CPL für JLCPCB
kicad/       KiCad-7-Platine und Generator-Skripte
```

## Hinweise

- Inoffizielles Projekt, nicht mit FrSky verbunden. Nutzung auf eigene Gefahr; vor dem ersten Flug gründlich testen.

## Lizenz

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.de): Nachbauen, verändern und weitergeben ist erlaubt,
mit Namensnennung und **nur für nicht kommerzielle Zwecke**. Details siehe [LICENSE](LICENSE).
