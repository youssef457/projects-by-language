# Java Swing Calculator

A desktop calculator written in Java with Swing.

## Features

- Addition, subtraction, multiplication and division, including chains like `2 + 3 + 4`
- Square root, before or after the number (`√ 9` or `9 √`)
- Percent, sign change (`+/-`) and decimal numbers
- `Error` message for division by zero or the root of a negative number

Operations are calculated from left to right, so `2 + 3 × 4` gives `20`.

## How to run

You need a Java JDK (version 11 or newer).

```bash
javac -encoding UTF-8 -d bin src/*.java
java -cp bin App
```

## What I practiced

- Building a GUI with `JFrame`, `JPanel` and `GridLayout`
- Handling button events
- Keeping track of the calculator state
