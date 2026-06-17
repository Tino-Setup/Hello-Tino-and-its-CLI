from tkinter import *
from tkinter import ttk
import sys

root = Tk(className="Hello")
root.title("Hello Tino")
frm = ttk.Frame(root, padding=50)
frm.grid()
lab = ttk.Label(frm, text="Hello Tino")
lab.grid(column=0, row=0, padx=10, pady=10)
ttk.Button(frm, text="Quit", command=root.destroy).grid(column=0, row=2, padx=10, pady=10)

def hello(name: str):
    lab.configure(text="Hello {}".format(name))

if __name__ == '__main__':
    if len(sys.argv) > 1:
        hello(sys.argv[1])
    root.mainloop()

