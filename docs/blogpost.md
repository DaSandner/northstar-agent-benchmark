# Was bringt ein Swarm wirklich?

## Ein kontrollierter Vergleich von Neon Solo, Neon Swarm und Neon–Helium Swarm

Swarms versprechen mehr Parallelität, mehr Prüfung und bessere Ergebnisse. Das klingt plausibel. Bei kleinen Aufgaben kann die Koordination aber mehr Zeit kosten, als sie spart.

Wir haben diese Spannung in einem kleinen, fiktiven Benchmark untersucht. Die Frage war nicht, welcher Ansatz allgemein das beste Modell ist. Wir wollten messen, wie sich drei Ausführungsstrategien unter denselben Aufgabenbedingungen verhalten.

## Das Ergebnis vorweg

**Neon Solo war in dieser Wiederholung am schnellsten. Neon–Helium Swarm war der schnellere Swarm. Der zusätzliche Swarm-Aufwand zeigte sich als mehr Verifikationsarbeit, aber noch nicht als nachgewiesener Qualitätsgewinn.**

Das Ergebnis beschreibt diesen Benchmark. Es ist keine allgemeine Rangliste für Agentensysteme.

## Versuchsaufbau

Wir verwendeten ein fiktives Projekt namens Northstar mit vier eingefrorenen Aufgaben.

- Drei Aufgaben deckten Code-Arbeit ab
- Eine Aufgabe bildete einen responsiven UI-Track ab
- Jede Ausführung startete in einem frischen Worktree
- Die UI-Aufgabe wurde bei 1280×800 und 390×844 geprüft
- Die zweite Wiederholung umfasste zwölf Läufe

Verglichen wurden drei Arme.

- **Neon Solo** mit einem einzelnen Gemini-4-Neon-Agenten
- **Neon Swarm** mit einem Neon-Koordinator und Neon-Workern
- **Neon–Helium Swarm** mit einem Neon-Koordinator und Helium-Workern

Alle zwölf Läufe bestanden ihre gemeldeten sichtbaren Prüfungen. Die Kandidaten blieben in ihren isolierten Worktrees. Die sichtbaren Testzahlen stammen aus den jeweiligen Läufen und sind deshalb kein einheitlicher Qualitätsscore.

## Die Laufzeiten

| Arm | Code-Aufgaben im Mittel | UI-Aufgabe | Alle vier Aufgaben im Mittel |
| --- | ---: | ---: | ---: |
| Neon Solo | 129 s | 313 s | 175 s |
| Neon Swarm | 237 s | 610 s | 330 s |
| Neon–Helium Swarm | 194 s | 366 s | 237 s |

Die Code-Werte mitteln die drei Code-Aufgaben. Der UI-Track bleibt separat sichtbar, weil Browserprüfung und responsive Arbeit eine andere Arbeitsform darstellen.

Neon Solo war in der zweiten Wiederholung bei allen vier Aufgaben am schnellsten. Neon–Helium Swarm lag bei den Code-Aufgaben rund 18 Prozent unter der Laufzeit des homogenen Neon Swarm. Gegenüber Solo blieb der hybride Swarm bei den Code-Aufgaben rund 51 Prozent langsamer.

Beim UI-Track dauerte Neon Swarm 610 Sekunden. Neon Solo benötigte 313 Sekunden und Neon–Helium Swarm 366 Sekunden. Im ersten Pilot hatte der homogene Neon-UI-Lauf noch einen Timeout. Die beiden Beobachtungen zusammen ergeben ein klares Latenz- und Robustheitssignal.

## Was sich über zwei Wiederholungen hält

Die absoluten Laufzeiten schwanken. Bei den drei Code-Aufgaben war Neon Swarm in beiden Runden der langsamste abgeschlossene Arm. Solo und Neon–Helium Swarm wechselten sich bei einzelnen Aufgaben ab. Das stützt eine vorsichtige Aussage über Koordinationsaufwand. Es bestimmt keinen universellen Sieger zwischen Solo und Hybrid.

Der zweite Neon-Swarm-UI-Lauf wurde erfolgreich abgeschlossen, blieb aber mit 610 Sekunden sehr lang. Das erste UI-Timeout und diese Laufzeit sollten als Betriebsrisiko dokumentiert werden. Sie belegen keine generelle UI-Unterlegenheit des Modells.

## Was der Swarm zusätzlich getan hat

Die Swarm-Läufe erzeugten mehr fokussierte Regressionstests und führten unabhängige Verifier-Schritte aus. Bei den drei Code-Aufgaben lagen die sichtbaren Testzahlen in der zweiten Wiederholung im Mittel bei 13,7 für Neon Swarm und 12,7 für Neon–Helium Swarm. Neon Solo lag bei 10,7.

Das ist ein Hinweis auf mehr Verifikationsaufwand. Es ist kein direkter Qualitätsbeweis. Die Agenten schreiben unterschiedlich viele Tests. Sichtbare Tests ersetzen außerdem keine verdeckten Akzeptanztests und keine unabhängige Bewertung.

## Was wir noch nicht messen konnten

Vollständige Input-, Output- und Reasoning-Token waren für die Coordinator- und Worker-Läufe nicht verfügbar. Teilweise waren grobe Quota-Restwerte sichtbar.

- Neon Swarm UI meldete 80 Prozent zu Beginn und 72 Prozent am Ende
- Neon–Helium Swarm UI meldete 79 Prozent zu Beginn und 72 Prozent am Ende

Diese Werte sind ein zeitabhängiges, geteiltes Provider-Signal. Sie bilden keine numerischen Verbrauchseinheiten ab. Der Benchmark erlaubt deshalb Aussagen über Laufzeit und sichtbare Verifikation. Aussagen über Token-Effizienz oder Kosten wären mit diesen Daten nicht belastbar.

## Unsere Interpretation

Ein Swarm war in diesem Setup ein Verifikationsmuster mit zusätzlichem Zeitaufwand. Er war kein automatischer Geschwindigkeitsgewinn.

Der homogene Swarm war bei kleinen, klar abgegrenzten Aufgaben am langsamsten. Der hybride Swarm reduzierte diesen Nachteil, blieb aber hinter dem Solo-Agenten. Die naheliegende Erklärung ist Koordinationsaufwand durch Aufgabenverteilung, Rückfragen, Zusammenführung und Verifikation. Der Benchmark misst diese Overhead-Komponenten noch nicht separat.

Für kleine Aufgaben mit einem klaren Änderungsbereich spricht dieses Ergebnis für einen starken Solo-Agenten mit gezielter Prüfung. Für größere oder riskantere Aufgaben kann der zusätzliche Verifikationsaufwand eines Swarms sinnvoll sein, wenn die Aufgabe genug Parallelität und genügend Fehlerkosten bietet.

## Was der nächste Benchmark braucht

Der nächste Lauf sollte drei Ergänzungen enthalten.

1. Providerseitige Tokenexporte für jeden Coordinator und Worker
2. Verdeckte Akzeptanztests, die der ausführende Agent nicht einsehen kann
3. Eine blinde UI-Bewertung mit derselben Rubrik für alle drei Arme

Erst dann lässt sich beurteilen, ob die zusätzliche Verifikationsarbeit eines Swarms ihren Preis in Token, Quota und Laufzeit rechtfertigt.

## Fazit

Für diesen kleinen fiktiven Benchmark lautet die vorläufige Zusammenfassung:

- **Solo war am schnellsten.**
- **Neon–Helium war der bessere Swarm-Ansatz.**
- **Der sichtbare Swarm-Vorteil lag bei der Verifikationsbreite, nicht bei der Durchlaufzeit.**
- **Token- und Kostenaussagen brauchen bessere Provider-Telemetrie.**

Der nächste sinnvolle Schritt ist deshalb kein größerer Claim. Es ist eine Messrunde mit vollständiger Telemetrie, verdeckten Tests und einer blinden UI-Bewertung.

---

*Methodik und Rohdaten stehen im [Northstar-Repository](https://github.com/DaSandner/northstar-agent-benchmark).*
