from tkinter import *

root = Tk()

def myClick():
    myLabel = Label(root, text="Hola " + e.get())
    myLabel.pack()


myButton = Button(root, text="Click me", padx=50 ,pady=10, command=myClick, fg="white", bg='black')
myButton.pack()

e = Entry(root, width=50)
e.insert(0, "Introduce tu nombre: ")

e.pack()

root.mainloop()