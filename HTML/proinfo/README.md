# IT Store Management & Order Web Application (`bdproinf`)

A web application built with **HTML, CSS, JavaScript, PHP, and MySQL** for adding IT hardware products to a catalog, placing customer orders, and generating itemized invoices.

---

## Project Structure

* **`Index.html`** — Main entry page containing the header (*"PROINFO"*), navigation menu (`Ajouter un Article`, `Commander un article`), and main content `<iframe>` (`a`).
* **`Ajouter.html`** — Product creation form (`nom`, `prix`) validated by `verif1()` and submitting to `Ajouter.php`.
* **`Ajouter.php`** — Server-side script checking whether the product already exists in `articles` and inserting the new item.
* **`Commander.html`** — Customer order form (`nom`, `pnom`, `qn`) validated by `verif2()` and submitting to `Commander.php`.
* **`Commander.php`** — Server-side script recording the order in `commande`, calculating the total amount (`prix * quantité`), and displaying the generated invoice (*Facture*).
* **`test.js`** — Client-side JavaScript validation containing `verif1()`, `verif2()`, and `alpha()`.
* **`Style.css`** — Application stylesheet defining the header, navigation sidebar, main content panel, and iframe dimensions.
* **`bdproinf.sql`** — Database dump defining the `articles` and `commande` tables along with pre-populated product records (`Ecran`, `Imprimante Laser`, `Scanner`, `Souris`, `Webcam`).
* **`README.md`** — Project documentation.

---

## Database Schema (`bdproinf`)

1. **`articles`**
   * `Nom` (`varchar(50)`, Primary Key)
   * `Pu` (`float(6,3)`, `CHECK (Pu > 0)`)

2. **`commande`**
   * `Num` (`int(2)`, Primary Key, `AUTO_INCREMENT`)
   * `Nom` (`varchar(50)`, Foreign Key reference → `articles.Nom`)
   * `NomPre` (`varchar(80)`)
   * `Qt` (`int(4)`)

---

## Setup & Installation

1. Start a local PHP/MySQL server environment (**EasyPHP**, **WAMP**, or **XAMPP** supporting PHP 5.x `mysql_*` functions).
2. Place all project files inside your web server root folder (e.g., `www/` or `htdocs/`).
3. Open **phpMyAdmin** (`http://127.0.0.1/phpmyadmin`), create a database named `bdproinf`, and import `bdproinf.sql`.
4. Open `http://localhost/<project-folder>/Index.html` in your browser.
