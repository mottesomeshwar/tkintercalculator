import tkinter as tk
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("350x400")

        self.expression = ""
        self.input_text = tk.StringVar()

        self.create_display()
        self.create_buttons()

    def create_display(self):
        frame = tk.Frame(self.root)
        frame.pack()

        entry = tk.Entry(
            frame, textvariable=self.input_text,
            font=("Arial", 18), justify="right", width=22
        )
        entry.pack(pady=10)

    def create_buttons(self):
        frame = tk.Frame(self.root)
        frame.pack()

        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
            ('sin', 5, 0), ('cos', 5, 1), ('tan', 5, 2)
        ]

        for text, row, col in buttons:
            if text == '=':
                btn = tk.Button(frame, text=text, width=6, height=2,
                                command=self.calculate)
            elif text in ('sin', 'cos', 'tan'):
                btn = tk.Button(frame, text=text, width=6, height=2,
                                command=lambda t=text: self.trig_function(t))
            else:
                btn = tk.Button(frame, text=text, width=6, height=2,
                                command=lambda t=text: self.press(t))
            btn.grid(row=row, column=col, padx=2, pady=2)

        tk.Button(frame, text='C', width=26, height=2,
                  command=self.clear).grid(row=6, column=0, columnspan=4)

    def press(self, value):
        self.expression += value
        self.input_text.set(self.expression)

    def calculate(self):
        try:
            result = eval(self.expression)
            self.expression = str(result)
            self.input_text.set(self.expression)
        except:
            self.input_text.set("Error")
            self.expression = ""

    def trig_function(self, func):
        try:
            value = float(self.expression)
            radians = math.radians(value)

            if func == "sin":
                result = math.sin(radians)
            elif func == "cos":
                result = math.cos(radians)
            elif func == "tan":
                result = math.tan(radians)

            self.expression = str(round(result, 6))
            self.input_text.set(self.expression)
        except:
            self.input_text.set("Error")
            self.expression = ""

    def clear(self):
        self.expression = ""
        self.input_text.set("")


root = tk.Tk()
Calculator(root)
root.mainloop()
