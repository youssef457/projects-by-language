# Traditional Tunisian Clothing Rental Web Application

A web application built with **HTML, CSS, JavaScript, PHP, and MySQL** for managing a collection of traditional Tunisian garments and handling customer rentals.

---

## Project Structure

* **`index.html`** — Main entry page featuring the header (*"Location habits traditionnels tunisiens"*), navigation menu (`Ajout d'un habit`, `Location d'un habit`), display `<iframe>` (`a`), and contact footer.
* **`ajout.html`** — Form for adding a new garment (`cat`, `des`, `ta`, `prix`) submitting to `ajout.php`.
* **`ajout.php`** — Server-side script inserting the new garment into the `habit` table with default availability `'D'`.
* **`location.html`** — Form for renting a garment (`codeh`, `cin`, `duree`) submitting to `location.php`.
* **`location.php`** — Server-side script validating garment existence, garment availability, and client existence before recording the rental in `location` and updating availability to `'N'`.
* **`controles.js`** — Client-side validation functions `verif1()` (garment addition form) and `verif2()` (garment rental form).
* **`mesStyles.css`** — Application stylesheet defining the layout, input borders/colors, and link styles.
* **`bac2023.sql`** — Complete database schema with foreign key constraints and pre-populated records for `categorie`, `client`, `habit`, and `location`.
* **`traditionnel.sql`** — Base database schema and initial records.
* **`README.md`** — Project documentation.

---

## Database Schema

1. **`categorie`**
   * `codeCat` (`int(11)`, Primary Key)
   * `libelle` (`varchar(100)`)

2. **`client`**
   * `cin` (`varchar(8)`, Primary Key)
   * `nom` (`varchar(100)`)
   * `tel` (`varchar(8)`)

3. **`habit`**
   * `codeHab` (`int(11)`, Primary Key, `AUTO_INCREMENT`)
   * `description` (`varchar(100)`)
   * `taille` (`char(1)`)
   * `prix` (`int(11)`)
   * `disponible` (`char(1)`, Default `'D'`)
   * `codeCat` (`int(11)`, Foreign Key → `categorie.codeCat`)

4. **`location`**
   * `dateLoc` (`date`, Primary Key)
   * `codeHab` (`int(11)`, Primary Key, Foreign Key → `habit.codeHab`)
   * `cin` (`varchar(8)`, Foreign Key → `client.cin`)
   * `duree` (`int(11)`)

---

## Setup & Installation

1. Start a local PHP/MySQL server environment (**EasyPHP**, **WAMP**, or **XAMPP** supporting PHP 5.x `mysql_*` functions).
2. Place all project files inside your web server root folder (e.g., `www/` or `htdocs/`).
3. Open **phpMyAdmin** (`http://127.0.0.1/phpmyadmin`), create the `bac2023` database, and import `bac2023.sql`.
4. Open `http://localhost/<project-folder>/index.html` in your browser.
