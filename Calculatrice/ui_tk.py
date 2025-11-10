# ui_tk.py
import tkinter as tk
from tkinter import ttk
from core import calcul

class CalculatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Calculatrice")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg="black", padx=10, pady=10)

        self.display = tk.StringVar(value="")
        self.acc = None   # float | None
        self.op = None    # str | None

        self._build_ui()

        # Capture les touches même si le focus bouge
        self.root.bind_all("<Key>", self.on_key)

    def _build_ui(self) -> None:
        # Styles
        style = ttk.Style()
        style.configure("TButton", font=("Segoe UI", 16), padding=10)

        # Champ d'affichage
        self.entry = tk.Entry(
            self.root,
            textvariable=self.display,
            justify="right",
            font=("Segoe UI", 24, "bold"),
            bg="black",
            fg="white",
            readonlybackground="black",  # Force le fond noir en mode readonly
            insertbackground="white",
            relief="flat",
            bd=5,
            state="readonly"  # Empêche la saisie directe dans l'Entry
        )
        self.entry.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=8, pady=8)
        self.entry.focus_set()

        # Boutons
        layout = [
            ("7", self.on_digit), ("8", self.on_digit), ("9", self.on_digit), ("/", self.on_op),
            ("4", self.on_digit), ("5", self.on_digit), ("6", self.on_digit), ("*", self.on_op),
            ("1", self.on_digit), ("2", self.on_digit), ("3", self.on_digit), ("-", self.on_op),
            ("C", self.on_clear), ("0", self.on_digit), (".", self.on_dot),  ("+", self.on_op),
        ]

        r, c = 1, 0
        for label, handler in layout:
            btn = tk.Button(
                self.root,
                text=label,
                command=lambda l=label, h=handler: h(l),
                bg="#222222",
                fg="white",
                font=("Segoe UI", 18, "bold"),
                relief="flat",
                activebackground="#444444",
                activeforeground="white"
            )
            btn.grid(row=r, column=c, sticky="nsew", padx=4, pady=4)
            c += 1
            if c == 4:
                r += 1
                c = 0

        # Bouton "=" pleine largeur
        eq_btn = tk.Button(
            self.root,
            text="=",
            command=lambda: self.on_equals("="),
            bg="#0078D7",
            fg="white",
            font=("Segoe UI", 20, "bold"),
            relief="flat",
            activebackground="#339CFF",
            activeforeground="white"
        )
        eq_btn.grid(row=r, column=0, columnspan=4, sticky="nsew", padx=4, pady=6)

        # Grille responsive
        for i in range(4):
            self.root.grid_columnconfigure(i, weight=1)
        for i in range(r + 1):
            self.root.grid_rowconfigure(i, weight=1)

    # ---- Callbacks UI ----
    def on_digit(self, d: str) -> None:
        self.display.set(self.display.get() + d)
        self.entry.focus_set()

    def on_dot(self, _dot: str) -> None:
        cur = self.display.get()
        if "." not in (cur.split()[-1] if cur else ""):
            self.display.set(cur + ".")
        self.entry.focus_set()

    def on_op(self, op: str) -> None:
        try:
            cur = float(self.display.get()) if self.display.get() else 0.0
            if self.acc is None:
                self.acc, self.op = cur, op
            else:
                self.acc = calcul(self.acc, self.op, cur)
                self.op = op
            self.display.set("")
        except Exception:
            self.display.set("Erreur")
            self.acc, self.op = None, None
        finally:
            self.entry.focus_set()

    def on_equals(self, _eq: str) -> None:
        try:
            cur = float(self.display.get()) if self.display.get() else 0.0
            if self.acc is not None and self.op is not None:
                res = calcul(self.acc, self.op, cur)
                self.display.set(self._fmt(res))
                self.acc, self.op = None, None
        except ZeroDivisionError:
            self.display.set("Div/0")
            self.acc, self.op = None, None
        except Exception:
            self.display.set("Erreur")
            self.acc, self.op = None, None
        finally:
            self.entry.focus_set()

    def on_clear(self, _c: str) -> None:
        self.display.set("")
        self.acc, self.op = None, None
        self.entry.focus_set()

    def on_key(self, event: tk.Event) -> None:
        ch = event.char
        if ch.isdigit():
            self.on_digit(ch)
        elif ch in "+-*/":
            self.on_op(ch)
        elif ch == ".":
            self.on_dot(".")
        elif event.keysym in ("Return", "KP_Enter"):
            self.on_equals("=")
        elif event.keysym in ("Escape",):
            self.on_clear("C")
        elif event.keysym in ("BackSpace",):
            self.display.set(self.display.get()[:-1])

    # ---- util ----
    def _fmt(self, x: float) -> str:
        s = f"{x:.8f}".rstrip("0").rstrip(".")
        return s or "0"

if __name__ == "__main__":
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()