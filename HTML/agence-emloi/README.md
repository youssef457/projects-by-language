# Employment Agency Web Application (`bac2013_10h30`)

A web application built with **HTML, CSS, JavaScript, PHP, and MySQL** allowing job seekers (*demandeurs*) to update their city of residence, search for job offers by field or city, and apply to job offers.

---

## Project Structure

### Original Files (Preserved)
* **`Index.html`** — Main entry page featuring the header (*"Agence d'emploi"*), navigation sidebar, and main display `<iframe>` (`a`).
* **`Modification.html`** — Form for updating a job seeker's city of residence (`ncin`, `nville`).
* **`Modifier.php`** — Server-side script checking if the `Ncin` exists in `demandeur` and updating their `Ville`.
* **`Recherche.html`** — Form for searching job offers by field (`dom`) and/or city (`ville`) submitting to `Lister.php`.
* **`Lister.php`** — Queries the `offre` table matching the requested `DomaineOffre` or `VilleEntreprise` and displays matching offers in a table.
* **`Choix.html`** — Form for applying to a job offer (`ncin`, `ref`) submitting to `Choix.php`.
* **`Choix.php`** — Verifies job seeker existence, offer existence, and duplicate applications before inserting a record into `choixoffre`.
* **`mesStyles.css`** — Application stylesheet defining the layout, typography, inputs, and buttons.
* **`bac2013_10h30.sql`** — Complete database dump including schema, foreign key constraints, and pre-populated records for `demandeur`, `offre`, and `choixoffre`.

### Added Files (Missing from Project)
* **`test.js`** *(Added)* — Client-side JavaScript validation containing `verif1()` (residence update), `verif2()` (job search), and `verif3()` (job offer application).
* **`Menu.html`** *(Added)* — Standalone navigation menu page linking to `Modification.html`, `Recherche.html`, and `Choix.html`.
* **`README.md`** *(Added)* — Project documentation.

---

## Database Schema (`bac2013_10h30`)

1. **`demandeur`**
   * `Ncin` (`varchar(8)`, Primary Key)
   * `NomPrenom` (`varchar(40)`)
   * `Domaine` (`varchar(40)`)
   * `Ville` (`varchar(30)`)

2. **`offre`**
   * `Ref` (`int(11)`, Primary Key, `AUTO_INCREMENT`)
   * `LibelleEntreprise` (`varchar(50)`)
   * `DomaineOffre` (`varchar(40)`)
   * `NombrePostes` (`int(11)`)
   * `VilleEntreprise` (`varchar(30)`)

3. **`choixoffre`**
   * `NcinDemandeur` (`varchar(8)`, Primary Key, Foreign Key → `demandeur.Ncin`)
   * `RefOffre` (`int(11)`, Primary Key, Foreign Key → `offre.Ref`)
   * `DateChoix` (`datetime`)

---

## Setup & Installation

1. Start a local PHP/MySQL server environment (**EasyPHP**, **WAMP**, or **XAMPP** supporting PHP 5.x `mysql_*` functions).
2. Place all project files inside your web server root folder (e.g., `www/` or `htdocs/`).
3. Open **phpMyAdmin** (`http://127.0.0.1/phpmyadmin`), create a database named `bac2013_10h30`, and import `bac2013_10h30.sql`.
4. Open `http://localhost/<project-folder>/Index.html` in your browser.
