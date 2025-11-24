import tkinter as tk
from tkinter import *

bgcolor = "#1e1e1e"
buttoncolor = "#2c2c2c"
buttonhover = "#3d3d3d"
equalcolor =  "#0099ff"
textcolor = "#ffffff"

root = Tk()
root.title("Calculator")
root.geometry("330x510")
root.resizable(False, False)
root.configure(bg=bgcolor)

try:
    root.tk.call("tk", "scaling", 1.0)
except:
    pass


output = StringVar()
# output.set("Result will appear here")  

output_box = Label(root, textvariable=output, font=("Segoe UI", 20),
                   bg=bgcolor, fg=textcolor, height=2, anchor="e", padx=15)
output_box.pack(fill="x", padx=10, pady=(20, 10))


frame = Frame(root, bg=bgcolor)
frame.pack(pady=10)

inttostring = ""

def button_click(val):
    global inttostring
    if output.get() == "Result will appear here":
        output.set("")
    inttostring += val
    output.set(inttostring)

def clear():
    global inttostring
    inttostring = ""
    output.set("Result will appear here")

def equal():
    global inttostring
    try:
        result = str(eval(inttostring))
        output.set(result)
        inttostring = result
    except:
        output.set("Error")
        inttostring = ""


def on_enter(e):
    e.widget['background'] = buttonhover

def on_leave(e):
    e.widget['background'] = buttoncolor


def make_button(text, r, c, cmd=None, bg=buttoncolor):
    button = Button(frame, text=text, width=5, height=2,
                 font=("Segoe UI", 18), bg=bg, fg=textcolor,
                 command=cmd, relief="flat")
    button.grid(row=r, column=c, padx=6, pady=6)

    if bg != equalcolor:
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)

    return button


buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("C", 4, 2), ("+", 4, 3),
]

for (text, r, c) in buttons:
    if text == "C":
        make_button(text, r, c, cmd=clear)
    else:
        make_button(text, r, c, cmd=lambda t=text: button_click(t))

make_button("=", 5, 0, cmd=equal, bg=equalcolor).grid(columnspan=4, sticky="we", padx=6, pady=6)

root.mainloop()
