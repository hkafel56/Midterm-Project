
# Install libraries: pip install pandas pillow

from tkinter import *
from PIL import ImageTk, Image
import pandas as pd
from pathlib import Path


# Window setup

window = Tk()
window.title("CCSU Mobile App")
window.geometry("650x650")
window.resizable(0, 0)
window.configure(bg="#9BBCE0")


# Find project files

folder = Path(__file__).resolve().parent


# Load CCSU logo

img = Image.open(folder / "logo1.png")
img = img.resize((100, 100), Image.Resampling.LANCZOS)
img = img.convert("RGBA")

newData = []

for item in img.getdata():
    if item[:3] == (255, 255, 255):
        newData.append((255, 255, 255, 0))
    else:
        newData.append(item)

img.putdata(newData)

logo = ImageTk.PhotoImage(img)

logoLabel = Label(
    window,
    image=logo,
    bg="#9BBCE0"
)
logoLabel.place(x=10, y=10)

# --------------------
# Read CSV file
# --------------------
data = pd.read_csv(
    folder / "CCSU_Fall_2026_Academic_Calendar.csv"
)


# Display results

result_frame = Frame(window, bg="#9BBCE0")
result_frame.place(x=145, y=210, width=460, height=400)

scrollbar = Scrollbar(result_frame)
scrollbar.pack(side=RIGHT, fill=Y)

lb = Text(
    result_frame,
    font=("Arial", 11),
    bg="#9BBCE0",
    fg="black",
    wrap=WORD,
    borderwidth=0,
    yscrollcommand=scrollbar.set
)
lb.pack(side=LEFT, fill=BOTH, expand=True)

scrollbar.config(command=lb.yview)

# Function to update results
def display_output(text):
    lb.config(state=NORMAL)
    lb.delete("1.0", END)
    lb.insert(END, text)
    lb.config(state=DISABLED)
    lb.yview_moveto(0)


# Button 1: Calendar

def calender():
    df = pd.DataFrame(data, columns=["CalendarDate"])
    selected_rows = df.dropna()
    display_output(
        "CCSU Academic Calendar:\n\n" +
        selected_rows.to_string(index=False)
    )


# Button 2: Buildings

def building():
    df = pd.DataFrame(data, columns=["Buildings"])
    selected_rows = df.dropna()
    display_output(
        "CCSU Buildings:\n\n" +
        selected_rows.to_string(index=False)
    )


# Button 3: Faculty

def faculty():
    df = pd.DataFrame(data, columns=["FacultyName"])
    selected_rows = df.dropna()
    display_output(
        "CCSU Faculty:\n\n" +
        selected_rows.to_string(index=False)
    )

# --------------------
# Button 4: School of Business
# --------------------
def school_business():
    display_output(
        "School of Business Departments:\n\n"
        "- Accounting\n"
        "- Finance\n"
        "- Management & Organization\n"
        "- Marketing\n"
        "- Management Information Systems (MIS)\n"
        "- Business Analytics"
    )


# Button 5: MIS Department

def mis_department():
    display_output(
        "MIS Department Core Courses:\n\n"
        "- Intro to MIS\n"
        "- Database Management\n"
        "- Systems Analysis & Design\n"
        "- Business Analytics / Data Visualization\n"
        "- Network & Information Security\n"
        "- Project Management\n"
        "- Python for Business Applications"
    )


# Create buttons

button1 = Button(
    window,
    text="Calendar",
    command=calender,
    bg="#003DA5",
    fg="white"
)
button1.place(x=60, y=125)

button2 = Button(
    window,
    text="Buildings",
    command=building,
    bg="#003DA5",
    fg="white"
)
button2.place(x=210, y=125)

button3 = Button(
    window,
    text="Faculty",
    command=faculty,
    bg="#003DA5",
    fg="white"
)
button3.place(x=360, y=125)

# Second row of buttons
button4 = Button(
    window,
    text="School of Business",
    command=school_business,
    bg="#003DA5",
    fg="white"
)
button4.place(x=60, y=165)

button5 = Button(
    window,
    text="MIS Department",
    command=mis_department,
    bg="#003DA5",
    fg="white"
)
button5.place(x=275, y=165)


# Start application

window.mainloop()
