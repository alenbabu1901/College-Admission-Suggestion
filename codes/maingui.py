import tkinter as tk
import subprocess
import os
from PIL import Image, ImageTk

script_dir = os.path.dirname(os.path.abspath(__file__))

def run_program0():
    subprocess.run(["python", os.path.join(script_dir, "database.py")])

def run_program1():
    subprocess.run(["python", os.path.join(script_dir, "inputoptionsgui.py")])

def run_program2():
    subprocess.run(["python", os.path.join(script_dir, "predictgui.py")])

def run_program3():
    subprocess.run(["python", os.path.join(script_dir, "displaygui.py")])

def run_program4():
    subprocess.run(["python", os.path.join(script_dir, "updategui.py")])

def exit_program():
    window.destroy()

window = tk.Tk()
window.title("Program Connector")


screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()


center_x = screen_width // 2
center_y = screen_height // 2


window_width = 400
window_height = 450
window.geometry(f"{window_width}x{window_height}+{center_x - (window_width // 2)}+{center_y - (window_height // 2)}")


label = tk.Label(window, text="ADMIN", font=("Arial", 24, "bold"))
label.pack(pady=20)


button1 = tk.Button(window, text="CREATE  TABLE", command=run_program0)
button1.pack(pady=10)

button1 = tk.Button(window, text="INSERT DETAILS", command=run_program1)
button1.pack(pady=10)


button1 = tk.Button(window, text="EDIT DETAILS", command=run_program4)
button1.pack(pady=10)

button2 = tk.Button(window, text="PREDICT", command=run_program2)
button2.pack(pady=10)

button3 = tk.Button(window, text="DISPLAY DATABASE", command=run_program3)
button3.pack(pady=10)

button3 = tk.Button(window, text="EXIT", command=exit_program)
button3.pack(pady=10)

window.mainloop()
