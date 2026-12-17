# Council Voting & Ballot Tallying Console Application (`vote`)

A console application built with **Python 3** for collecting member votes (`F` for Favorable, `D` for Unfavorable, `N` for Neutral), persisting ballot records in a binary file (`vote.dat`), computing the final council decision (`Acceptée`, `Refusée`, or `Reportée`) into `resultat.txt`, and displaying the results.

---

## Project Structure

* **`ex3serie3.py`** — Main Python script implementing ballot entry (`saisie()`, `remplir()`), vote tallying and decision output (`resvote()`), and console display (`affiche()`).
* **`Fich_enreg+texte_ex3_S1_C_Votes.py`** — Reference implementation supporting alphabetic names with spaces (`alphaes()`), ballot recording (`remplir()`), decision reporting (`transfert()`), and sequential record display (`afficheFich1()`).
* **`vote.dat`** — Binary `pickle` file storing serialized voter ballot records (`{"CIN": ..., "Nomp": ..., "avis": ...}`).
* **`resultat.txt`** — Text output file summarizing vote counts (`Favorable`, `Defavorable`, `Neutre`) and the final decision.
* **`README.md`** — Project documentation.

---

## Usage

1. Place `ex3serie3.py`, `Fich_enreg+texte_ex3_S1_C_Votes.py`, `vote.dat`, and `resultat.txt` in the same directory.
2. Run either script with **Python 3**:
   ```bash
   python ex3serie3.py
   ```
3. Enter the number of voters ($N$) along with each member's 2-digit ID (`CIN`), name (`Nomp`), and vote (`F`, `D`, or `N`) to generate `vote.dat` and `resultat.txt`.
