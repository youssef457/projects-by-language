# Employee Management & Access Code Desktop Application (`employes`)

A desktop application built with **Python 3, PyQt5, and Qt Designer** for registering employee profiles (`nomp`, `statut`, `etat`) into a binary file (`employes.dat`), displaying employee records in a table widget, computing workforce breakdown statistics by role and contract type, and generating unique access codes (`CodeAc.txt`).

---

## Project Structure

* **`employes.ui`** — Qt Designer XML layout defining the main window (`Form`), employee name input (`a1`), role selector (`cb1`), contract status radio buttons (`br1`, `br2`), action buttons (`b1`, `b2`, `b1_3`, `b4`, `b5`), employee table (`tw`), and output list (`lw`).
* **`pgemp.py`** — Main Python application loading `employes.ui`, saving employee records via `pickle` (`ajout()`), displaying records (`aff()`), computing staff statistics (`stat()`), and generating access codes (`code()`, `mod1()`–`mod5()`).
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3** and **PyQt5**:
   ```bash
   pip install PyQt5
   ```
2. Place `employes.ui` and `pgemp.py` in the same directory.
3. Run the application:
   ```bash
   python pgemp.py
   ```
4. Enter an employee's full name, select a role (`statut`) and contract type (`titulaire` or `contratuel`), click **Ajouter** to save, and use **affichage des employes**, **codes acces**, or **statisques** to view records and reports.
