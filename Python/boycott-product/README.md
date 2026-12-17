# Boycott Product Registry & Loss Estimation Desktop Application (`Inter_boycotts`)

A desktop application built with **Python 3, PyQt5, and Qt Designer** for registering boycotted products (`codeP`, `NomP`, `TypeP`, `Prix`) in a binary file (`ProBoycots.dat`), displaying registered items in a table widget, sorting country impact data from `Pays.txt`, and forecasting financial losses over selected boycott durations.

---

## Project Structure

* **`Inter_boycotts.ui`** — Qt Designer XML layout defining the main window (`Form`), product input fields (`l1`, `l2`, `l3`), category and country selectors (`cb1`, `cb2`), duration radio buttons (`r1`, `r2`, `r3`), action buttons (`b1`, `b2`, `b3`, `b4`, `btn5`), product table (`tw`), country list (`lw`), and loss output label (`res`).
* **`PgBoycotts.py`** — Main Python application loading `Inter_boycotts.ui`, saving validated products (`ajouter()`), populating the product table (`Aff_boycotts()`), ranking countries by descending values (`Aff_pays()`), and calculating total loss forecasts (`Perte()`).
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3** and **PyQt5**:
   ```bash
   pip install PyQt5
   ```
2. Place `Inter_boycotts.ui`, `PgBoycotts.py`, and `Pays.txt` in the same directory.
3. Run the application:
   ```bash
   python PgBoycotts.py
   ```
4. Enter a 6-digit product code, product name, category, and positive price to register items, or select a country and duration (`3 mois`, `6 mois`, `12 mois`) to forecast total losses.
