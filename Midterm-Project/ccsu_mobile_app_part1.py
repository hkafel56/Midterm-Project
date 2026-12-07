# MIS 310 - Midterm Project 2, Part 1
# Install in PyCharm Terminal: pip install pandas pillow
from tkinter import *
from tkinter import messagebox
from pathlib import Path
from PIL import Image, ImageTk
import pandas as pd

# Window setup
window = Tk()
window.title('CCSU Mobile App')
window.geometry('650x650')
window.resizable(0, 0)
window.configure(bg='light blue')

# Files must be saved in the same folder as this Python program.
folder = Path(__file__).resolve().parent

# Display the CCSU logo at the top of the GUI.
logo_file = next((folder / name for name in
                  ('logo1.png', 'logo1.PNG', 'logo2.png', 'logo2.PNG')
                  if (folder / name).exists()), None)
if logo_file:
    img = Image.open(logo_file).convert('RGBA')
    img = img.resize((100, 100), Image.Resampling.LANCZOS)
    pixels = img.load()
    for y in range(img.height):
        for x in range(img.width):
            if pixels[x, y][:3] == (255, 255, 255):
                pixels[x, y] = (255, 255, 255, 0)
    logo = ImageTk.PhotoImage(img)
    logoLabel = Label(window, image=logo, bg='light blue')
    logoLabel.place(x=12, y=10)
else:
    logoLabel = Label(window, text='CCSU logo missing', bg='light blue')
    logoLabel.place(x=12, y=45)

# Read the CSV supplied by the professor.
try:
    data = pd.read_csv(folder / 'CCSU_Fall_2026_Academic_Calendar.csv')
except (FileNotFoundError, pd.errors.EmptyDataError) as error:
    messagebox.showerror('CSV Error', str(error))
    window.destroy()
    raise SystemExit

# Display area with scrollbar to make long Calendar entries readable.
result_frame = Frame(window, bg='light blue')
result_frame.place(x=85, y=195, width=500, height=415)
scrollbar = Scrollbar(result_frame, orient=VERTICAL)
scrollbar.pack(side=RIGHT, fill=Y)
lb = Text(result_frame, bg='light blue', fg='black', font=('Arial', 11),
          wrap=WORD, padx=8, pady=8, borderwidth=0, relief=FLAT,
          highlightthickness=0, yscrollcommand=scrollbar.set)
lb.pack(side=LEFT, fill=BOTH, expand=True)
scrollbar.config(command=lb.yview)
lb.config(state=DISABLED)

# Update one output area whenever any button is clicked.
def show_column(column):
    values = data[column].dropna()
    lb.config(state=NORMAL)
    lb.delete('1.0', END)
    for value in values:
        text = str(value).strip()
        if text:
            lb.insert(END, text + '\n')
    lb.config(state=DISABLED)
    lb.yview_moveto(0)

# Button 1: Calendar
def calender():
    show_column('CalendarDate')

# Button 2: Buildings
def building():
    show_column('Buildings')

# Button 3: Faculty
def faculty():
    show_column('FacultyName')

# Three horizontally arranged buttons, like the professor's starter code.
button1 = Button(window, text='Calendar', command=calender,
                 bg='light green', width=14)
button1.place(x=60, y=125)
button2 = Button(window, text='Buildings', command=building,
                 bg='light green', width=14)
button2.place(x=235, y=125)
button3 = Button(window, text='Faculty', command=faculty,
                 bg='light green', width=14)
button3.place(x=410, y=125)

window.mainloop()
