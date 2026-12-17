# High School Student Management & Ranking Desktop Application (`Lycee Ibn Rachik`)

A desktop application built with **Python 3, PyQt5, NumPy, and Qt Designer** for registering student records (`id`, `nomp`, `moy`, `genre`, `ville`) into a binary file (`eleve.dat`), displaying records in a table widget, filtering admitted students, ranking students by average grade, and computing class statistics.

---

## Project Structure

* **`interface.ui`** — Qt Designer XML layout defining the main window (`Form`), student input fields (`a1`, `a2`, `a3`), gender checkboxes (`r1`, `r2`), city dropdown (`cb`), action buttons (`b1`–`b7`), student table (`tw`), and output list (`lw`).
* **`Interface.py`** — Main Python application loading `interface.ui`, initializing and appending student records (`cree()`, `ajouter()`), displaying records (`affiche()`), listing passing students (`admis()`), ranking by average (`classement()`), and computing class statistics (`statistiques()`).
* **`eleve.dat`** — Binary `pickle` file storing serialized student records (`{"id": ..., "nomp": ..., "moy": ..., "genre": ..., "ville": ...}`).
* **`phrases.txt`** — Backup copy of the Python source script.
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3**, **PyQt5**, and **NumPy**:
   ```bash
   pip install PyQt5 numpy
   ```
2. Place `interface.ui`, `Interface.py`, `eleve.dat`, and `phrases.txt` in the same directory.
3. Run the application:
   ```bash
   python Interface.py
   ```
4. Click **Creation fichier eleves.dat** to initialize `eleve.dat` if needed, enter a 4-digit student ID, full name, gender, city, and grade (`0`–`20`), click **Ajouter**, and use the table and list buttons to display, rank, or analyze student results.
