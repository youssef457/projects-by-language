# Medical Practice Management Web Application (`BD2014_8H`)

A web application built with **HTML, CSS, JavaScript, PHP, and MySQL** for registering patients, recording medical consultations with follow-up appointment scheduling, and viewing patient follow-up history.

---

## Project Structure

### Original Files (Preserved)
* **`index.html`** — Main entry page for the medical practice (*"Cabinet médical"*), providing navigation buttons to `AjoutPat.html`, `AjoutCons.html`, and `Suivi.php`.
* **`AjoutPat.html`** — Patient registration form (`m`, `nom`, `prenom`) with client-side validation `valider()`.
* **`AjoutCons.html`** — Consultation entry form (`m`, `d`, `pr`) with client-side validation `Confirmer()`.
* **`controles.js`** — Client-side JavaScript validation containing `uniquementLettres()`, `valider()`, and `confirmer()`.
* **`mesStyles.css`** — Application stylesheet defining layout containers (`nav`, `section`, `iframe`) and input widths.
* **`B2014_8H.sql`** — Database dump defining the `patient` and `consultation` tables.

### Added Backend Scripts & Documentation
* **`AjoutPat.php`** *(Added)* — Checks whether the patient matricule (`MAT`) already exists in `patient` and inserts the new patient record.
* **`AjoutCons.php`** *(Added)* — Verifies patient existence, calculates the next appointment date (`DATECONS + pr` days), and inserts the consultation record into `consultation`.
* **`Suivi.php`** *(Added)* — Referenced in `index.html`; displays the full patient consultation and upcoming appointment schedule.
* **`README.md`** *(Added)* — Project documentation.

---

## Database Schema (`BD2014_8H`)

1. **`patient`**
   * `MAT` (`varchar(4)`, 4-digit patient matricule)
   * `NOM` (`varchar(20)`)
   * `PRENOM` (`varchar(20)`)

2. **`consultation`**
   * `MAT` (`varchar(4)`, Primary Key, Foreign Key reference → `patient.MAT`)
   * `DATECONS` (`date`, Primary Key)
   * `DATERDV` (`date`)
   * `DETAILCONS` (`varchar(50)`)

---

## Setup & Installation

1. Start a local PHP/MySQL server environment (**EasyPHP**, **WAMP**, or **XAMPP** supporting PHP 5.x `mysql_*` functions).
2. Place all project files inside your web server root folder (e.g., `www/` or `htdocs/`).
3. Open **phpMyAdmin** (`http://127.0.0.1/phpmyadmin`), create a database named `BD2014_8H`, and import `B2014_8H.sql`.
4. Open `http://localhost/<project-folder>/index.html` in your browser.
