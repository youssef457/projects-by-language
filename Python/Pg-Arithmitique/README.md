# Arithmetic Properties Desktop Application (`Interface_Ar`)

A desktop application built with **Python 3, PyQt5, and Qt Designer** for storing positive integers (`Nombres.txt`), filtering and converting **pernicious numbers** (binary digit sum is prime) and **anacyclic numbers** (hexadecimal representation is the reverse of the decimal string), and detecting adjacent pairs forming **perfect consecutive digit sequences** (`FSucc.dat`).

---

## Project Structure

* **`Interface_Ar.ui`** — Qt Designer XML layout defining the main window (`Form`), integer input (`a1`), file selector (`cb`: `Nombres.txt`, `Pernicieux.txt`, `Anacyclique.txt`), action buttons (`b1`, `b2`, `b3`), list widget (`lw`), and three-column table widget (`tw`: `M`, `N`, `Ch aprés tri`).
* **`Pg_Arithmétique.py`** — Main Python application loading `Interface_Ar.ui`, appending validated integers (`Ajout()`), filtering pernicious/anacyclic numbers (`Play()`, `premier()`, `verinv()`, `b10bq()`), and finding adjacent perfect-sequence pairs (`Affiche()`, `tri()`, `verif()`).
* **`Nombres.txt`** — Text file storing entered positive integers.
* **`Pernicieux.txt`** — Generated text file listing pernicious numbers with their binary equivalents.
* **`Anacyclique.txt`** — Generated text file listing anacyclic numbers with their hexadecimal equivalents.
* **`FSucc.dat`** — Binary `pickle` file storing serialized records (`{"M": ..., "N": ..., "Ch": ...}`) of adjacent pairs forming a sorted consecutive digit sequence.
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3** and **PyQt5**:
   ```bash
   pip install PyQt5
   ```
2. Place `Interface_Ar.ui`, `Pg_Arithmétique.py`, and the data files (`Nombres.txt`, `Pernicieux.txt`, `Anacyclique.txt`, `FSucc.dat`) in the same directory.
3. Run the application:
   ```bash
   python Pg_Arithmétique.py
   ```
4. Enter integers via **Ajouter**, select a file in the dropdown and click **Play** to view filtered binary/hexadecimal results, or click **Affiche** to populate the perfect sequence table.
