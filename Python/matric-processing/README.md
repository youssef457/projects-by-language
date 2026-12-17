# Matrix Processing & Column Transposition Desktop Application (`ex17p46`)

A desktop application built with **Python 3, PyQt5, NumPy, and Qt Designer** for reading lines from a source text file (`sourse.txt`), populating an $n 	imes n$ character matrix into a table widget, sorting matrix rows, and transposing columns into `MatColon.txt`.

---

## Project Structure

* **`ex17p46.ui`** — Qt Designer XML layout defining the main window (`Form`), dimension input (`a1`), action buttons (`b1`–`b4`), matrix tables (`tw1`, `tw2`), and file preview list widgets (`lw1`, `lw2`).
* **`ex17p46.py`** — Main Python application loading `ex17p46.ui`, displaying source file contents (`affiche()`), building the $n 	imes n$ matrix (`matrice()`), sorting matrix entries (`trie()`), and exporting column strings to `MatColon.txt` (`transfert()`).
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
4. Enter the matrix size $n$ ($3 \le n \le 15$) and use the interface buttons to build the matrix, sort rows, preview `sourse.txt`, and export columns to `MatColon.txt`.
