# Square Root Approximation Desktop Application (`Interface_Racine`)

A desktop application built with **Python 3, PyQt5, and Qt Designer** for computing approximate square roots of numbers in $[2, 200]$, storing records in a binary file (`Approchee.dat`), and displaying the stored results in a table widget.

---

## Project Structure

* **`Interface_Racine.ui`** — Qt Designer XML layout defining the main window (`Form`), input field (`a1`), action buttons (`b1` for adding values, `b2` for displaying records), and two-column `QTableWidget` (`tw`: `Nombre` and `Racine carrée`).
* **`Racine.py`** — Main Python application loading `Interface_Racine.ui`, validating user input (`ajout()`), computing square root approximations (`apres()`), persisting records via `pickle` (`Approchee.dat`), and populating the table (`Afficher()`).
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3** and **PyQt5**:
   ```bash
   pip install PyQt5
   ```
2. Place `Interface_Racine.ui` and `Racine.py` in the same directory.
3. Run the application:
   ```bash
   python Racine.py
   ```
4. Enter a value $x \in [2, 200]$, click **Ajouter** to save the value and its square root approximation to `Approchee.dat`, and click **Afficher Racines** to display all saved entries.
