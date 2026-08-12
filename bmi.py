import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
import matplotlib.pyplot as plt


# ==========================================
# Database
# ==========================================

conn = sqlite3.connect("bmi.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS bmi_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    weight REAL,
    height REAL,
    bmi REAL,
    category TEXT,
    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()


# ==========================================
# Main Window
# ==========================================

root = tk.Tk()
root.title("Advanced BMI Calculator")
root.geometry("850x650")
root.configure(bg="#1E1E2F")
root.resizable(False, False)


# ==========================================
# Variables
# ==========================================

last_bmi = None
last_category = None


# ==========================================
# Title
# ==========================================

title = tk.Label(
    root,
    text="ADVANCED BMI CALCULATOR",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#1E1E2F"
)

title.pack(pady=20)


# ==========================================
# Main Frame
# ==========================================

frame = tk.Frame(
    root,
    bg="#2E2E48",
    bd=3,
    relief="ridge"
)

frame.pack(pady=20, padx=20)


# ==========================================
# Name
# ==========================================

tk.Label(
    frame,
    text="Name",
    font=("Arial", 14),
    bg="#2E2E48",
    fg="white"
).grid(row=0, column=0, padx=15, pady=15, sticky="w")

name_entry = tk.Entry(
    frame,
    font=("Arial", 14),
    width=25
)

name_entry.grid(row=0, column=1, pady=15)


# ==========================================
# Weight
# ==========================================

tk.Label(
    frame,
    text="Weight (kg)",
    font=("Arial", 14),
    bg="#2E2E48",
    fg="white"
).grid(row=1, column=0, padx=15, pady=15, sticky="w")

weight_entry = tk.Entry(
    frame,
    font=("Arial", 14),
    width=25
)

weight_entry.grid(row=1, column=1)


# ==========================================
# Height
# ==========================================

tk.Label(
    frame,
    text="Height (cm)",
    font=("Arial", 14),
    bg="#2E2E48",
    fg="white"
).grid(row=2, column=0, padx=15, pady=15, sticky="w")

height_entry = tk.Entry(
    frame,
    font=("Arial", 14),
    width=25
)

height_entry.grid(row=2, column=1)


# ==========================================
# Calculate BMI
# ==========================================

def calculate_bmi():

    global last_bmi, last_category

    try:
        name = name_entry.get().strip()

        if name == "":
            messagebox.showerror(
                "Input Error",
                "Please enter your name."
            )
            return False

        weight = float(weight_entry.get())
        height_cm = float(height_entry.get())

        if weight <= 0 or height_cm <= 0:
            messagebox.showerror(
                "Input Error",
                "Weight and Height must be greater than zero."
            )
            return False

        # Convert cm to meters
        height_m = height_cm / 100

        # BMI formula
        bmi = weight / (height_m * height_m)

        # Category
        if bmi < 18.5:
            category = "Underweight"
            color = "deepskyblue"

        elif bmi < 25:
            category = "Normal"
            color = "lime"

        elif bmi < 30:
            category = "Overweight"
            color = "orange"

        else:
            category = "Obese"
            color = "red"

        # Store latest result
        last_bmi = bmi
        last_category = category

        # Display result
        bmi_label.config(
            text=f"BMI : {bmi:.2f}",
            fg=color
        )

        category_label.config(
            text=f"Category : {category}",
            fg=color
        )

        status.config(
            text="BMI Calculated Successfully",
            fg="lightgreen"
        )

        return True

    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numbers."
        )

        return False


# ==========================================
# Save Record
# ==========================================

def save_record():

    global last_bmi, last_category

    # Calculate first
    if not calculate_bmi():
        return

    try:
        name = name_entry.get().strip()
        weight = float(weight_entry.get())
        height_cm = float(height_entry.get())

        cursor.execute("""
        INSERT INTO bmi_records
        (name, weight, height, bmi, category)
        VALUES (?, ?, ?, ?, ?)
        """, (
            name,
            weight,
            height_cm,
            last_bmi,
            last_category
        ))

        conn.commit()

        status.config(
            text="Record Saved Successfully",
            fg="lightgreen"
        )

        messagebox.showinfo(
            "Success",
            "BMI record saved successfully!"
        )

    except Exception as e:

        messagebox.showerror(
            "Database Error",
            f"Could not save record.\n\n{e}"
        )


# ==========================================
# View History
# ==========================================

def view_history():

    history_window = tk.Toplevel(root)

    history_window.title("BMI History")
    history_window.geometry("850x450")
    history_window.configure(bg="#1E1E2F")

    tk.Label(
        history_window,
        text="BMI HISTORY",
        font=("Arial", 22, "bold"),
        bg="#1E1E2F",
        fg="white"
    ).pack(pady=15)

    # Table
    columns = (
        "ID",
        "Name",
        "Weight",
        "Height",
        "BMI",
        "Category",
        "Date"
    )

    tree = ttk.Treeview(
        history_window,
        columns=columns,
        show="headings",
        height=15
    )

    # Headings
    for column in columns:
        tree.heading(column, text=column)

    # Column widths
    tree.column("ID", width=50)
    tree.column("Name", width=120)
    tree.column("Weight", width=80)
    tree.column("Height", width=80)
    tree.column("BMI", width=80)
    tree.column("Category", width=120)
    tree.column("Date", width=180)

    tree.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    # Get records
    cursor.execute("""
    SELECT id, name, weight, height, bmi, category, date
    FROM bmi_records
    ORDER BY id DESC
    """)

    records = cursor.fetchall()

    # Display records
    for record in records:

        tree.insert(
            "",
            "end",
            values=(
                record[0],
                record[1],
                record[2],
                record[3],
                f"{record[4]:.2f}",
                record[5],
                record[6]
            )
        )

    if not records:

        tk.Label(
            history_window,
            text="No BMI records found.",
            font=("Arial", 12),
            bg="#1E1E2F",
            fg="white"
        ).pack(pady=5)


# ==========================================
# Show Graph
# ==========================================

def show_graph():

    cursor.execute("""
    SELECT name, bmi, date
    FROM bmi_records
    ORDER BY id
    """)

    records = cursor.fetchall()

    if not records:

        messagebox.showwarning(
            "No Data",
            "Please save at least one BMI record before showing the graph."
        )

        return

    names = []
    bmi_values = []

    for record in records:

        names.append(record[0])
        bmi_values.append(record[1])

    # Create graph
    plt.figure(figsize=(9, 5))

    plt.plot(
        range(1, len(bmi_values) + 1),
        bmi_values,
        marker="o",
        linewidth=2
    )

    plt.title("BMI History")
    plt.xlabel("Record Number")
    plt.ylabel("BMI")

    plt.xticks(
        range(1, len(bmi_values) + 1)
    )

    plt.grid(True)

    # Display BMI values
    for i, value in enumerate(bmi_values, start=1):

        plt.annotate(
            f"{value:.2f}",
            (i, value),
            textcoords="offset points",
            xytext=(0, 8),
            ha="center"
        )

    plt.tight_layout()
    plt.show()


# ==========================================
# Buttons
# ==========================================

calculate_btn = tk.Button(
    frame,
    text="Calculate BMI",
    font=("Arial", 13, "bold"),
    bg="#4CAF50",
    fg="white",
    width=18,
    command=calculate_bmi
)

calculate_btn.grid(
    row=3,
    column=0,
    pady=20
)


save_btn = tk.Button(
    frame,
    text="Save Record",
    font=("Arial", 13, "bold"),
    bg="#2196F3",
    fg="white",
    width=18,
    command=save_record
)

save_btn.grid(
    row=3,
    column=1
)


history_btn = tk.Button(
    frame,
    text="View History",
    font=("Arial", 13, "bold"),
    bg="#FF9800",
    fg="white",
    width=18,
    command=view_history
)

history_btn.grid(
    row=4,
    column=0,
    pady=15
)


graph_btn = tk.Button(
    frame,
    text="Show Graph",
    font=("Arial", 13, "bold"),
    bg="#9C27B0",
    fg="white",
    width=18,
    command=show_graph
)

graph_btn.grid(
    row=4,
    column=1
)


# ==========================================
# Result Area
# ==========================================

result_frame = tk.Frame(
    root,
    bg="#2E2E48",
    bd=3,
    relief="ridge"
)

result_frame.pack(
    fill="x",
    padx=20,
    pady=20
)


bmi_label = tk.Label(
    result_frame,
    text="BMI : --",
    font=("Arial", 18, "bold"),
    bg="#2E2E48",
    fg="white"
)

bmi_label.pack(pady=10)


category_label = tk.Label(
    result_frame,
    text="Category : --",
    font=("Arial", 18, "bold"),
    bg="#2E2E48",
    fg="white"
)

category_label.pack(pady=10)


# ==========================================
# Status
# ==========================================

status = tk.Label(
    root,
    text="Ready",
    bg="#1E1E2F",
    fg="lightgreen",
    font=("Arial", 12)
)

status.pack(
    side="bottom",
    pady=10
)


# ==========================================
# Close Database Properly
# ==========================================

def close_application():

    conn.close()
    root.destroy()


root.protocol(
    "WM_DELETE_WINDOW",
    close_application
)


# ==========================================
# Start Application
# ==========================================

root.mainloop()