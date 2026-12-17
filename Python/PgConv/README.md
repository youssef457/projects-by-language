# Base Conversion Desktop Application (`InterConv`)

A desktop application built with **Python 3, PyQt5, and Qt Designer** for validating numbers in bases **2, 8, 12, and 16**, persisting them in a binary file (`nombre.dat`), displaying saved entries in a table widget, and converting them to **base 10** (`Resultat.txt`).

---

## Project Structure

* **`InterConv.ui`** — Qt Designer XML layout defining the main window (`Form`), number input field (`a1`), base selector (`cb`: `2`, `8`, `12`, `16`), action buttons (`b1`, `b2`, `b3`), input table (`tw`), and conversion results list (`lw`).
* **`PgConv.py`** — Main Python application loading `InterConv.ui`, validating digits against the selected base (`verif()`), saving records via `pickle` (`Ajouter()`), displaying saved numbers (`Aff_nombre()`), and converting entries to decimal (`Convertir()` / `bqb10()`).
* **`nombre.dat`** — Binary `pickle` file storing serialized number/base records (`{"Nbr": ..., "Ba": ...}`).
* **`Resultat.txt`** — Text output file recording base-to-decimal conversion expressions.
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3** and **PyQt5**:
   ```bash
   pip install PyQt5
   ```
2. Place `InterConv.ui`, `PgConv.py`, `nombre.dat`, and `Resultat.txt` in the same directory.
3. Run the application:
   ```bash
   python PgConv.py
   ```
4. Enter a number (up to 10 characters) compatible with the chosen base (`2`, `8`, `12`, or `16`), click **Ajouter** to save it, **Afficher les nombres** to view saved entries, and **Convertir** to display and export base-10 results.
