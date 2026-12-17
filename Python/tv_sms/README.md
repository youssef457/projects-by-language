# TV SMS Contest & Winner Draw Console Application (`ex9page29`)

A console application built with **Python 3** for collecting SMS contest entries (`nomp`, `tel`, `sms`), filtering valid 4-character submissions into a binary file (`TeleJeux.dat`), extracting exact matches (`EPAU`) into `gangnant.txt`, calculating participant scores into `resultat.txt`, and randomly selecting a winner.

---

## Project Structure

* **`ex9page29.py`** — Main Python script implementing entry validation (`saise()`, `verif()`, `remplir()`), winner filtering (`transfert()`), score calculation (`calcul()`, `score()`), and random winner selection (`affiche()`).
* **`TeleJeux.dat`** — Binary `pickle` file storing serialized valid participant entries (`{"nomp": ..., "tel": ..., "sms": ...}`).
* **`gangnant.txt`** — Text output file listing participants whose SMS response matches `"EPAU"`.
* **`README.md`** — Project documentation.

---

## Usage

1. Place `ex9page29.py`, `TeleJeux.dat`, and `gangnant.txt` in the same directory.
2. Run the script with **Python 3**:
   ```bash
   python ex9page29.py
   ```
3. Enter the number of participants ($n$) along with each participant's full name (`nomp`), phone number (`tel`), and 4-letter SMS answer (`sms`) to generate `TeleJeux.dat`, `gangnant.txt`, and `resultat.txt`, and display the randomly drawn winner.
