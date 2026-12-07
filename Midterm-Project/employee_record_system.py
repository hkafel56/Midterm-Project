
import tkinter as tk
from tkinter import messagebox

# Store employee records in a list
employees = []


# Validate employee information
def validate_input():
    name = name_entry.get().strip()
    department = department_var.get()

    if name == "":
        messagebox.showerror("Missing Name", "Please enter an employee name.")
        return False

    if department == "Select Department":
        messagebox.showerror("Missing Department", "Please select a department.")
        return False

    return True


# Clear input fields
def clear_inputs():
    name_entry.delete(0, tk.END)
    department_var.set("Select Department")
    status_var.set(0)
    employee_listbox.selection_clear(0, tk.END)


# Display employee records in the Listbox
def display_employees():
    employee_listbox.delete(0, tk.END)

    for employee in employees:
        line = employee["name"] + " | " + employee["department"] + " | " + employee["status"]
        employee_listbox.insert(tk.END, line)


# Add employee function
def add_employee():
    if not validate_input():
        return

    name = name_entry.get().strip()
    department = department_var.get()

    if status_var.get() == 1:
        status = "Full-Time"
    else:
        status = "Part-Time"

    employees.append({
        "name": name,
        "department": department,
        "status": status
    })

    display_employees()
    clear_inputs()


# Select employee from Listbox
def select_employee(event):
    selected = employee_listbox.curselection()

    if not selected:
        return

    employee = employees[selected[0]]

    name_entry.delete(0, tk.END)
    name_entry.insert(0, employee["name"])

    department_var.set(employee["department"])

    if employee["status"] == "Full-Time":
        status_var.set(1)
    else:
        status_var.set(0)


# Edit an existing employee
def edit_employee():
    selected = employee_listbox.curselection()

    if not selected:
        messagebox.showerror("No Selection", "Please select an employee to edit.")
        return

    if not validate_input():
        return

    index = selected[0]
    name = name_entry.get().strip()
    department = department_var.get()

    if status_var.get() == 1:
        status = "Full-Time"
    else:
        status = "Part-Time"

    employees[index] = {
        "name": name,
        "department": department,
        "status": status
    }

    display_employees()
    clear_inputs()


# Quit application
def quit_application():
    window.destroy()


# Create main window
window = tk.Tk()
window.title("Employee Record System")
window.geometry("680x480")


# Application title
title_label = tk.Label(
    window,
    text="Employee Record System",
    font=("Arial", 16, "bold"),
    relief="ridge",
    borderwidth=2,
    padx=12,
    pady=6
)
title_label.pack(pady=12)


# Create frame for employee information
form_frame = tk.Frame(window, padx=10, pady=10)
form_frame.pack()


# Employee Name label
name_label = tk.Label(
    form_frame,
    text="Employee Name:",
    relief="solid",
    borderwidth=1,
    padx=5,
    pady=4
)
name_label.grid(row=0, column=0, padx=10, pady=8)

# Employee Name entry
name_entry = tk.Entry(form_frame, width=32)
name_entry.grid(row=0, column=1, padx=10, pady=8)


# Department label
department_label = tk.Label(
    form_frame,
    text="Department:",
    relief="solid",
    borderwidth=1,
    padx=5,
    pady=4
)
department_label.grid(row=1, column=0, padx=10, pady=8)

# Department dropdown menu
department_var = tk.StringVar()
department_var.set("Select Department")

department_menu = tk.OptionMenu(
    form_frame,
    department_var,
    "Human Resources",
    "Finance",
    "Information Technology",
    "Marketing",
    "Operations"
)
department_menu.grid(row=1, column=1, padx=10, pady=8)


# Employment Status label
status_label = tk.Label(
    form_frame,
    text="Employment Status:",
    relief="solid",
    borderwidth=1,
    padx=5,
    pady=4
)
status_label.grid(row=2, column=0, padx=10, pady=8)

# Full-Time / Part-Time checkbutton
status_var = tk.IntVar()
status_var.set(0)

status_check = tk.Checkbutton(
    form_frame,
    text="Full-Time (unchecked is Part-Time)",
    variable=status_var
)
status_check.grid(row=2, column=1, padx=10, pady=8)


# Frame for Add and Edit buttons
button_frame = tk.Frame(window)
button_frame.pack(pady=8)

# Add Employee button
add_button = tk.Button(
    button_frame,
    text="Add Employee",
    command=add_employee,
    width=16
)
add_button.grid(row=0, column=0, padx=8)

# Edit Employee button
edit_button = tk.Button(
    button_frame,
    text="Edit Employee",
    command=edit_employee,
    width=16
)
edit_button.grid(row=0, column=1, padx=8)


# Employee Record Display label
records_label = tk.Label(
    window,
    text="Employee Record Display",
    font=("Arial", 11, "bold"),
    relief="ridge",
    borderwidth=2,
    padx=8,
    pady=4
)
records_label.pack(pady=8)


# Frame for Listbox and Scrollbar
records_frame = tk.Frame(window)
records_frame.pack(padx=18, fill="both", expand=True)

# Vertical Scrollbar
scrollbar = tk.Scrollbar(records_frame, orient=tk.VERTICAL)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Employee Listbox
employee_listbox = tk.Listbox(
    records_frame,
    width=75,
    height=7,
    yscrollcommand=scrollbar.set,
    exportselection=False
)
employee_listbox.pack(side=tk.LEFT, fill="both", expand=True)

# Connect Scrollbar to Listbox
scrollbar.config(command=employee_listbox.yview)

# Select an employee to edit
employee_listbox.bind("<<ListboxSelect>>", select_employee)


# Quit button
quit_button = tk.Button(
    window,
    text="Quit",
    command=quit_application,
    width=12
)
quit_button.pack(pady=10)


# Start the application
window.mainloop()


