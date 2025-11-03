import tkinter as tk
import subprocess
import os
import webbrowser
import time
from PIL import Image, ImageTk

script_dir = os.path.dirname(os.path.abspath(__file__))


def run_user_mode():
    """Run Flask web application for users and open browser"""
    flask_main = os.path.join(script_dir, "codes", "main.py")
    
    try:
        # Start Flask application in background
        subprocess.Popen(["python", flask_main], cwd=os.path.join(script_dir, "codes"))
        
        # Show status message
        status_label = tk.Label(
            window,
            text="Starting web application...",
            font=("Arial", 10),
            fg="blue",
            bg="#808080"
        )
        status_label.pack(pady=5)
        
        # Update the window to show the message
        window.update()
        
        # Wait a moment for Flask to start (as shown in terminal: "Running on http://127.0.0.1:5000")
        time.sleep(3)
        
        # Open web browser to the Flask application URL from terminal
        webbrowser.open("http://127.0.0.1:5000")
        
        # Update status message
        status_label.config(text="Web application opened in browser!")
        
    except Exception as e:
        error_label = tk.Label(
            window,
            text=f"Error: {str(e)}",
            font=("Arial", 10),
            fg="red",
            bg="#808080"
        )
        error_label.pack(pady=5)

def run_admin_mode():
    """Run admin GUI application"""
    admin_gui = os.path.join(script_dir, "codes", "maingui.py")
    subprocess.run(["python", admin_gui], cwd=os.path.join(script_dir, "codes"))

def exit_program():
    window.destroy()

window = tk.Tk()
window.title("College Admission Suggestion System")


screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()


center_x = screen_width // 2
center_y = screen_height // 2


window_width = 400
window_height = 450
window.geometry(f"{window_width}x{window_height}+{center_x - (window_width // 2)}+{center_y - (window_height // 2)}")

# Set window background color to grey
window.configure(bg="#808080")

# Title label
label = tk.Label(
    window, 
    text="College Admission\nSuggestion System", 
    font=("Arial", 18, "bold"),
    fg="black",
    bg="#808080"
)
label.pack(pady=30)

# Subtitle
subtitle_label = tk.Label(
    window,
    text="Select Access Mode:",
    font=("Arial", 12),
    fg="black",
    bg="#808080"
)
subtitle_label.pack(pady=15)



# User button
user_button = tk.Button(
    window, 
    text="USER",
    command=run_user_mode,
    font=("Arial", 14, "bold"),
    fg="black",
    bg="white",
    activebackground="#f0f0f0",
    width=15,
    height=2
)
user_button.pack(pady=15)

# Admin button
admin_button = tk.Button(
    window, 
    text="ADMIN",
    command=run_admin_mode,
    font=("Arial", 14, "bold"),
    fg="black",
    bg="white",
    activebackground="#f0f0f0",
    width=15,
    height=2
)
admin_button.pack(pady=15)

# Exit button
exit_button = tk.Button(
    window, 
    text="EXIT",
    command=exit_program,
    font=("Arial", 12),
    fg="black",
    bg="white",
    activebackground="#f0f0f0",
    width=10
)
exit_button.pack(pady=25)

window.mainloop()
