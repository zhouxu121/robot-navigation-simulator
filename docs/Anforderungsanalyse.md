# Anforderungsanalyse

**Projekt:** Entwicklung eines Simulators zur autonomen Pfadplanung mobiler Roboter

## 1. Projektziel

Ziel des Projekts ist es, die Funktionsweise des A\*-Algorithmus anhand einer zweidimensionalen Rasterkarte anschaulich darzustellen. Dabei soll nicht nur der kürzeste Pfad, sondern auch der Suchvorgang Schritt für Schritt sichtbar gemacht werden. So soll man besser verstehen können, welche Knoten untersucht werden, wie ihre Kosten berechnet werden und warum bestimmte Knoten ausgewählt werden.

Die Simulation erfolgt in einer 2D-Umgebung mit statischen Hindernissen. Reale Roboter, Sensoren, dynamische Hindernisse und physikalische Simulationen sind nicht vorgesehen.

## 2. Funktionen

### Muss-Funktionen

- Rasterkarten unterschiedlicher Größe mit Hindernissen, Start und Ziel darstellen. Start und Ziel müssen innerhalb der Karte liegen und frei sein.
- Mit A\* einen kürzesten, kollisionsfreien Pfad berechnen oder melden, dass kein Pfad existiert.
- Den Suchvorgang Schritt für Schritt anzeigen. Dabei sollen Open List, Closed List und der aktuell untersuchte Knoten erkennbar sein.
- Die Werte g(n), h(n) und f(n) anzeigen, damit die Auswahl der Knoten nachvollziehbar ist.
- Den Suchvorgang schrittweise ausführen und neu starten können.
- Den berechneten Pfad darstellen und einen virtuellen Roboter entlang dieses Pfades animieren.
- Pfadlänge, Anzahl untersuchter Knoten und Berechnungszeit anzeigen.
- Mindestens sechs vordefinierte Szenarien zur Auswahl anbieten.
- Interaktive Kartenbearbeitung: Hindernisse, Start und Ziel ändern.

### Weitere Funktionen

Die folgenden Funktionen sind als Erweiterungen geplant. Sie werden abhängig vom Projektfortschritt umgesetzt.

- Automatische Wiedergabe des Suchvorgangs mit Pause und einstellbarer Geschwindigkeit.
- Dijkstra-Algorithmus zum Vergleich mit A\* (optional, wenn alle Muss-Funktionen umgesetzt sind).

## 3. Technische Festlegungen

- Bewegung: horizontal und vertikal, keine diagonalen Bewegungen.
- Bewegungskosten: 1 pro Schritt.
- Heuristik: Manhattan-Distanz; f(n) = g(n) + h(n).
- Koordinaten: (x, y), Ursprung (0, 0) links oben.
- Python und Pygame für die Umsetzung, pytest für Tests und Git für die Versionsverwaltung.
- Kartenmodell, Pfadplanung und grafische Darstellung werden getrennt aufgebaut. Ungültige Eingaben werden kontrolliert behandelt.

## 4. Tests und Auswertung

| Testfall | Karte | Start / Ziel | Besonderheit | Erwartetes Ergebnis |
|---|---|---|---|---|
| TC-01 | 5×5 | (0,0) / (4,4) | Keine Hindernisse | Länge 8 |
| TC-02 | 5×5 | (0,2) / (4,2) | Wand bei x=2, y=0 bis 3 | Länge 8 |
| TC-03 | 5×5 | (0,0) / (4,4) | (1,0) und (0,1) blockiert | Kein Pfad |
| TC-04 | 5×5 | (2,2) / (2,2) | Start = Ziel | Länge 0 |
| TC-05 | 7×1 | (0,0) / (6,0) | Keine Hindernisse | Länge 6 |
| TC-06 | 10×10 | (0,0) / (9,9) | Keine Hindernisse | Länge 18 |
| TC-07 | 5×5 | (0,0) / (4,4) | Start blockiert | Eingabe abgelehnt |
| TC-08 | 5×5 | (5,0) / (4,4) | Start außerhalb der Karte | Eingabe abgelehnt |

Für die sechs gültigen Szenarien werden folgende Kennzahlen ausgewertet:

- **Pfadlänge:** Anzahl der Bewegungsschritte (0 bei Start = Ziel; keine gültige Pfadlänge, wenn kein Pfad existiert).
- **Untersuchte Knoten:** Anzahl der bei der Suche verarbeiteten Knoten, einschließlich des Zielknotens, wenn er zur Zielprüfung entnommen wird.
- **Berechnungszeit:** Dauer der Pfadberechnung ohne grafische Darstellung, Animation und Wartezeiten bei der schrittweisen Wiedergabe.

Die zentralen Funktionen werden mit pytest getestet. Zusätzlich wird überprüft, ob die angezeigten Suchschritte dem tatsächlichen Ablauf von A\* entsprechen und ob die Darstellung und die Roboteranimation korrekt funktionieren.
