#!/usr/bin/env python3
# nds_calculator.py
import tkinter as tk
from tkinter import ttk, messagebox

def parse_number(s):
    s = s.strip().replace(' ', '').replace(',', '.')
    if s == '':
        raise ValueError("Пустая строка")
    return float(s)

def format_money(x):
    # format with space as thousand separator and comma as decimal separator
    s = f"{x:,.2f}"
    return s.replace(",", " ").replace(".", ",")

def add_vat():
    try:
        base = parse_number(entry_amount.get())
        rate = parse_number(entry_rate.get()) / 100.0
        result = base * (1 + rate)
        lbl_result['text'] = f"Сумма с НДС: {format_money(result)} руб."
    except Exception as e:
        messagebox.showerror("Ошибка", f"Неверный ввод: {e}")

def extract_vat():
    try:
        total = parse_number(entry_amount.get())
        rate = parse_number(entry_rate.get()) / 100.0
        vat = total * rate / (1 + rate)
        lbl_result['text'] = f"НДС: {format_money(vat)} руб."
    except Exception as e:
        messagebox.showerror("Ошибка", f"Неверный ввод: {e}")

def remove_vat():
    try:
        total = parse_number(entry_amount.get())
        rate = parse_number(entry_rate.get()) / 100.0
        base = total / (1 + rate)
        lbl_result['text'] = f"Сумма без НДС: {format_money(base)} руб."
    except Exception as e:
        messagebox.showerror("Ошибка", f"Неверный ввод: {e}")

def clear_all():
    entry_amount.delete(0, tk.END)
    entry_rate.delete(0, tk.END)
    entry_rate.insert(0, "20")
    lbl_result['text'] = ""

root = tk.Tk()
root.title("Калькулятор НДС")
root.geometry("380x230")
root.resizable(False, False)

frm = ttk.Frame(root, padding=12)
frm.pack(fill=tk.BOTH, expand=True)

ttk.Label(frm, text="Сумма (введите число):").grid(column=0, row=0, sticky="w")
entry_amount = ttk.Entry(frm, width=22)
entry_amount.grid(column=1, row=0, sticky="w")
entry_amount.focus()

ttk.Label(frm, text="Ставка НДС (%):").grid(column=0, row=1, sticky="w", pady=(8,0))
entry_rate = ttk.Entry(frm, width=10)
entry_rate.grid(column=1, row=1, sticky="w", pady=(8,0))
entry_rate.insert(0, "20")

btn_frame = ttk.Frame(frm)
btn_frame.grid(column=0, row=2, columnspan=2, pady=(12,0))

btn_add = ttk.Button(btn_frame, text="Добавить НДС", command=add_vat)
btn_add.grid(column=0, row=0, padx=4)

btn_extract = ttk.Button(btn_frame, text="Выделить НДС", command=extract_vat)
btn_extract.grid(column=1, row=0, padx=4)

btn_remove = ttk.Button(btn_frame, text="Очистить от НДС", command=remove_vat)
btn_remove.grid(column=2, row=0, padx=4)

btn_clear = ttk.Button(frm, text="Сброс", command=clear_all)
btn_clear.grid(column=0, row=3, columnspan=2, pady=(10,0))

lbl_result = ttk.Label(frm, text="", font=("Segoe UI", 10))
lbl_result.grid(column=0, row=4, columnspan=2, pady=(10,0))

# keyboard shortcuts
root.bind('<Return>', lambda e: add_vat())
root.bind('<Escape>', lambda e: clear_all())

root.mainloop()
