# Interactive Algorithm Quiz Web Application (`tp8`)

A client-side web application built with **HTML, CSS, and JavaScript** presenting two interactive algorithm tracing quizzes (*Factorial* and *Sum of Digits*) with form validation and score calculation.

---

## Project Structure

* **`tp8.html`** — Main entry page using a two-panel layout with a navigation `<iframe>` (`liens.html`) on the left and a content `<iframe>` (`a`) on the right.
* **`liens.html`** — Navigation menu linking to `devoir1.html` and `devoir2.html` inside target frame `a`.
* **`devoir1.html`** — Interactive quiz form (`f1`) covering a factorial algorithm (`F <-- F * N`), including parameter/return type dropdowns, local variable declaration table, and trace output checkboxes for `N = 5`.
* **`devoir2.html`** — Interactive quiz form (`f2`) covering a digit-sum algorithm (`S <-- S + X mod 10`), including parameter/return type dropdowns, local variable declaration table, and trace output checkboxes for `N = 648`.
* **`tp8.js`** — Client-side JavaScript providing alphabetic input validation (`alpha()`), quiz validation (`verif1()`, `verif2()`), and score calculation handlers.
* **`tp8.css`** — Application stylesheet controlling the layout widths, heights, and float alignment of `nav`, `section`, and `iframe` elements.
* **`README.md`** — Project documentation.

---

## Usage

1. Place all project files in the same directory.
2. Open **`tp8.html`** directly in any modern web browser (no server or database setup required).
3. Select **`devoir1.html`** or **`devoir2.html`** from the left navigation panel to complete and submit each quiz.
