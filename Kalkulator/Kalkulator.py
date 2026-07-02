import tkinter
from tkinter import *

root = Tk()
root.title("Simply Kalkulator Cute")
root.geometry("570x600+500+110")
root.resizable(0,0)
root.configure(bg = "#2D1B4E") 

equation = ""

def clear():
    global equation
    equation = ""
    label_hasil.config(text=equation)

def show(value):
    global equation
    equation+=value
    label_hasil.config(text=equation)

def menghitung():
    global equation
    result = ""
    if equation != "":
        try:
            result  = eval(equation)
            equation = str(result) 
        except:
            result =  "error"
            equation = ""
    label_hasil.config(text=result)

label_hasil = Label(root, width=25, height=2, text="", font=("arial", 30), bg="#FFE5EC", fg="#4A154B")
label_hasil.pack(pady=10)
color_row1 = "#A881AF"
color_row2 = "#C490B3"
color_row3 = "#DEA0B8"
color_row4 = "#F0B0BC"
color_side = "#FF9999" # Warna khusus tombol operator di kanan (=, +, -, *)

Button(root, text="C", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row1, command=lambda : clear()).place(x= 10, y=110)
Button(root, text="/", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row1, command=lambda : show("/")).place(x= 150, y=110)
Button(root, text="%", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row1, command=lambda : show("%")).place(x= 290, y=110)
Button(root, text="*", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_side, command=lambda : show("*")).place(x= 430, y=110)

Button(root, text="7", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row2, command=lambda : show("7")).place(x= 10, y=205)
Button(root, text="8", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row2, command=lambda : show("8")).place(x= 150, y=205)
Button(root, text="9", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row2, command=lambda : show("9")).place(x= 290, y=205)
Button(root, text="+", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_side, command=lambda : show("+")).place(x= 430, y=205)

Button(root, text="4", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row3, command=lambda : show("4")).place(x= 10, y=300)
Button(root, text="5", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row3, command=lambda : show("5")).place(x= 150, y=300)
Button(root, text="6", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row3, command=lambda : show("6")).place(x= 290, y=300)
Button(root, text="-", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_side, command=lambda : show("-")).place(x= 430, y=300)

Button(root, text="1", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row4, command=lambda : show("1")).place(x= 10, y=395)
Button(root, text="2", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row4, command=lambda : show("2")).place(x= 150, y=395)
Button(root, text="3", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row4, command=lambda : show("3")).place(x= 290, y=395)

Button(root, text="0", width=11, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row4, command=lambda : show("0")).place(x= 10, y=490)
Button(root, text=".", width=5, height=1, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = color_row4, command=lambda : show(".")).place(x= 290, y=490)

Button(root, text="=", width=5, height=3, font=("arial", 30, "bold"), bd=0, fg= "#fff" ,bg = "#FF7597", command=lambda : menghitung()).place(x= 430, y=395)

root.mainloop()