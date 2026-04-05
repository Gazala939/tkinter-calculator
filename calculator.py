from tkinter import *
import math

class Calculator:
    
    def getandreplace(self):
        self.expression = self.e.get()
        self.newtext = self.expression.replace('x', '*')

    def equals(self):
        self.getandreplace()
        try:
            self.value = eval(self.newtext)
            self.e.delete(0, END)
            self.e.insert(0, self.value)
        except:
            self.e.delete(0, END)
            self.e.insert(0, 'Invalid Input!')

    def clearall(self):
        self.e.delete(0, END)

    def clear1(self):
        text = self.e.get()
        self.e.delete(0, END)
        self.e.insert(0, text[:-1])   # remove last char

    def action(self, value):
        self.e.insert(END, value)

    def __init__(self, master):
        master.title("Calculator")

        self.e = Entry(master)
        self.e.grid(row=0, column=0, columnspan=6)

        # Buttons
        Button(master, text="=", width=10, command=self.equals).grid(row=4, column=4, columnspan=2)

        Button(master, text="AC", command=self.clearall).grid(row=1, column=4)
        Button(master, text="C", command=self.clear1).grid(row=1, column=5)

        Button(master, text="+", command=lambda:self.action('+')).grid(row=4, column=3)
        Button(master, text="-", command=lambda:self.action('-')).grid(row=3, column=3)
        Button(master, text="*", command=lambda:self.action('*')).grid(row=2, column=3)
        Button(master, text="/", command=lambda:self.action('/')).grid(row=1, column=3)

        # Numbers
        for i in range(10):
            Button(master, text=str(i), command=lambda x=i:self.action(x)).grid(row=1 + i//3, column=i%3)

window = Tk()
Calculator(window)
window.mainloop()