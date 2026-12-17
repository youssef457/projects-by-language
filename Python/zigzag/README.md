# Zigzag & Mersenne Number Verification Desktop Application (`nombre zigzag` / `ZIGZAG1`)

A desktop application built with **Python 3, PyQt5, and Qt Designer** for registering integer entries, verifying number properties (zig-zag alternating digits per the problem specification and binary all-ones Mersenne checks in `ZIGZAG1.py`), and displaying stored classification records (`nombre`, `nature`) in a table widget.

---

## Project Structure

* **`zigzag.ui`** — Qt Designer XML layout defining the main form (`Form`), number input (`a1`), action buttons (`b1`, `b2`), and classification table (`tw`).
* **`ZIGZAG1.py`** — Main Python application loading `zigzag.ui`, validating and storing numbers (`ajout()`), checking binary digit properties (`verif()`), and populating the table widget (`affclient()`).
* **`nombre.txt`** — Text file storing 5-digit integer samples for zig-zag classification.
* **`zigzag.dat`** — Binary `pickle` file storing serialized zig-zag classification records (`{"nombre": ..., "nature": ...}`).
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3** and **PyQt5**:
   ```bash
   pip install PyQt5
   ```
2. Place `zigzag.ui`, `ZIGZAG1.py`, `nombre.txt`, and `zigzag.dat` in the same directory.
3. Run the application:
   ```bash
   python ZIGZAG1.py
   ```
4. Enter a positive integer into the input field and use the interface buttons to record numbers and inspect their classification results in the table.
