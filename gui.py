import tkinter as tk
from tkinter import messagebox

def say_hello():
    messagebox.showinfo("Hello", "Welcome to GUI Programming!")

# Create main window
root = tk.Tk()
root.title("Hello World App")
root.geometry("400x300")

# Add a label
label = tk.Label(root, text="Welcome to GUI!", font=("Arial", 20))
label.pack(pady=20)

# Add a button
button = tk.Button(root, text="Click Me!", command=say_hello, 
                  font=("Arial", 14), bg="blue", fg="white")
button.pack(pady=10)

# Add an entry (text input)
entry = tk.Entry(root, width=30, font=("Arial", 12))
entry.pack(pady=10)

def show_text():
    text = entry.get()
    label.config(text=f"You entered: {text}")

show_button = tk.Button(root, text="Show Text", command=show_text)
show_button.pack(pady=10)

# Run the app
root.mainloop()