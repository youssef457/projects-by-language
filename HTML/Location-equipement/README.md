# Water Sports Equipment Rental Web Application (`bd123456`)

A web application built with **HTML, CSS, JavaScript, PHP, and MySQL** for managing water sports equipment rentals (jet ski, parachute, single and double pedal boats), recording equipment returns, and displaying rental statistics.

---

## Project Structure

### Original Files (Preserved)
* **`index.html`** — Main entry page containing the top banner (`article`), navigation `<iframe>` (`menu.html`), and main content `<iframe>` (`x`, loading `loaction.html` by default).
* **`menu.html`** — Navigation menu linking to `loaction.html`, `retour.html`, and `statst.php`.
* **`loaction.html`** — Equipment rental form (`a1` for NCIN, `cb1` for equipment, `cb2` for duration) with inline validation `ff()`.
* **`location.php`** — Server-side rental script verifying client existence in `client`.
* **`retour.html`** — Equipment return form (`a1` for NCIN, `cb1` for equipment) with inline validation `ff()`.
* **`statst.php`** — Displays rental statistics (`libelle`, `dateloc`, `dateret`, `prixheure`, `montant`) by joining `location` and `equipement`.
* **`animation.html`** — Animation banner document.
* **`css.css`** — Application stylesheet defining the layout for `article`, `nav`, `section`, and `iframe`.

### Added Files (Missing from Project)
* **`retour.php`** *(Added)* — Server-side script for processing equipment returns, updating `dateret` in `location` and setting `disponible` to `'D'` in `equipement`.
* **`BD2013_14H.sql`** *(Added)* — Database schema and initial data dump defining `client`, `equipement`, and `location` tables with primary and foreign key constraints.
* **`README.md`** *(Added)* — Project documentation.

---

## Database Schema (`bd123456`)

1. **`client`**
   * `ncin` (`varchar(8)`, Primary Key)
   * `nom` (`varchar(30)`)
   * `prenom` (`varchar(30)`)
   * `tel` (`varchar(8)`)

2. **`equipement`**
   * `ref` (`varchar(10)`, Primary Key)
   * `libelle` (`varchar(50)`)
   * `prixheure` (`int(11)`)
   * `disponible` (`char(1)`, Default `'D'`)

3. **`location`**
   * `ncin` (`varchar(8)`, Primary Key, Foreign Key → `client.ncin`)
   * `refequipement` (`varchar(10)`, Primary Key, Foreign Key → `equipement.ref`)
   * `dateloc` (`datetime`, Primary Key)
   * `dateret` (`datetime`)
   * `montant` (`int(11)`)

---

## Setup & Installation

1. Start a local PHP/MySQL server environment (**EasyPHP**, **WAMP**, or **XAMPP** supporting PHP 5.x `mysql_*` functions).
2. Place all project files inside your web server root folder (e.g., `www/` or `htdocs/`).
3. Open **phpMyAdmin** (`http://127.0.0.1/phpmyadmin`), create a database named `bd123456`, and import `BD2013_14H.sql`.
4. Open `http://localhost/<project-folder>/index.html` in your browser.
