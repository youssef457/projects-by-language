# Round Number Verification Desktop Application (`nombre rond` / `rond`)

A desktop application built with **Python 3, PyQt5, and Qt Designer** for verifying whether a positive integer $N$ is a "round number" (an integer whose binary representation contains an equal number of `1`s and `0`s, such as $153 = 10011001_2$), saving evaluation records to `rond.dat`, and displaying them in a table widget.

---

## Project Structure

* **`rond.ui`** — Qt Designer XML layout defining the main form (`Form`), integer input (`a1`), action buttons (`b1` for testing/saving, `b2` for displaying records), and results table (`lw`).
* **`rond.py`** — Main Python application loading `rond.ui`, validating integer input, converting $N$ to binary (`b10b2()`), counting `1`s and `0`s (`test()`), saving records to `rond.dat`, and populating the table widget (`affiche()`).
* **`prototype_3.py`** — Starter prototype script implementing the round-number verification logic before binding `rond.ui`.
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3** and **PyQt5**:
   ```bash
   pip install PyQt5
   ```
2. Place `rond.ui` and `rond.py` in the same directory.
3. Run the application:
   ```bash
   python rond.py
   ```
4. Enter a positive integer into the input field (e.g., `153`), click **test** to evaluate its binary bit balance and save it to `rond.dat`, and click **Afficher** to display the results table.
