# Product Backlog

**Projekt:** Entwicklung eines Simulators zur autonomen Pfadplanung mobiler Roboter  
**Modul:** IIM-211-01 – Software-Projekt  
**Version:** 1.0  
**Stand:** 18.12.2026

## Backlog

| ID | Backlog Item | Priorität | Status |
|---|---|---|---|
| PB-01 | Rasterkartenmodell mit Hindernissen, Start und Ziel sowie Eingabevalidierung | Muss | Erledigt |
| PB-02 | A\*-Pfadplanung: kürzesten kollisionsfreien Pfad berechnen oder melden, dass kein Pfad existiert | Muss | Erledigt |
| PB-03 | Auswahl von mindestens sechs vordefinierten Szenarien | Muss | Erledigt |
| PB-04 | Statische Karten- und Pfadvisualisierung | Muss | Erledigt |
| PB-05 | Anzeige von Pfadlänge, Anzahl untersuchter Knoten und Berechnungszeit | Muss | Erledigt |
| PB-06 | Schrittweise A\*-Suche mit Bereitstellung des aktuellen Suchzustands | Muss | Offen |
| PB-07 | Visualisierung der Open List, Closed List und des aktuell untersuchten Knotens | Muss | Offen |
| PB-08 | Anzeige der g(n)-, h(n)- und f(n)-Werte | Muss | Offen |
| PB-09 | Benutzersteuerung zur schrittweisen Ausführung und zum Neustart des Suchvorgangs | Muss | Offen |
| PB-10 | Animation eines virtuellen Roboters entlang des berechneten Pfades | Muss | Offen |
| PB-11 | Interaktive Kartenbearbeitung: Hindernisse, Start und Ziel ändern | Muss | Offen |
| PB-12 | Systemintegration, Systemtests (TC-01 bis TC-08) und Evaluation der sechs gültigen Szenarien | Muss | Offen |
| PB-13 | Fertigstellung der Projektdokumentation und Präsentation | Muss | Offen |
| PB-14 | Automatische Wiedergabe des Suchvorgangs mit Pause und einstellbarer Geschwindigkeit | Kann | Offen |
| PB-15 | Dijkstra-Algorithmus zum Vergleich mit A\* | Kann | Offen |

## Hinweise

- **Priorität:** Muss = verpflichtend; Kann = optionale Erweiterung, abhängig vom Projektfortschritt. Dijkstra wird erst nach Umsetzung aller Muss-Funktionen berücksichtigt.
- **Status:** Offen = noch nicht abgeschlossen; In Bearbeitung = in Umsetzung; Erledigt = auf dem aktuellen Entwicklungsstand implementiert und getestet. Die abschließende Systemprüfung steht noch aus.
- Der Status basiert auf dem bisher dokumentierten Entwicklungsstand. Das Product Backlog wird im Laufe des Projekts bei Bedarf aktualisiert und über Git versioniert.
