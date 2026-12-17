# Pilot Management & Flight Statistics Web Application (`bd123456`)

A web application built with **HTML, CSS, JavaScript, PHP, and MySQL** for registering airline pilots and viewing flight duration statistics per pilot.

---

## Project Structure

### Original Files (Preserved)
* **`Index.html`** — Main entry page organizing a two-panel frame layout (`Menu.html` on the left and target frame `y` on the right).
* **`Menu.html`** — Navigation menu providing buttons to `Ajout.html` and `Statistiques.html` inside frame `y`.
* **`Ajout.html`** — Pilot registration form (`mat`, `nom`, `pnom`, `g`, `mail`) validated by `verif1()` and submitting to `Ajout.php`.
* **`Ajout.php`** — Server-side script checking whether the pilot matricule already exists in `pilote` and inserting the new pilot record.
* **`Statistiques.html`** — Pilot selection form (`m`) validated by `verif2()` and submitting to `Statistiques.php`.
* **`Statistiques.php`** — Server-side script querying flight statistics for the selected pilot.
* **`controles.js`** — Client-side JavaScript validation containing `uniquementLettres()`, `verif1()`, `verif2()`, and `validmail()`.
* **`mesStyles.css`** — Application stylesheet defining the layout for `nav`, `section`, and `iframe`.

### Added Files
* **`pilotes.sql`** *(Added)* — Database schema and initial pilot records (`BL68`, `CN70`, `KY75`) defining the `pilote` and `vol` tables.
* **`README.md`** *(Added)* — Project documentation.

---

## Database Schema (`bd123456`)

1. **`pilote`**
   * `MATRICULE` (`varchar(4)`, Primary Key — 2 uppercase letters + 2 digits, e.g. `BL68`)
   * `NOM` (`varchar(30)`)
   * `PRENOM` (`varchar(30)`)
   * `GENRE` (`char(1)`)
   * `EMAIL` (`varchar(50)`)

2. **`vol`**
   * `NUMVOL` (`int(11)`, Primary Key, `AUTO_INCREMENT`)
   * `MATRICULE` (`varchar(4)`, Foreign Key → `pilote.MATRICULE`)
   * `DATEVOL` (`date`)
   * `DUREE` (`int(11)`)

---

## Setup & Installation

1. Start a local PHP/MySQL server environment (**EasyPHP**, **WAMP**, or **XAMPP** supporting PHP 5.x `mysql_*` functions).
2. Place all project files inside your web server root folder (e.g., `www/` or `htdocs/`).
3. Open **phpMyAdmin** (`http://127.0.0.1/phpmyadmin`), create a database named `bd123456`, and import `pilotes.sql`.
4. Open `http://localhost/<project-folder>/Index.html` in your browser.
