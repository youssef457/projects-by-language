# IPv4 Validation, Network Class Detection & IPv6 Conversion Desktop Application (`conversion IPV4/IPV6`)

A desktop application built with **Python 3, PyQt5, and Qt Designer** for validating IPv4 addresses (`W.X.Y.Z` with octets in $[0, 255]$), storing them in `F_IPV4.txt`, detecting their network class (`A`, `B`, `C`, `D`, or `E`) from the leading bits of the first octet, and converting each IPv4 address into its 32-bit hexadecimal IPv6 block representation.

---

## Project Structure

* **`ipv4_ipv6.ui`** — Qt Designer XML layout defining the main form (`Form`), IPv4 address input (`a1`), dominant class output (`a2`), action buttons (`b1`–`b5`), address preview list (`lw`), and conversion results table (`tw`).
* **`ipv4_ipv6.py`** — Main Python application loading `ipv4_ipv6.ui`, validating and saving IPv4 addresses (`ajouter()`), displaying stored addresses (`affiche()`), determining network classes (`classe()`, `b10b2()`, `classe_domminante()`), and converting octets to hexadecimal IPv6 blocks (`convertir()`, `IPV6()`, `b10b16()`).
* **`prototype.py`** — Starter template script for loading a Qt Designer `.ui` interface and connecting button signals.
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3** and **PyQt5**:
   ```bash
   pip install PyQt5
   ```
2. Place `ipv4_ipv6.ui` and `ipv4_ipv6.py` in the same directory.
3. Run the application:
   ```bash
   python ipv4_ipv6.py
   ```
4. Enter an IPv4 address (e.g., `155.105.50.68`) to save it to `F_IPV4.txt`, preview stored addresses in the list widget, and convert them into their corresponding IPv4 class and hexadecimal IPv6 block.
