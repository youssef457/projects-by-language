# Russian Peasant Multiplication Desktop Application (`Multiplication Russe`)

A desktop application built with **Python 3, PyQt5, NumPy, and Qt Designer** for computing the product of two integers $A$ and $B$ using the Russian Peasant Multiplication algorithm (repeatedly halving $A$ via integer division while doubling $B$, displaying intermediate steps in two list widgets, and summing the terms aligned with odd values of $A$).

---

## Project Structure

* **`mult.ui`** — Qt Designer XML layout defining the main form (`Form`), integer inputs (`a1`, `a2`), multiplication button (`b1`), intermediate value list widgets (`lw1`, `lw2`), and result output label (`aff`).
* **`multiple.py`** — Main Python application loading `mult.ui`, validating integer inputs (`russe()`), populating the division and multiplication step lists, and displaying the expanded sum and final product.
* **`prototype_2.py`** — Starter template script for loading a Qt Designer `.ui` interface and connecting button signals.
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3**, **PyQt5**, and **NumPy**:
   ```bash
   pip install PyQt5 numpy
   ```
2. Place `mult.ui` and `multiple.py` in the same directory.
3. Run the application:
   ```bash
   python multiple.py
   ```
4. Enter two integers $A$ and $B$ (e.g., `11` and `13`) and click **`x`** to display the step-by-step lists and resulting product breakdown.
