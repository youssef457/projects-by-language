# Historical Collectibles Auction Web Application (`BD2017`)

A web application built with **HTML, CSS, JavaScript, PHP, and MySQL** allowing bidders to submit price offers on historical collectibles and view submitted offers.

---

## Project Structure

### Original Files (Preserved)
* **`ajout.html`** — Bid proposal form (`cin`, `nom`, `pnom`, `tel`, `a` for collectible item, `prix` in DT) validated by `Verif()` and submitting to `ajout.php`.
* **`ajout.php`** — Server-side script evaluating submitted offers against base prices and recording client and bid entries.
* **`controles.js`** — Client-side JavaScript validation containing `uniquementLettres()`, `Verif()`, and `Espaces()`.
* **`mesStyles.css`** — Application stylesheet defining the layout for `nav`, `section`, and `iframe`.
* **`BD2017.sql`** — Database dump defining the `article`, `client`, and `offre` tables.

### Added Files (Missing from Project)
* **`index.html`** *(Added)* — Main entry page organizing the top navigation panel (`nav`) and main display `<iframe>` (`zone`, loading `ajout.html` by default).
* **`lister.php`** *(Added)* — Displays recorded auction bids joined with collectible details and bidder information.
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
   * `CIN` (`varchar(8)`, Foreign Key reference → `client.CIN`)
   * `CODE` (`int(2)`, Foreign Key reference → `article.CODE`)
   * `PRIXPROPOSE` (`int(4)`)

---

## Setup & Installation

1. Start a local PHP/MySQL server environment (**EasyPHP**, **WAMP**, or **XAMPP** supporting PHP 5.x `mysql_*` functions).
2. Place all project files inside your web server root folder (e.g., `www/` or `htdocs/`).
3. Open **phpMyAdmin** (`http://127.0.0.1/phpmyadmin`), create a database named `BD2017`, and import `BD2017.sql`.
4. Open `http://localhost/<project-folder>/index.html` in your browser.
