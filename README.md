# Advanced BMI Calculator with Python

A Python-based BMI Calculator with a user-friendly Tkinter interface. The application calculates BMI, displays BMI categories, saves records, shows history, and visualizes BMI history through graphs.

## Objective

The objective of this project is to develop a user-friendly BMI Calculator using Python that calculates Body Mass Index based on the user's height and weight. The application also allows users to save BMI records, view their history, and visualize BMI data through graphs using SQLite and Matplotlib.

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

## Screenshots

### BMI Calculator

![BMI Calculator](bmi_calculator.png)

### BMI History

![BMI History](bmi_history.png)

### BMI Graph

![BMI Graph](bmi_graph.png)

## Output

The application provides:

- BMI value
- BMI category
- Saved BMI records
- BMI history table
- BMI history graph

## How to Run

Install Matplotlib:

pip install matplotlib
python bmi.py

## Files

OIBSIP_Python_Task2/
│
├── bmi.py
├── bmi.db       # Created automatically when the program runs
├── README.md
├── bmi_calculator.png
├── bmi_history.png
└── bmi_graph.png
