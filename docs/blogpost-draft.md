# Was bringt ein Swarm wirklich?

## Ein kleiner Northstar-Benchmark mit Neon Solo, Neon Swarm und Neon–Helium Swarm

Wir wollten eine einfache Frage prüfen. Wird ein einzelner starker Agent durch mehrere zusammenarbeitende Agents schneller oder verlässlicher?

Dafür haben wir ein fiktives Projekt mit vier eingefrorenen Aufgaben verwendet. Drei Aufgaben waren Code-Arbeit. Eine Aufgabe war ein responsiver UI-Track mit Browserprüfungen bei 1280×800 und 390×844. Jede Ausführung startete in einem frischen Worktree.

Wir verglichen drei Arme.

- **Neon Solo** mit einem einzelnen Gemini-4-Neon-Agent
- **Neon Swarm** mit einem Neon-Koordinator und Neon-Workern
- **Neon–Helium Swarm** mit einem Neon-Koordinator und Helium-Workern

Die zweite Wiederholung umfasst zwölf Läufe. Alle zwölf bestanden ihre gemeldeten sichtbaren Prüfungen.

## Das Ergebnis in einem Satz

Der einzelne Agent war bei diesen kleinen Aufgaben am schnellsten. Der heterogene Swarm war schneller als der homogene Swarm und lieferte mehr unabhängige Verifikationsarbeit. Der Zeitvorteil eines Swarms reichte in diesem Benchmark nicht aus, um den Koordinationsaufwand zu kompensieren.

## Die Messwerte

| Arm | Code-Aufgaben im Mittel | UI-Aufgabe | Alle vier Aufgaben im Mittel |
| --- | ---: | ---: | ---: |
| Neon Solo | 129 s | 313 s | 175 s |
| Neon Swarm | 237 s | 610 s | 330 s |
| Neon–Helium Swarm | 194 s | 366 s | 237 s |

Die Code-Werte mitteln Tasks 001 bis 003. Die UI-Aufgabe bleibt separat sichtbar, weil Browserprüfung und responsive Arbeit eine andere Arbeitsform darstellen.

Neon Solo war in der zweiten Wiederholung bei allen vier Aufgaben am schnellsten. Neon–Helium Swarm lag bei den Code-Aufgaben rund 18 % unter der Laufzeit des homogenen Neon Swarm. Gegenüber Solo blieb der hybride Swarm bei den Code-Aufgaben rund 51 % langsamer.

Beim UI-Track dauerte Neon Swarm 610 Sekunden. Neon Solo benötigte 313 Sekunden und Neon–Helium Swarm 366 Sekunden. Der erste Pilot hatte beim homogenen Neon-UI-Lauf noch einen Timeout. Die zweite Wiederholung zeigt deshalb vor allem ein Latenz- und Robustheitsrisiko, sobald ein Swarm eine UI-Aufgabe bearbeitet.

## Was sich zwischen den zwei Wiederholungen hält

Die absoluten Laufzeiten schwanken zwischen den Wiederholungen. Bei den drei Code-Aufgaben war Neon Swarm trotzdem in beiden Runden der langsamste abgeschlossene Arm. Solo und Neon–Helium Swarm wechselten sich bei einzelnen Aufgaben ab. Das reicht für eine vorsichtige Aussage über den Koordinationsaufwand. Es reicht nicht für einen universellen Sieger zwischen Solo und Hybrid.

Der zweite UI-Lauf des Neon Swarm wurde erfolgreich abgeschlossen, dauerte aber 610 Sekunden. Zusammen mit dem Timeout aus dem ersten Pilot ist das ein relevantes Robustheitssignal. Wir sollten es als Risiko dokumentieren und nicht als Beleg für eine generelle UI-Unterlegenheit des Modells interpretieren.

## Was der Swarm zusätzlich geleistet hat

Die Swarm-Läufe erzeugten mehr fokussierte Regressionstests und führten unabhängige Verifier-Schritte aus. Im zweiten Lauf lagen die sichtbaren Testzahlen bei den Code-Aufgaben im Mittel bei 13,7 für Neon Swarm und 12,7 für Neon–Helium Swarm. Neon Solo lag bei 10,7.

Diese Zahlen sind ein Hinweis auf mehr Verifikationsaufwand. Sie sind kein direkter Qualitätsbeweis. Die Agents schreiben unterschiedlich viele Tests, und die sichtbaren Tests ersetzen keine blinden Akzeptanztests oder eine unabhängige Qualitätsbewertung.

## Was wir aus den Daten nicht ableiten können

Wir konnten keine vollständigen Input-, Output- oder Reasoning-Token für alle Coordinator- und Worker-Läufe auslesen. Teilweise waren grobe Quota-Restwerte verfügbar. Beim UI-Lauf des Neon Swarm sank der gemeldete Restwert von 80 % auf 72 %. Beim UI-Lauf des Neon–Helium Swarm lag der beobachtete Restwert bei 79 % und sank auf 72 %.

Diese Werte sind ein zeitabhängiges, geteiltes Provider-Signal. Sie bilden keine numerischen Verbrauchseinheiten ab. Der Benchmark erlaubt deshalb Aussagen über Laufzeit und sichtbare Verifikation. Aussagen über Token-Effizienz oder Kosten wären mit diesen Daten nicht belastbar.

## Unsere vorläufige Interpretation

Ein Swarm ist in diesem Setup ein Qualitäts- und Verifikationsmuster. Er ist kein automatischer Geschwindigkeitsgewinn.

Der homogene Swarm war bei kleinen, klar abgegrenzten Aufgaben am langsamsten. Der hybride Swarm reduzierte diesen Nachteil, blieb aber hinter dem Solo-Agenten. Die wahrscheinlichste Erklärung ist Koordinationsaufwand durch Aufgabenverteilung, Rückfragen, Zusammenführung und Verifikation. Das ist eine Interpretation der beobachteten Laufzeiten. Der Benchmark misst diese einzelnen Overhead-Komponenten noch nicht separat.

Für kleine Aufgaben mit einem klaren Änderungsbereich spricht dieses Ergebnis für einen starken Solo-Agenten mit gezielter Prüfung. Für größere oder riskantere Aufgaben kann der zusätzliche Verifikationsaufwand eines Swarms trotzdem sinnvoll sein, sofern die Aufgabe genug Parallelität und genügend Fehlerkosten bietet.

## Was der nächste Benchmark braucht

Der nächste Lauf sollte drei Ergänzungen enthalten.

1. Providerseitige Tokenexporte für jeden Coordinator und Worker
2. Verdeckte Akzeptanztests, die nicht vom ausführenden Agenten eingesehen werden können
3. Eine blinde UI-Bewertung mit derselben Rubrik für alle drei Arme

Erst dann können wir die zentrale Frage beantworten, ob ein Swarm für die zusätzliche Verifikationsqualität einen messbaren Preis in Token, Quota und Laufzeit wert ist.

## Kurzfassung

Bei diesem kleinen fiktiven Benchmark war Solo am schnellsten. Neon–Helium Swarm war der bessere Swarm-Ansatz, weil er schneller als Neon Swarm war. Der beobachtete Vorteil lag bei der Verifikationsbreite, nicht bei der Durchlaufzeit. Für echte Kosten- oder Tokenaussagen fehlt noch die Provider-Telemetrie.
