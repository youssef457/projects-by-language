# Student Grade Management Web Application 

A web application based on the **Baccalauréat Tunisien (Session Juin 2013 — Épreuve Pratique TIC)** built with **HTML, CSS, JavaScript, PHP, and MySQL** for entering student grades, tracking grade entry progress, and generating student report cards (*bulletins de notes*).

---

## Project Structure

### Original Files (Preserved)
* **`index.html`** — Main entry layout containing the header, navigation `<iframe>` (`menu.html`), and main content `<iframe>` (`a`).
* **`menu.html`** — Navigation menu linking to `Saisie.html`, `Avancement.php`, and `Bulletin.html`.
* **`Saisie.html`** — Grade entry form (`numele`, `mat`, `dc`, `ds`) submitting to `Saisie.php`.
* **`Saisie.php`** — Server-side script verifying student registration, checking for duplicate subject grades, and inserting grades into `note`.
* **`Avancement.php`** — Calculates and displays the grade entry completion percentage per subject.
* **`Bulletin.html`** — Student report card lookup form (`numele`) submitting to `Bulletin.php`.
* **`Bulletin.php`** — Verifies student registration and grade completeness, then computes subject averages `(DS * 2 + DC) / 3`, weighted products, and overall average (*moyenne générale*).
* **`mesStyles.css`** — Application stylesheet.
* **`bac2013.sql`** — Database schema and initial subject records (`Algo`, `BD`, `Tic`).

### Added Files (Missing from Project)
* **`test.js`** *(Added)* — Client-side JavaScript validation referenced by `Saisie.html` (`verif()`) and `Bulletin.html` (`verif2()`):
  * Validates student ID format (`4SI` followed by 2 non-zero digits).
  * Validates mandatory subject selection.
  * Validates `DC` and `DS` scores between `0` and `20`.
* **`Animation.html`** *(Added)* — Letter-by-letter vertical text animation displaying `"Bulletin de notes"` as specified in section B-3 of the exam brief.
* **`README.md`** *(Added)* — Project documentation.

---

## Database Schema (`bac2013`)

1. **`eleve`**
   * `Numero` (`varchar(5)`, Primary Key — e.g., `4SI12`)
   * `NomPrenom` (`varchar(50)`)
   * `DateNaiss` (`date`)

2. **`matiere`**
   * `Code` (`varchar(4)`, Primary Key — `Algo`, `BD`, `Tic`)
   * `Libelle` (`varchar(60)`)
   * `Coeff` (`decimal(4,2)`)

3. **`note`**
   * `NumEleve` (`varchar(5)`, Primary Key, Foreign Key → `eleve.Numero`)
   * `CodeMatiere` (`varchar(4)`, Primary Key, Foreign Key → `matiere.Code`)
   * `DC` (`decimal(5,0)`)
   * `DS` (`decimal(5,0)`)

---

## Setup & Installation

1. Start a local PHP/MySQL environment (**EasyPHP**, **WAMP**, or **XAMPP** supporting PHP 5.x `mysql_*` functions).
2. Place all files inside your web root folder (e.g., `www/` or `htdocs/`).
3. Open **phpMyAdmin** (`http://127.0.0.1/phpmyadmin`), create a database named `bac2013`, and import `bac2013.sql`.
4. Insert sample student records into the `eleve` table (with IDs formatted like `4SI11`, `4SI12`, etc.).
5. Open `http://localhost/<project-folder>/index.html` in your browser.
