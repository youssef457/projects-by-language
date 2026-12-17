# Text File Word Replacement & Line Swapping Desktop Application (`ex3p27`)

A desktop application built with **Python 3, PyQt5, NumPy, and Qt Designer** for previewing sentences from a text file (`phrases.txt`), replacing occurrences of a target word (`mot1` with `mot2`), and reordering lines by swapping positions `p` and `q`.

---

## Project Structure

* **`ex3p27.ui`** — Qt Designer XML layout defining the main window (`Form`), word replacement inputs (`a1`, `a2`), line position inputs (`a3`, `a4`), action buttons (`b1`, `b2`, `b3`), and list display widgets (`lw1`, `lw2`, `lw3`).
* **`ex3p27.py`** — Main Python application loading `ex3p27.ui`, displaying original file contents (`affiche()`), validating alphabetic input and replacing words (`alpha()`, `remplacer()`), and swapping lines in `phrases.txt` (`taille()`, `deplacer()`).
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3**, **PyQt5**, and **NumPy**:
   ```bash
   pip install PyQt5 numpy
   ```
2. Place `ex3p27.ui`, `ex3p27.py`, and `phrases.txt` in the same directory.
3. Run the application:
   ```bash
   python ex3p27.py
   ```
4. Click **before edit** to view `phrases.txt`, enter `mot1` and `mot2` and click **after edit** to replace words, or enter line indices `p` and `q` and click **after deplacer** to reorder lines.
