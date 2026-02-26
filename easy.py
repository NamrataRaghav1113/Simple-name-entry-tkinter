import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Simple GUI App")
root.geometry("400x250")   # Width x Height

# Function to display message
def show_message():
    name = entry.get()
    label_result.config(text=f"Hello, {name}!")

# Label
label = tk.Label(root, text="Enter your name:", font=("Arial", 12))
label.pack(pady=10)

# Entry box
entry = tk.Entry(root, width=30)
entry.pack(pady=5)

# Button
button = tk.Button(root, text="Submit", command=show_message)
button.pack(pady=10)

# Result label
label_result = tk.Label(root, text="", font=("Arial", 12), fg="blue")
label_result.pack(pady=10)

# Run the application
root.mainloop()

