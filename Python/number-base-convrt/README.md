# Number Base Conversion Desktop Application (`Conversion entre les bases`)

A desktop application built with **Python 3, PyQt5, and Qt Designer** for validating and storing numbers with their numeral bases (`2`, `8`, `10`, `12`, `16`) into a binary file (`Nombre.dat`), displaying stored entries in a table widget, and converting them to base 10 with output saved to `resultat.txt`.

---

## Project Structure

* **`Inter_Conv.ui`** — Qt Designer XML layout defining the main form (`Form`), number input (`a1`), base dropdown (`cb`), action buttons (`b1`, `b2`, `b3`), entries table (`tw`), and conversion output list (`lw`).
* **`pg_ressource.py`** — Main Python application loading `Inter_Conv.ui`, validating digits against the selected base (`Ajouter()`), displaying saved numbers (`Aff_nombre()`), and converting numbers to decimal (`Convertir()`, `bqb10()`).
* **`Nombre.dat`** — Binary `pickle` file storing serialized number records (`{"nombre": ..., "base": ...}`).
* **`resultat.txt`** — Text output file recording base-10 conversion results.
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3** and **PyQt5**:
   ```bash
   pip install PyQt5
   ```
2. Place `Inter_Conv.ui`, `pg_ressource.py`, `Nombre.dat`, and `resultat.txt` in the same directory.
3. Run the application:
   ```bash
   python pg_ressource.py
   ```
4. Enter a valid number (up to 10 characters) for the chosen base, click **Ajouter** to save, click **Afficher les nombres** to view stored entries, and click **Convertir** to convert them to base 10.
