import tkinter as tk
from tkinter import messagebox

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simple Calculator")
        self.resizable(False, False)
        self.configure(padx=10, pady=10)

        # Expression string
        self.expr = tk.StringVar(value="")

        # Display
        self.display = tk.Entry(self, textvariable=self.expr, font=("Segoe UI", 20),
                                justify="right", bd=8, relief="sunken")
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew", ipady=8)

        # Buttons layout
        btns = [
            ("C",  1, 0), ("⌫", 1, 1), ("÷", 1, 2), ("×", 1, 3),
            ("7",  2, 0), ("8", 2, 1), ("9", 2, 2), ("-", 2, 3),
            ("4",  3, 0), ("5", 3, 1), ("6", 3, 2), ("+", 3, 3),
            ("1",  4, 0), ("2", 4, 1), ("3", 4, 2), ("=", 4, 3),
            ("0",  5, 0), (".", 5, 1)
        ]

        # Make columns uniform
        for c in range(4):
            self.grid_columnconfigure(c, weight=1, uniform="col")
        for r in range(1, 6):
            self.grid_rowconfigure(r, weight=1, uniform="row")

        # Create buttons
        for (text, r, c) in btns:
            if text == "=":
                btn = tk.Button(self, text=text, font=("Segoe UI", 16), command=self.calculate)
            elif text == "C":
                btn = tk.Button(self, text=text, font=("Segoe UI", 16), command=self.clear)
            elif text == "⌫":
                btn = tk.Button(self, text=text, font=("Segoe UI", 16), command=self.backspace)
            else:
                btn = tk.Button(self, text=text, font=("Segoe UI", 16),
                                command=lambda t=text: self.press(t))
            # Wider 0 button
            if text == "0":
                btn.grid(row=r, column=c, columnspan=2, sticky="nsew", padx=3, pady=3, ipady=8)
            else:
                btn.grid(row=r, column=c, sticky="nsew", padx=3, pady=3, ipady=8)

        # Keyboard bindings
        self.bind_all("<Key>", self.on_key)

    def press(self, char):
        # Map pretty symbols to Python operators
        if char == "×":
            char = "*"
        elif char == "÷":
            char = "/"

        cur = self.expr.get()

        # Avoid two operators in a row (basic guard)
        if char in "+-*/" and (not cur or cur[-1] in "+-*/"):
            # Allow leading minus for negative numbers
            if not cur and char == "-":
                self.expr.set("-")
            elif cur and cur[-1] in "+-*/" and char != "-":
                self.expr.set(cur[:-1] + char)
            return
        self.expr.set(cur + char)

    def clear(self):
        self.expr.set("")

    def backspace(self):
        self.expr.set(self.expr.get()[:-1])

    def calculate(self):
        s = self.expr.get().strip()
        if not s:
            return
        # Replace UI symbols if the user typed them
        s = s.replace("×", "*").replace("÷", "/")
        try:
            # Evaluate safely: only numbers, operators, and dot allowed
            if not all(ch.isdigit() or ch in "+-*/.() " for ch in s):
                raise ValueError("Invalid character")
            # Prevent leading zeros issues like 01 (Python allows, but okay)
            result = eval(s)  # For a simple local app this is fine
            self.expr.set(str(result))
        except ZeroDivisionError:
            messagebox.showerror("Math Error", "Division by zero is undefined.")
        except Exception:
            messagebox.showerror("Input Error", "Please enter a valid expression.")

    def on_key(self, event):
        k = event.keysym
        ch = event.char

        if k in ("Return", "KP_Enter", "equal") and event.state & 0 == 0:
            self.calculate()
            return "break"
        if k in ("BackSpace",):
            self.backspace()
            return "break"
        if k in ("Escape",):
            self.clear()
            return "break"

        # Accept digits and operators from keyboard
        if ch in "0123456789.+-*/":
            self.press(ch)
            return "break"

if __name__ == "__main__":
    Calculator().mainloop()
