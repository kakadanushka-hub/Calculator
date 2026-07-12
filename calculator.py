# Simple Beginner-Level Calculator App in Python using Tkinter
import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Tkinter Calculator")
        self.root.geometry("360x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#2c3e50")

        self.expression = ""
        self.display_var = tk.StringVar()
        self.display_var.set("0")

        self.create_display()
        self.create_buttons()

    def create_display(self):
        display_frame = tk.Frame(self.root, bg="#2c3e50", padx=10, pady=15)
        display_frame.pack(fill=tk.BOTH, expand=True)

        self.display = tk.Entry(
            display_frame,
            textvariable=self.display_var,
            font=("Helvetica", 24, "bold"),
            bd=0,
            bg="#34495e",
            fg="#ffffff",
            justify="right",
            highlightthickness=2,
            highlightbackground="#2c3e50",
            highlightcolor="#3498db"
        )
        self.display.pack(fill=tk.BOTH, expand=True, ipady=12)

    def create_buttons(self):
        button_frame = tk.Frame(self.root, bg="#2c3e50", padx=10, pady=10)
        button_frame.pack(fill=tk.BOTH, expand=True)

        for i in range(5):
            button_frame.rowconfigure(i, weight=1)
        for i in range(4):
            button_frame.columnconfigure(i, weight=1)

        buttons = [
            ('C', 0, 0, '#e74c3c'), ('(', 0, 1, '#95a5a6'), (')', 0, 2, '#95a5a6'), ('÷', 0, 3, '#f39c12'),
            ('7', 1, 0, '#34495e'), ('8', 1, 1, '#34495e'), ('9', 1, 2, '#34495e'), ('×', 1, 3, '#f39c12'),
            ('4', 2, 0, '#34495e'), ('5', 2, 1, '#34495e'), ('6', 2, 2, '#34495e'), ('-', 2, 3, '#f39c12'),
            ('1', 3, 0, '#34495e'), ('2', 3, 1, '#34495e'), ('3', 3, 2, '#34495e'), ('+', 3, 3, '#f39c12'),
            ('0', 4, 0, '#34495e'), ('.', 4, 1, '#34495e'), ('=', 4, 2, '#2ecc71', 2)
        ]

        for item in buttons:
            text, row, col, color = item[0], item[1], item[2], item[3]
            colspan = item[4] if len(item) > 4 else 1
            hover_color = self.get_hover_color(color)

            btn = tk.Button(
                button_frame,
                text=text,
                font=("Helvetica", 16, "bold"),
                bg=color,
                fg="#ffffff",
                bd=0,
                activebackground=hover_color,
                command=lambda t=text: self.on_button_click(t)
            )
            btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=4, pady=4)

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.display_var.set("0")
        elif char == '=':
            try:
                eval_expr = self.expression.replace('×', '*').replace('÷', '/')
                if "/0" in eval_expr and not any(f"/0.{i}" in eval_expr for i in range(1, 10)):
                    raise ZeroDivisionError

                allowed_chars = "0123456789+-*/(). "
                if all(c in allowed_chars for c in eval_expr):
                    result = eval(eval_expr)
                    if isinstance(result, float) and result.is_integer():
                        result = int(result)
                    elif isinstance(result, float):
                        result = round(result, 8)
                    self.expression = str(result)
                    self.display_var.set(self.expression)
            except ZeroDivisionError:
                self.display_var.set("Cannot divide by 0")
                self.expression = ""
            except Exception:
                self.display_var.set("Error")
                self.expression = ""
        else:
            if self.display_var.get() == "0" and char.isdigit():
                self.expression = char
            elif self.display_var.get() == "0" and char in ['+', '-', '×', '÷']:
                self.expression = "0" + char
            else:
                self.expression += char
            self.display_var.set(self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()