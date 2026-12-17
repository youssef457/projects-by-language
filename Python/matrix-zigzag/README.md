# Square Matrix Row Pattern Analyzer Desktop Application (`matrice` / `ZigZag`)

A desktop application built with **Python 3, PyQt5, NumPy, and Qt Designer** for generating an $n \times n$ square matrix ($2 < n < 10$) populated with random integers in $[0, 100]$, displaying the matrix in a table widget, identifying strictly increasing (`croissant`), strictly decreasing (`décroissant`), or alternating (`ZigZag`) rows, saving the matching row indices to text files (`croissant.txt`, `decroissant.txt`, `Zigzag.txt`), and displaying them in a list widget.

---

## Project Structure

* **`matrice.ui`** — Qt Designer XML layout defining the main form (`Form`), matrix dimension input (`a1`), pattern radio buttons (`r1`, `r2`, `r3`), action buttons (`b1` for filling/analyzing, `b2` for displaying results), matrix table (`tw`), and output list (`lw`).
* **`ZigZag.py`** — Main Python application loading `matrice.ui`, generating the random square matrix and exporting matching row indices (`Remplir()`), and loading saved results into the list widget (`affiche()`).
* **`prototype_5.py`** — Identical backup copy of `ZigZag.py`.
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3**, **PyQt5**, and **NumPy**:
   ```bash
   pip install PyQt5 numpy
   ```
2. Place `matrice.ui` and `ZigZag.py` in the same directory.
3. Run the application:
   ```bash
   python ZigZag.py
   ```
4. Enter a matrix size $n$ between `3` and `9`, select a row pattern (`r1`, `r2`, or `r3`), click **Remplir** to generate and analyze the matrix, and click **Afficher** to view the matching rows.
