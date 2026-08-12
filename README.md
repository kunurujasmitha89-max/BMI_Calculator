# Advanced BMI Calculator with Python

A Python-based BMI Calculator with a user-friendly Tkinter interface. The application calculates BMI, displays BMI categories, saves records, shows history, and visualizes BMI history through graphs.

## Features

- Calculate BMI using weight and height
- Display BMI value and category
- Save BMI records
- View BMI history
- BMI history graph
- SQLite database integration
- Input validation and error handling
- Simple graphical user interface

## Technologies Used

- Python
- Tkinter
- SQLite
- Matplotlib

## Approach

1. **User Input** – Enter name, weight, and height.
2. **BMI Calculation** – Calculate BMI from the entered values.
3. **Classification** – Categorize the BMI result.
4. **Database Storage** – Save the result into SQLite.
5. **History** – Display previously saved BMI records.
6. **Visualization** – Generate a graph from saved BMI records.

## BMI Categories

| BMI Range | Category |
|---|---|
| Below 18.5 | Underweight |
| 18.5 – 24.9 | Normal |
| 25 – 29.9 | Overweight |
| 30 and above | Obese |

## Output

The application provides:

- BMI value
- BMI category
- Saved BMI records
- BMI history table
- BMI history graph

## How to Run

Install Matplotlib:

```bash
pip install matplotlib
python bmi.py

## Files

BMI Calculator
├── bmi.py
├── bmi.db       # Created automatically when the program runs
└── README.md
