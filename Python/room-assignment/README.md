# Room Assignment & Participant Grouping Console Application (`ex9page16`)

A console application built with **Python 3** and **NumPy** for registering participant records (`id` and `nomp`), sorting entries based on a randomly selected character index in the participant's name, formatting groups of four participant IDs per line into `DispoSal.txt`, and displaying the final layout in the console.

---

## Project Structure

* **`ex9page16.py`** — Main Python script implementing participant input validation (`saisie()`, `alpha()`, `remplir()`), randomized character-index bubble sort (`tri()`), four-per-line file formatting (`transfert()`), and console display (`affiche()`).
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3** and **NumPy**:
   ```bash
   pip install numpy
   ```
2. Place `ex9page16.py` in your working directory.
3. Run the script:
   ```bash
   python ex9page16.py
   ```
4. Enter the number of participants ($5 \le n \le 100$) along with each participant's 4-digit ID (`id`) and alphabetic name (`nomp`) to generate and display `DispoSal.txt`.
