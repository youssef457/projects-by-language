# Car Rental Agency Web Application (`location`)

A web application built with **HTML, CSS, JavaScript, PHP, and MySQL** for registering new rental clients, viewing available vehicles in the fleet, and recording vehicle returns.

---

## Project Structure

### Original & Completed Files
* **`index.html`** — Main entry page using a two-frame layout (`menu.html` on the left, `ajoutclient.html` loaded by default in target frame `a` on the right).
* **`menu.html`** — Navigation list linking to `ajoutclient.html`, `Lister.php`, and `retour.html`.
* **`ajoutclient.html`** — Client registration form (`ncin`, `nom`, `pre`, `tel`) validated by `verif1()` and submitting to `AjoutClient.php`.
* **`retour.html`** — Vehicle return form (`ns` + `TU` + `ne`) validated by `verif2()` and submitting to `Retour.php`.
* **`test.js`** — Client-side JavaScript validation containing `verif1()` (8-digit NCIN, alphabetic name & first name of at least 3 letters, 8-digit phone number not starting with 0, 1, or 6) and `verif2()` (3-digit series number and registration number between 1 and 9999).
* **`mesStyles.css`** — Application stylesheet for labels, inputs, and fieldsets.
* **`location.sql`** — Database dump defining the `client`, `voiture`, and `louer` tables with foreign key constraints and initial data.

### Added Backend Scripts & Documentation
* **`AjoutClient.php`** *(Added)* — Checks whether the client `ncin` already exists in `client` and inserts the new client record.
* **`Lister.php`** *(Added)* — Displays all available vehicles (`disponible = 'D'`) with their registration number, model, and daily rental price.
* **`Retour.php`** *(Added)* — Verifies vehicle existence and current rental status before updating `disponible` to `'D'` and setting `dateret` to the current system date and time.
* **`README.md`** *(Added)* — Project documentation.

---

## Database Schema (`location`)

1. **`client`**
   * `ncin` (`varchar(8)`, Primary Key)
   * `nom` (`varchar(30)`)
   * `prenom` (`varchar(30)`)
   * `tel` (`varchar(8)`)

2. **`voiture`**
   * `imat` (`varchar(9)`, Primary Key — format `<3 digits>TU<1..9999>`)
   * `model` (`varchar(20)`)
   * `prixloc` (`int(11)`)
   * `disponible` (`char(1)` — `'D'` Available / `'N'` Not available)

3. **`louer`**
   * `ncin` (`varchar(8)`, Primary Key, Foreign Key → `client.ncin`)
   * `imat` (`varchar(9)`, Primary Key, Foreign Key → `voiture.imat`)
   * `dateloc` (`datetime`, Primary Key)
   * `dateret` (`datetime` — defaults to `'2000-01-01 00:00:00'` while rented)

---

## Setup & Installation

1. Start a local PHP/MySQL server environment (**EasyPHP**, **WAMP**, or **XAMPP** supporting PHP 5.x `mysql_*` functions).
2. Place all project files inside your web server root folder (e.g., `www/` or `htdocs/`).
3. Open **phpMyAdmin** (`http://127.0.0.1/phpmyadmin`), create a database named `location`, and import `location.sql`.
4. Open `http://localhost/<project-folder>/index.html` in your browser.
