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

def evall():
    global x
    operands=[]
    operators=[]
    i=0
    while(i<len(x)):
        if(x[i].isdigit()):
            d=x[i]
            while(i+1<len(x) and x[i+1].isdigit()):
                i=i+1
                d+=x[i]
            
            operands.append(d)
        elif(x[i]=='+' or x[i]=='-'or x[i]=='*'or x[i]=='/'):
            if(len(operators)==0):
                operators.append(x[i])
            else:
                while(len(operators)>0 and precedence(operators[-1])>=precedence(x[i])):
                    ch=operators.pop()
                    x1=float(operands.pop())
                    x2=float(operands.pop())
                    if(ch=='+'):
                        result=x2+x1
                    elif(ch=='-'):
                        result=x2-x1
                    elif(ch=='*'):
                        result=x2*x1
                    else:
                        result=x2/x1
                    operands.append(str(result))
                operators.append(x[i])
        i=i+1
    while(len(operators)>0):
        ch=operators.pop()
        x1=float(operands.pop())
        x2=float(operands.pop())
        if(ch=='+'):
            result=x2+x1
        elif(ch=='-'):
            result=x2-x1
        elif(ch=='*'):
            result=x2*x1
        else:
            if(x1==0):
                l1.config(text="Cannot divide by zero")
                x=""
            else:
                result=x2/x1
            
        operands.append(str(result))
    l1.config(text=operands[-1])
def precedence(a):
    if(a=='+' or a=='-'):
        return 1
    else:
        return 2
    
    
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
bE = Button(root, text="ENTER", font=btn_font,command=evall)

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
