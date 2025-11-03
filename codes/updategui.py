import tkinter as tk
import sqlite3
import os

col=['Sno','ccode','College name','Location','Course name','Aided or Private or GOVT','Hostel available','NIRF','Year 1 cutoff','Year 2 cutoff','Year 3 cutoff','Year 4 cutoff','Year 5 cutoff','Sno to be changed']

def exit_program():
    window.destroy()
    
def submit_inputs():
    inputs = []
    for i in range(14):
        value = entry_fields[i].get()
        inputs.append(value)

    # Get the path to the DB folder relative to the codes directory
    db_path = os.path.join(os.path.dirname(__file__), '..', 'DB', 'db1.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("UPDATE college set sno=?,ccode=?,cname=?,loc=?,coname=?,apg=?,hos=?,nirf=?,y1=2017,co1=?,y2=2018,co2=?,y3=2019,co3=?,y4=2021,co4=?,y5=2022,co5=? where sno = ?", inputs)

    conn.commit()
    conn.close()

    print("User inputs submitted to the database.")

window = tk.Tk()
window.title("Input Program")
window.geometry('800x500')
entry_fields = []

for i in range(14):
    label = tk.Label(window, text=col[i]+":")
    label.grid(row=i, column=50, padx=100, pady=5)

    entry = tk.Entry(window)
    entry.grid(row=i, column=51, padx=50, pady=5)

    entry_fields.append(entry)

button = tk.Button(window, text="Submit Inputs", command=submit_inputs)
button.grid(row=15, column=50, columnspan=2, padx=5, pady=10)


exit_button = tk.Button(window, text="Exit", command=exit_program)
exit_button.grid(row=15, column=51,columnspan=2, padx=5, pady=10)

window.mainloop()
