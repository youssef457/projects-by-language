# Interactive Python & Informatics Quiz Web Application (`tp9`)

A client-side web application built with **HTML, CSS, and JavaScript** featuring a multi-column layout with three interactive programming and informatics quizzes (`ex1.html`, `ex2.html`, and `ex3.html`), form validation, and score tracking.

---

## Project Structure

* **`index.html`** — Main entry page organizing a top header `<iframe>` (`tp9.html`) and three side-by-side display `<iframe>` panels (`a`, `b`, and `c`).
* **`tp9.html`** — Top navigation bar containing links to load `ex1.html`, `ex2.html`, and `ex3.html` into their respective target frames.
* **`ex1.html`** — Quiz form (`f1`) testing Python `range()` loop outputs across three exercises with checkbox answers and a score field.
* **`ex2.html`** — Quiz form (`f2`) testing Python input syntax conversion (`int(input(...))`) and accumulator loop outputs across three exercises.
* **`ex3.html`** — Quiz form (`f3`) combining checkbox, dropdown select, and radio-button questions with user identification fields (`nom`, `prenom`, `genre`).
* **`tp9.js`** — Client-side JavaScript providing character-case validation helpers (`alpha1` through `alpha6`), per-form validation functions (`verif1`, `verif2`, `verif3`), and score calculation handlers (`calcul1`, `calcul2`, `calcul3`).
* **`style.css`** — Application stylesheet defining the header dimensions, three-column equal-width layout (`nav`, `section`, `article`), and full-width `iframe` styling.
* **`README.md`** — Project documentation.

---

## Usage

1. Place all project files in the same directory.
2. Open **`index.html`** directly in any modern web browser (no server or database setup required).
3. Click **`ex1`**, **`ex2`**, or **`ex3`** in the top bar to load each quiz into its respective column, fill in your details and answers, and click **`CALCULER`** to validate and evaluate.
