from tkinter import *
from tkinter import ttk
import tkinter as tk

root = Tk()
container_form= ttk.Frame(root, padding=10, border=1, height=60, width=60)
container_form.pack()
label_name= ttk.Label(container_form, text="Name")
label_name.pack(pady=5, anchor="w")
input_name=ttk.Entry(container_form)
input_name.pack(pady=5)
label_password= ttk.Label(container_form, text="Password")
label_password.pack(pady=5, anchor="w")
input_password=ttk.Entry(container_form, show="*")
input_password.pack(pady=5)
def tombol_click():
    name=input_name.get()
    password=input_password.get()
    modal=tk.Toplevel(root)
    modal.title("hello")
    modal.geometry("300x150")
    modal.transient(root)
    modal.grab_set()
    isi=f'nama anda: {name} dan password: {password}'
    label_isi=ttk.Label(modal, text=isi, justify="center")
    label_isi.pack(expand=True, pady=10, padx=10)
button_submit=ttk.Button(container_form, width=20, text="submit", command=tombol_click)
button_submit.pack(pady=5)


root.mainloop()
