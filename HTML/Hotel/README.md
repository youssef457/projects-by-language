# Hotel Evaluation Web Application

A web application built with **HTML, CSS, JavaScript, PHP, and MySQL** allowing users to evaluate hotels across reception, catering, and extra amenities, secured with a dynamic CAPTCHA verification, and displaying average evaluation scores per hotel.

---

## Project Structure

* **`index.html`** — Main entry page containing the header, main display `<iframe>` (`Evaluation.html`), and footer.
* **`Evaluation.html`** — Hotel evaluation form (`id`, `r1` for reception, `r2` for catering, `cb1`/`cb2`/`cb3` for extra amenities, and CAPTCHA input) submitting to `evaluation.php`.
* **`evaluation.php`** — Server-side script checking if the hotel was already evaluated on the current date, inserting the new evaluation into `evaluation`, and displaying the summary table of average scores per hotel.
* **`Controle.js`** — Client-side JavaScript providing `GenererCaptche()`, `somme()` (counting uppercase letters in the CAPTCHA), and `verif()` (validating hotel selection, radio buttons, and CAPTCHA answer).
* **`mesStyles.css`** — Application stylesheet defining the layout, hover transitions, text shadow, form styles, and button hover effects.
* **`bac2018.sql`** — Complete database dump including both `hotel` and `evaluation` tables and initial records.
* **`bd2018.sql`** — Base database dump containing the `hotel` table and initial hotel records.
* **`README.md`** — Project documentation.

---

## Database Schema

1. **`hotel`**
   * `IdHotel` (`int`, Primary Key)
   * `NomHotel` (`varchar(50)`)
   * `TelHotel` (`varchar(8)`)
   * `VilleHotel` (`varchar(30)`)

2. **`evaluation`**
   * `DateEval` (`date`, Primary Key)
   * `IdHotel` (`int(11)`, Primary Key, Foreign Key → `hotel.IdHotel`)
   * `NoteAccueil` (`int(11)`)
   * `NoteRest` (`int(11)`)
   * `NoteExtra` (`int(11)`)

---

## Setup & Installation

1. Start a local PHP/MySQL server environment (**EasyPHP**, **WAMP**, or **XAMPP** supporting PHP 5.x `mysql_*` functions).
2. Place all project files inside your web server root folder (e.g., `www/` or `htdocs/`).
3. Open **phpMyAdmin** (`http://127.0.0.1/phpmyadmin`), create a database named `bac2018`, and import `bac2018.sql`.
4. Open `http://localhost/<project-folder>/index.html` in your browser.
