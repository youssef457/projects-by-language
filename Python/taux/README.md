# String Similarity Rate Calculator (`ex6serie.3`)

A console application built with **Python 3** for reading pairs of space-separated strings from a source text file (`source.txt`), calculating their positional character similarity rate (`DR` in percentage), and writing the results to an output text file (`ResDR.txt`).

---

## Project Structure

* **`ex6serie.3.py`** — Main Python script implementing positional match percentage calculation (`calcul()`) and file-to-file batch processing (`transfert()`).
* **`source.txt`** — Input text file containing pairs of equal-length strings separated by a space.
* **`ResDR.txt`** — Output text file containing each pair along with its calculated similarity percentage (`DR`).
* **`README.md`** — Project documentation.

---

## Usage

1. Place `ex6serie.3.py`, `source.txt`, and `ResDR.txt` in the same directory.
2. Run the script with **Python 3**:
   ```bash
   python ex6serie.3.py
   ```
3. Inspect `ResDR.txt` to view the similarity rate (`DR`) computed for each pair from `source.txt`.
