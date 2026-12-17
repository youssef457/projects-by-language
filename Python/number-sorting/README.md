# Random Integer Generation & Sorting Desktop Application (`tri`)

A desktop application built with **Python 3, PyQt5, and Qt Designer** for generating $N$ random two-digit integers ($10$ to $99$), storing them in `nombre.txt`, displaying the generated sequence in a list widget, and sorting the numbers in ascending (`croissant`) or descending (`décroissant`) order using bubble sort.

---

## Project Structure

* **`tri.ui`** — Qt Designer XML layout defining the main form (`Form`), count input (`a1`), action buttons (`b1` for filling/generating, `b2` for sorting), sort direction radio buttons (`r1`, `r2`), and list widgets (`lw1`, `lw2`).
* **`prototype_4.py`** — Main Python application loading `tri.ui`, generating random integers into `nombre.txt` (`ajout()`), and sorting them in ascending or descending order (`affiche()`).
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3** and **PyQt5**:
   ```bash
   pip install PyQt5
   ```
2. Place `tri.ui` and `prototype_4.py` in the same directory.
3. Run the application:
   ```bash
   python prototype_4.py
   ```
4. Enter a positive integer $N$ (e.g., `4`), click **remplir** to populate `nombre.txt`, select **croissant** or **deccroissant**, and click **tri** to display the sorted sequence.
