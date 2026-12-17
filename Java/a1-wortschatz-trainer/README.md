A1-Wortschatztrainer

Ein Vokabelquiz für die Konsole zum Deutschlernen auf A1-Niveau, geschrieben in Java.

Funktionen
- Zufällige deutsche Wörter: Umfasst Begrüßungen, Verben, Nomen und Fragewörter.
- Individuelle Rundenlänge: Du wählst selbst, wie viele Wörter abgefragt werden.
- Keine Wiederholungen: Abgefragte Wörter wiederholen sich innerhalb einer Runde nicht.
- Flexible Antworten: Mehrere richtige Übersetzungen werden akzeptiert (z. B. „Bitte“ = „please“ oder „you're welcome“).
- Fehlertoleranz & Live-Punktestand: Groß- und Kleinschreibung spielt bei den Antworten keine Rolle, und der aktuelle Punktestand wird nach jedem Wort angezeigt.

Projektstruktur
Datei                   | Zweck
VocabularyTrainer.java  | Hauptprogramm, Quiz-Schleife und Eingabeprüfung
Word.java               | Repräsentiert ein deutsches Wort mit seinen akzeptierten Übersetzungen
WordList.java           | Enthält den gesamten A1-Wortschatz

Ausführen
Voraussetzung: Java 11 oder neuer.

javac *.java
java VocabularyTrainer

Beispiel
Die Ausgaben des Programms sind auf Englisch:

Enter your name: Sam
How many words do you want to be quizzed on? (1-52): 3
What is "der Apfel" in English? apple
Correct! Your score is now 1.

Ideen für die Zukunft
- Wörter dynamisch aus einer CSV-Datei laden
- Unit-Tests mit JUnit hinzufügen
- Eine grafische Oberfläche (GUI) ergänzen

Autor
Youssef Mtiri
