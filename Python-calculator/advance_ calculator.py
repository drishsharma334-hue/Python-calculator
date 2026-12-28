import tkinter as tk

root = tk.Tk()
root.title("Advanced Calculator")
root.geometry("350x500")
root.resizable(False, False)
root.configure(bg="#202124")

display_var = tk.StringVar(value="0")

first_number = None
operator = None
start_new = True

# Display
display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 28),
    justify="right",
    state="readonly",
    readonlybackground="#303134",
    fg="white",
    bd=0
)
display.pack(fill="x", padx=15, pady=20, ipady=15)


# Number function
def press_number(number):
    global start_new

    current = display_var.get()

    if start_new or current == "0":
        display_var.set(number)
        start_new = False
    else:
        display_var.set(current + number)


# Decimal function
def press_decimal():
    global start_new

    if start_new:
        display_var.set("0.")
        start_new = False
    elif "." not in display_var.get():
        display_var.set(display_var.get() + ".")


# Operator function
def press_operator(op):
    global first_number, operator, start_new

    try:
        current = float(display_var.get())

        if operator is not None and not start_new:
            calculate()

            if operator is None:
                return

            current = float(display_var.get())

        first_number = current
        operator = op
        start_new = True

    except ValueError:
        clear()


# Calculation function
def calculate():
    global first_number, operator, start_new

    if first_number is None or operator is None:
        return

    second_number = float(display_var.get())

    if operator == "+":
        result = first_number + second_number

    elif operator == "-":
        result = first_number - second_number

    elif operator == "*":
        result = first_number * second_number

    elif operator == "/":
        if second_number == 0:
            display_var.set("Cannot divide by zero")
            first_number = None
            operator = None
            start_new = True
            return

        result = first_number / second_number

    display_var.set(str(result))

    first_number = None
    operator = None
    start_new = True


# Clear function
def clear():
    global first_number, operator, start_new

    display_var.set("0")
    first_number = None
    operator = None
    start_new = True


# Backspace function
def backspace():
    global start_new

    if start_new:
        return

    current = display_var.get()

    if len(current) > 1:
        display_var.set(current[:-1])
    else:
        display_var.set("0")
        start_new = True


# Create separate button frame
button_frame = tk.Frame(root, bg="#202124")
button_frame.pack(fill="both", expand=True, padx=10, pady=10)

# Button layout
buttons = [
    ["C", "⌫", "/", "*"],
    ["7", "8", "9", "-"],
    ["4", "5", "6", "+"],
    ["1", "2", "3", "="],
    ["0", ".", "", ""]
]

# Create buttons inside button_frame
for r, row in enumerate(buttons):

    for c, value in enumerate(row):

        if value == "":
            continue

        if value == "C":
            command = clear
        elif value == "⌫":
            command = backspace
        elif value == "=":
            command = calculate
        elif value in ["+", "-", "*", "/"]:
            command = lambda x=value: press_operator(x)
        elif value == ".":
            command = press_decimal
        else:
            command = lambda x=value: press_number(x)

        button = tk.Button(
            button_frame,
            text=value,
            font=("Arial", 18, "bold"),
            command=command,
            bg="#3c4043",
            fg="white",
            activebackground="#5f6368",
            activeforeground="white",
            bd=0
        )

        button.grid(
            row=r,
            column=c,
            sticky="nsew",
            padx=4,
            pady=4
        )

# Configure button frame
for i in range(4):
    button_frame.grid_columnconfigure(i, weight=1)

for i in range(5):
    button_frame.grid_rowconfigure(i, weight=1)

root.mainloop()
