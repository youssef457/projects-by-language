# Complex Number Factorial Filter Console Application (`ex8p21`)

A console application built with **Python 3** for reading space-separated integer pairs $(a, b)$ from a source text file (`source.txt`), filtering pairs that satisfy $(a! \cdot b!) mod (a + b) \in \{a, b\}$, formatting qualifying pairs as complex expressions (`a+i*b`) into `Resultat.txt`, and printing the output in the console.

---

## Project Structure

* **`ex8p21.py`** — Main Python script implementing recursive factorial calculation (`fact()`), pair filtering and file output (`generer()`), and console display (`affiche()`).
* **`source.txt`** — Input text file containing space-separated integer pairs $(a, b)$.
* **`Resultat.txt`** — Output text file listing qualifying pairs formatted as `a+i*b`.
* **`README.md`** — Project documentation.

---

## Usage

1. Place `ex8p21.py`, `source.txt`, and `Resultat.txt` in the same directory.
2. Run the script with **Python 3**:
   ```bash
   python ex8p21.py
   ```
3. Inspect `Resultat.txt` or the console output to view the filtered complex number expressions.
