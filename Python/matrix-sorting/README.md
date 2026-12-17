# Matrix Row Sorting & Column Transposition Desktop Application (`ex17p46`)

A desktop application built with **Python 3, PyQt5, NumPy, and Qt Designer** (`Exercice 17, Page 46`) for reading character/digit lines from `sourse.txt`, constructing an $n \times n$ matrix ($3 \le n \le 15$) with zero-padding or truncation, displaying the raw and row-sorted matrices across two table widgets (`tw1`, `tw2`), and exporting column-wise strings into `MatColon.txt` for preview in a list widget (`lw2`).

---

## Project Structure

* **`ex17p46.ui`** — Qt Designer XML layout defining the main form (`Form`), dimension input (`a1`), action buttons (`b1`–`b4`), raw and sorted matrix tables (`tw1`, `tw2`), and source/column output list widgets (`lw1`, `lw2`).
* **`ex17p46.py`** — Main Python application loading `ex17p46.ui` and implementing `affiche()`, `matrice()`, `trie()`, and `transfert()`.
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3**, **PyQt5**, and **NumPy**:
   ```bash
   pip install PyQt5 numpy
   ```
2. Place `ex17p46.ui`, `ex17p46.py`, and `sourse.txt` in the same directory.
3. Run the application:
   ```bash
   python ex17p46.py
   ```
4. Enter a matrix dimension $n$ ($3 \le n \le 15$) in `a1` and use the buttons (`b1`–`b4`) to populate the matrix, sort rows, display `sourse.txt`, and export columns to `MatColon.txt`.
