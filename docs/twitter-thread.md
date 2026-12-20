# Twitter-Thread

**1/7**
Was bringt ein Swarm wirklich?

Wir haben drei Ausführungsstrategien in einem kleinen, fiktiven Northstar-Benchmark verglichen:

• Neon Solo
• Neon Swarm
• Neon–Helium Swarm

Vier Aufgaben, frische Worktrees, zwei Code-Tracks plus UI.

**2/7**
Das Ergebnis der zweiten Wiederholung ist klar:

Neon Solo war am schnellsten.

Durchschnittliche Laufzeit über vier Aufgaben:

• Solo: 175 s
• Neon Swarm: 330 s
• Neon–Helium Swarm: 237 s

**3/7**
Bei den drei Code-Aufgaben lag Neon–Helium Swarm rund 18 % unter Neon Swarm.

Trotzdem blieb der hybride Swarm rund 51 % langsamer als Solo.

Der beste Swarm war also schneller als der homogene Swarm, aber kein Geschwindigkeitsgewinn gegenüber einem starken Einzelagenten.

**4/7**
Der Unterschied war bei UI-Arbeit besonders sichtbar:

• Solo: 313 s
• Neon Swarm: 610 s
• Neon–Helium Swarm: 366 s

Im ersten Pilot hatte Neon Swarm beim UI sogar einen Timeout.

Das ist ein Latenz- und Robustheitssignal.

**5/7**
Swarms erzeugten mehr fokussierte Regressionstests und unabhängige Verifier-Schritte.

Das spricht für mehr Verifikationsaufwand.

Es beweist keinen Qualitätsgewinn, weil die Agenten unterschiedlich viele sichtbare Tests schreiben und uns noch verdeckte Akzeptanztests fehlen.

**6/7**
Was wir noch nicht sauber messen konnten:

• vollständige Input- und Output-Token
• Reasoning-Token
• numerische Quota-Einheiten

Quota war nur als grober, geteilter Restwert sichtbar.

Deshalb veröffentlichen wir keine Token- oder Kostenbehauptung.

**7/7**
Fazit:

Solo ist am schnellsten.
Neon–Helium ist der stärkere Swarm.
Der Vorteil liegt bisher bei der Verifikationsbreite.

Nächster Schritt: verdeckte Tests, blinde UI-Bewertung, vollständige Telemetrie.

https://github.com/DaSandner/northstar-agent-benchmark
