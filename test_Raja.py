import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os
from tkinter import ttk

def build_main_window(title, menu):
    """
    menu: list of (button_text, callback(root)).
    Returns root (call root.mainloop()).
    """
    root = tk.Tk()
    root.title(title)
    root.attributes("-fullscreen", True)
    root.bind("<Escape>", lambda e: root.attributes("-fullscreen", False))
    tk.Frame(root, bg=HDR, height=80).pack(fill="x")
    tk.Label(root, text=title, bg=HDR, fg=TXT, font=FH).place(
        relx=0.5, y=40, anchor="center")
    c = tk.Frame(root, bg=BG)
    c.pack(expand=True)
    for text, cb in menu:
        create_button(c, text, lambda cb=cb: cb(root))
    create_button(c, "Exit", root.destroy)
    return root