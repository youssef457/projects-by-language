# Cosmetic Product EAN-13 Barcode Authentication Desktop Application (`Interface_EAN13`)

A desktop application built with **Python 3, PyQt5, NumPy, and Qt Designer** for registering cosmetic products (`nom`, 13-digit EAN-13 `code`, `origine`, `type`) in a binary file (`produit.dat`), sorting products by country prefix, verifying EAN-13 check digits to identify authentic items, and exporting counterfeit/imitation items to `Imitation.txt`.

---

## Project Structure

* **`Interface_EAN13.ui`** — Qt Designer XML layout defining the main window (`MainWindow`), product name and barcode inputs (`a1`, `a2`), origin radio buttons (`r1`, `r2`), category dropdown (`cb`), action buttons (`b1`–`b6`), product table (`tw`), and filtered results list (`lw`).
* **`pg-EAN13.py`** — Main Python application loading `Interface_EAN13.ui`, validating and storing product records (`play()`), displaying products (`affiche()`), sorting by 2-digit country code (`classement_pays()`), and validating EAN-13 check digits (`auth()`, `authentique()`, `Imitation()`).
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3**, **PyQt5**, and **NumPy**:
   ```bash
   pip install PyQt5 numpy
   ```
2. Place `Interface_EAN13.ui` and `pg-EAN13.py` in the same directory.
3. Run the application:
   ```bash
   python pg-EAN13.py
   ```
4. Enter a product name, 13-digit EAN-13 barcode, origin (`local` or `importe`), and product category, then click **Ajouter** to save and use the table/list actions to sort or verify product authenticity.
