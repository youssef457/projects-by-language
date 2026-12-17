# Auction Offer Web Application (`BD2017`)

A web application built with **HTML, CSS, JavaScript, PHP, and MySQL** allowing clients to submit auction price offers on collectible items and view the current highest bids.

---

## Project Structure

### Original Files (Preserved)
* **`ajout.html`** — Auction offer submission form (`cin`, `nom`, `pnom`, `tel`, `article`, `prix`).
* **`controles.js`** — Client-side validation script containing `uniquementLettres()` and `Verif()`.
* **`mesStyles.css`** — Layout stylesheet defining the top `nav` banner and bottom `section` iframe containers.
* **`BD2017.sql`** — Database schema dump defining the `article`, `client`, and `offre` tables.

### Completed / Added Files
* **`ajout.php`** *(Completed)* — Preserves all existing lines untouched and completes the missing `else` branch for existing clients (inserting a new offer or updating an existing offer in `offre`).
* **`index.html`** *(Added)* — Main entry page matching the `nav` + `section` + `iframe` layout defined in `mesStyles.css`.
* **`menu.html`** *(Added)* — Navigation header loaded in the top `nav` iframe linking to `ajout.html` and `etat.php`.
* **`etat.php`** *(Added)* — Displays the summary table of articles and highest proposed offers.
* **`README.md`** *(Added)* — Project documentation.

---

## Database Schema (`BD2017`)

1. **`article`**
   * `CODE` (`int(2)`, Primary Key)
   * `LIBELLE` (`varchar(30)`)
   * `PRIXBASE` (`int(4)`)

2. **`client`**
   * `CIN` (`varchar(8)`, Primary Key)
   * `NOM` (`varchar(30)`)
   * `PRENOM` (`varchar(30)`)
   * `TEL` (`varchar(8)`)

3. **`offre`**
   * `CIN` (`varchar(8)`)
   * `CODE` (`int(2)`)
   * `PRIXPROPOSE` (`int(4)`)

---

## Setup & Installation

1. Start a local PHP/MySQL server environment (**EasyPHP**, **WAMP**, or **XAMPP** compatible with PHP 5.x `mysql_*` extensions).
2. Place all project files inside your web server root folder (e.g., `www/` or `htdocs/`).
3. Open **phpMyAdmin** (`http://127.0.0.1/phpmyadmin`), create the `BD2017` database, and import `BD2017.sql`.
4. Open `http://localhost/<project-folder>/index.html` in your browser.
