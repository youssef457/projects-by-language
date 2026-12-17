# Lucky Draw Client Manager (`Jeux de chance` / Opération Blanche 03)

A desktop application built with **Python 3, PyQt5, and Qt Designer** for registering client records (`Identifiant`, `Numéro de téléphone`, `Genre`, `Ville`, `Etat`) into a binary file (`Clients.dat`), displaying registered clients in a table widget, previewing lucky digits from `Chance.txt`, and identifying winning clients whose phone number digital root (`CC`) matches an entry in `Chance.txt`.

---

## Project Structure

* **`Interface_Prototype.ui`** — Qt Designer XML layout defining the main form (`Form`), client input fields (`a1`, `a2`, `r1`, `r2`, `cb`, `etat`), action buttons (`b1`–`b4`), client table (`tw`), and output list widgets (`lw1`, `lw2`).
* **`Prototype.py`** — Main Python application loading `Interface_Prototype.ui`, validating and saving client records (`ajout()`, `alphanum()`), populating the client table (`affclient()`), loading lucky numbers (`affchance()`), and computing digital roots to list winners (`summ()`, `affgagnants()`).
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3** and **PyQt5**:
   ```bash
   pip install PyQt5
   ```
2. Place `Interface_Prototype.ui`, `Prototype.py`, and `Chance.txt` (along with `Clients.dat`) in the same directory.
3. Run the application:
   ```bash
   python Prototype.py
   ```
4. Enter a client's alphanumeric ID, 8-digit phone number, gender, city, and registration status, click **Ajouter** to save, and use **Afficher Clients**, **Afficher chance**, and **Afficher Gagnants** to inspect records and winners.
