from tkinter import *

root = Tk()

barraMenu = Menu(root)

root.config(menu=barraMenu, width=300, height=300)

archivoMenu = Menu(barraMenu)

edicionMenu = Menu(barraMenu)

herramientaMenu = Menu(barraMenu)

ayudaMenu = Menu(barraMenu)

barraMenu.add_cascade(label="Archivo", menu=archivoMenu)
barraMenu.add_cascade(label="Edicion", menu=archivoMenu)
barraMenu.add_cascade(label="Herramienta", menu=archivoMenu)
barraMenu.add_cascade(label="Ayuda", menu=archivoMenu)

root.mainloop()