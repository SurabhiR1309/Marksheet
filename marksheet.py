# 5 subject total and percentage
from tkinter import *
x=Tk()
x.geometry("250x250")

addans = StringVar()
perans=StringVar()

def addition():
    val1 = int(a.get())
    val2 = int(b.get())
    val3=int(c.get())
    val4=int(d.get())
    val5=int(e.get())
    ans = val1 + val2+val3+val4+val5
    addans.set(ans)
    per=ans/5
    perans.set(per)

marks1=Label(x,text="Marks1")
marks1.grid(row=0, column=0)

a=Entry(x)
a.grid(row=0,column=1)

marks2=Label(x,text="Marks2")
marks2.grid(row=1, column=0)

b=Entry(x)
b.grid(row=1,column=1)

marks3=Label(x,text="Marks3")
marks3.grid(row=2, column=0)

c=Entry(x)
c.grid(row=2,column=1)

marks4=Label(x,text="Marks4")
marks4.grid(row=3, column=0)

d=Entry(x)
d.grid(row=3,column=1)

marks5=Label(x,text="Marks5")
marks5.grid(row=4, column=0)

e=Entry(x)
e.grid(row=4,column=1)

submit=Button(x,text="Submit",command=addition)
submit.grid(row=5,column=1)

total=Label(x,text="Total")
total.grid(row=6,column=0)

total=Label(x,textvariable=addans)
total.grid(row=6,column=1)

percentage=Label(x,text="Percentage")
percentage.grid(row=7,column=0)

percentage=Label(x,textvariable=perans)
percentage.grid(row=7,column=1)

x.mainloop()
