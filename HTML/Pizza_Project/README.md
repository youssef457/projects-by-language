# Pizza Ordering Web Application

A classic web application built with **HTML, CSS, JavaScript, PHP, and MySQL** allowing customers to register and place pizza orders.

---

## Project Structure

### Original Files (Preserved)
* **`Index.html`** — Main entry page using a two-column `<iframe>` layout (`Menu.html` on the left, target frame `a` on the right).
* **`Menu.html`** — Navigation menu linking to `Inscription.html` and `Commande.html`.
* **`Commande.html`** — Pizza order form allowing users to select a pizza, quantity, phone number, and password.
* **`Commande.php`** — Server-side script for authenticating the client and inserting the order into the `commande` table.
* **`mesStyles.css`** — Layout stylesheet defining the side-by-side `nav` and `section` iframe containers.
* **`bd2020.sql`** — Database schema dump defining the `client`, `commande`, and `pizza` tables.
* **`sw_youssef mtiri_.sql`** — Database dump including initial `INSERT` records for the 5 available pizzas (`Fmr`, `Mgh`, `Nap`, `Nep`, `Roy`).

### Added / Completed Files
* **`Inscription.html`** *(Added)* — Client registration form referenced by `Menu.html` (`tel`, `nom`, `prenom`, `adresse`, `motdepass`, and password confirmation).
* **`inscription.php`** *(Added)* — Server-side script verifying whether the phone number already exists in `client` and inserting the new customer record.
* **`controles.js`** *(Completed)* — Preserves your original `uniquementLettres()` and `verif2()` functions untouched, and adds `verif1()` for client-side validation of `Inscription.html`.
* **`README.md`** *(Added)* — Project documentation.

---

## Database Schema

1. **`client`**
   * `tel` (`varchar(8)`, Primary Key)
   * `nom` (`varchar(25)`)
   * `prenom` (`varchar(25)`)
   * `adresse` (`varchar(100)`)
   * `motdepass` (`varchar(6)`)

2. **`pizza`**
   * `idpizza` (`varchar(3)`, Primary Key)
   * `nompizza` (`varchar(30)`)
   * `details` (`varchar(200)`)
   * `prix` (`decimal(6,0)`)

3. **`commande`**
   * `IDPIZZA` (`varchar(3)`, Primary Key)
   * `TEL` (`varchar(8)`, Primary Key)
   * `DATECMD` (`datetime`, Primary Key)
   * `QTECMD` (`int(4)`)

---

## Setup & Installation

1. Start a local PHP/MySQL server environment (**EasyPHP**, **WAMP**, or **XAMPP** compatible with PHP 5.x `mysql_*` extensions).
2. Place all project files inside your web server root folder (e.g., `www/` or `htdocs/`).
3. Open **phpMyAdmin** (`http://127.0.0.1/phpmyadmin`), create a database, and import `sw_youssef mtiri_.sql` (which includes the pre-populated `pizza` menu).
4. Open `http://localhost/<project-folder>/Index.html` in your browser.
