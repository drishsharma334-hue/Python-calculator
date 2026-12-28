import tkinter as tk

# Create main window
root = tk.Tk()
root.title("My Python Calculator")
root.geometry("400x450")
root.resizable(False, False)

# Heading
heading = tk.Label(
    root,
    text="MY CALCULATOR",
    font=("Arial", 20, "bold")
)
heading.pack(pady=15)

# First number
label1 = tk.Label(root, text="Enter first number:")
label1.pack()

entry1 = tk.Entry(root, font=("Arial", 14))
entry1.pack(pady=5)

# Second number
label2 = tk.Label(root, text="Enter second number:")
label2.pack()

entry2 = tk.Entry(root, font=("Arial", 14))
entry2.pack(pady=5)

# Result display
result_label = tk.Label(
    root,
    text="Result: ",
    font=("Arial", 16, "bold")
)
result_label.pack(pady=20)


# Function to get numbers
def get_numbers():
    num1 = float(entry1.get())
    num2 = float(entry2.get())
    return num1, num2


# Addition
def add():
    try:
        num1, num2 = get_numbers()
        result = num1 + num2
        result_label.config(text="Result: " + str(result))
    except ValueError:
        result_label.config(text="Please enter valid numbers!")


# Subtraction
def subtract():
    try:
        num1, num2 = get_numbers()
        result = num1 - num2
        result_label.config(text="Result: " + str(result))
    except ValueError:
        result_label.config(text="Please enter valid numbers!")


# Multiplication
def multiply():
    try:
        num1, num2 = get_numbers()
        result = num1 * num2
        result_label.config(text="Result: " + str(result))
    except ValueError:
        result_label.config(text="Please enter valid numbers!")


# Division
def divide():
    try:
        num1, num2 = get_numbers()

        if num2 == 0:
            result_label.config(text="Cannot divide by zero!")
        else:
            result = num1 / num2
            result_label.config(text="Result: " + str(result))

    except ValueError:
        result_label.config(text="Please enter valid numbers!")


# Operation buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

button1 = tk.Button(
    button_frame, text="Addition (+)",
    width=15, command=add
)
button1.grid(row=0, column=0, padx=5, pady=5)

button2 = tk.Button(
    button_frame, text="Subtraction (-)",
    width=15, command=subtract
)
button2.grid(row=0, column=1, padx=5, pady=5)

button3 = tk.Button(
    button_frame, text="Multiplication (*)",
    width=15, command=multiply
)
button3.grid(row=1, column=0, padx=5, pady=5)

button4 = tk.Button(
    button_frame, text="Division (/)",
    width=15, command=divide
)
button4.grid(row=1, column=1, padx=5, pady=5)


# Clear function
def clear():
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    result_label.config(text="Result: ")


# Clear button
clear_button = tk.Button(
    root,
    text="CLEAR",
    width=15,
    command=clear
)
clear_button.pack(pady=15)


# Run application
root.mainloop()
