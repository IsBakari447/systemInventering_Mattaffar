# systemInventering_Mattaffar

systemInventering_Mattaffar is a small Python inventory management project for a food store. It provides a Tkinter desktop interface to add products by category, track quantities and calculate the total inventory value.

## Features

- Tkinter desktop interface
- Product categories for a food store
- Add product name, price and quantity
- Display inventory in a table
- Calculate total stock value
- Simple object-oriented inventory logic

## Tech Stack

- Python
- Tkinter

## Project Structure

```text
main.py      Tkinter graphical interface
inventar.py  Inventory domain logic
```

## Requirements

- Python 3.10 or later
- Tkinter, included with most Python installations

## Run Locally

From the project folder:

```bash
python main.py
```

## Usage

1. Choose a category.
2. Enter the product name.
3. Enter the price.
4. Enter the quantity.
5. Click "Lagg till produkt".
6. Click "Berakna totalt varde" to calculate inventory value.

## Notes

- The current version stores inventory in memory during the app session.
- Closing the app clears the current inventory.
- A future version could add JSON or SQLite persistence.

## Author

Developed by Issa Bakari.

GitHub:

```text
https://github.com/IsBakari447
```
