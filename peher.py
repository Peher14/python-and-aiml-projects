from tkinter import *

root = Tk()
root.geometry("400x600")

# Display label on row 0, spanning all 4 columns
l1 = Label(root, text="ANS", font=("Arial", 24), anchor="e", bg="white")
l1.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

# Buttons with larger font
btn_font = ("Arial", 18)

x=""
def press(value):
    global x
    x+=str(value)
    l1.config(text=x)
def onac():
    global x
    x=""
    l1.config(text=x)
def enter():
    global x
    try:
        ans=str(eval(x))
        l1.config(text=ans)
        x=ans
    except ZeroDivisionError:
        l1.config("Cannot divide by zero")
        x=""
    except Exception:
        l1.config(text="Error")
        x=""
    
    
b1 = Button(root, text="1", font=btn_font,command=lambda:press("1"))
b2 = Button(root, text="2", font=btn_font,command=lambda:press("2"))
b3 = Button(root, text="3", font=btn_font,command=lambda:press("3"))
bAC = Button(root, text="AC", font=btn_font,command=onac)

b4 = Button(root, text="4", font=btn_font,command=lambda:press("4"))
b5 = Button(root, text="5", font=btn_font,command=lambda:press("5"))
b6 = Button(root, text="6", font=btn_font,command=lambda:press("6"))
bp = Button(root, text="+", font=btn_font,command=lambda:press("+"))

b7 = Button(root, text="7", font=btn_font,command=lambda:press("7"))
b8 = Button(root, text="8", font=btn_font,command=lambda:press("8"))
b9 = Button(root, text="9", font=btn_font,command=lambda:press("9"))
bm = Button(root, text="-", font=btn_font,command=lambda:press("-"))

bX = Button(root, text="X", font=btn_font,command=lambda:press("*"))
b0 = Button(root, text="0", font=btn_font,command=lambda:press("0"))
bd = Button(root, text="/", font=btn_font,command=lambda:press("/"))
bE = Button(root, text="ENTER", font=btn_font,command=enter)

# Place buttons in rows 1 to 4 and stretch to cell edges (sticky="nsew")
b1.grid(row=1, column=0, sticky="nsew")
b2.grid(row=1, column=1, sticky="nsew")
b3.grid(row=1, column=2, sticky="nsew")
bAC.grid(row=1, column=3, sticky="nsew")

b4.grid(row=2, column=0, sticky="nsew")
b5.grid(row=2, column=1, sticky="nsew")
b6.grid(row=2, column=2, sticky="nsew")
bp.grid(row=2, column=3, sticky="nsew")

b7.grid(row=3, column=0, sticky="nsew")
b8.grid(row=3, column=1, sticky="nsew")
b9.grid(row=3, column=2, sticky="nsew")
bm.grid(row=3, column=3, sticky="nsew")

bX.grid(row=4, column=0, sticky="nsew")
b0.grid(row=4, column=1, sticky="nsew")
bd.grid(row=4, column=2, sticky="nsew")
bE.grid(row=4, column=3, sticky="nsew")

# Make all 5 rows and 4 columns expand equally to fill the window
for i in range(5):
    root.rowconfigure(i, weight=1, uniform="row")
for j in range(4):
    root.columnconfigure(j, weight=1, uniform="col")


root.mainloop()
