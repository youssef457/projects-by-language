# Student Grades & Class Statistics Console Application (`ex2p19`)

A console application built with **Python 3** for recording student profiles and grades in a binary file (`eleves.dat`), computing class average and pass rates by gender (`stat.txt`), appending passing students, and displaying the final report.

---

## Project Structure

* **`ex2p19.py`** — Main Python script implementing student input validation (`saisie()`, `remplir()`), statistical report generation (`transfert()`), passing student listing (`ajouter()`), and console output (`afficher()`).
* **`eleves.dat`** — Binary `pickle` file storing serialized student records (`{"mat": ..., "nomp": ..., "sexe": ..., "moy": ...}`).
* **`README.md`** — Project documentation.

---

## Usage

1. Place `ex2p19.py` and `eleves.dat` in the same directory.
2. Run the script with **Python 3**:
   ```bash
   python ex2p19.py
   ```
3. Enter the number of students ($n \ge 3$) and each student's 4-digit ID (`mat`), alphabetic name (`nomp`), gender (`M` or `F`), and average grade (`0` to `20`) to generate and display `stat.txt`.
