# Brazilian Numbers & Digit Succession Desktop Application (`Les nombres brésiliens`)

A desktop application built with **Python 3, PyQt5, NumPy, and Qt Designer** for storing positive integers in `Nombres.txt`, testing whether each number is a Brazilian number (a number with identical digits in at least one base $b \ge 2$) and saving matching representations to `F_Brésilien.dat`, and detecting consecutive number pairs forming a digit succession.

---

## Project Structure

* **`Inter_Brésilien.ui`** — Qt Designer XML layout defining the main form (`Form`), number input (`a1`), action buttons (`b1`–`b4`), preview list (`lw`), and Brazilian number representation table (`tw`).
* **`Pg_Morse.py`** — Main Python application loading `Inter_Brésilien.ui`, saving numbers (`Ajout()`), displaying saved numbers (`AfficheNbr()`), converting across bases and detecting Brazilian numbers (`genre()`, `b10bq()`, `verif_br()`), and checking consecutive digit successions (`AfficheSuc()`, `parfaite()`).
* **`pg_ressource_2.py`** — Starter resource script initializing and connecting `Inter_Brésilien.ui`.
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3**, **PyQt5**, and **NumPy**:
   ```bash
   pip install PyQt5 numpy
   ```
2. Place `Inter_Brésilien.ui` and `Pg_Morse.py` in the same directory.
3. Run the application:
   ```bash
   python Pg_Morse.py
   ```
4. Enter an integer into the input field, click **Ajouter** to save to `Nombres.txt`, and use **Afficher les nombres**, **Nombres brésiliens**, or **Couples Succession** to inspect the results.
