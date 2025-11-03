import tkinter as tk
import subprocess
import os
from PIL import Image, ImageTk

script_dir = os.path.dirname(os.path.abspath(__file__))

def run_program0():
    subprocess.run(["python", os.path.join(script_dir, "extractionfirst.py")])

def run_program1():
    subprocess.run(["python", os.path.join(script_dir, "2017ex.py")])

def run_program2():
    subprocess.run(["python", os.path.join(script_dir, "2018ex.py")])

def run_program3():
    subprocess.run(["python", os.path.join(script_dir, "2019ex.py")])

def run_program4():
    subprocess.run(["python", os.path.join(script_dir, "2021ex.py")])

def run_program5():
    subprocess.run(["python", os.path.join(script_dir, "2022ex.py")])

def run_program6():
    subprocess.run(["python", os.path.join(script_dir, "beauty.py")])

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


button0 = tk.Button(window, text="Initialize Coloumns", command=run_program0)
button0.pack(pady=10)


button1 = tk.Button(window, text="Extract 2017", command=run_program1)
button1.pack(pady=10)


button2 = tk.Button(window, text="Extract 2018", command=run_program2)
button2.pack(pady=10)

button3 = tk.Button(window, text="Extract 2019", command=run_program3)
button3.pack(pady=10)

button4 = tk.Button(window, text="Extract 2021", command=run_program4)
button4.pack(pady=10)

button5 = tk.Button(window, text="Extract 2022", command=run_program5)
button5.pack(pady=10)

button6 = tk.Button(window, text="Beautify", command=run_program6)
button6.pack(pady=10)

button7 = tk.Button(window, text="EXIT", command=exit_program)
button7.pack(pady=10)

window.mainloop()
