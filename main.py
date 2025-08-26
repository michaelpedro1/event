import tkinter as tk
from tkinter import messagebox

def message():
    messagebox.showinfo('Notice','you just clickes a button !')

root=tk.Tk()
root.title('event handling')
root.geometry('300x300')

label=tk.Label(root,text='click the button below')
label.pack(pady=10)


button=tk.Button(root, text='click me', command=message)
button.pack(pady=10)

def download():
    messagebox.showinfo('Notice','download almost complete')

button1=tk.Button(root, text='download', command=download)
button1.pack(pady=10)    

root.mainloop() 
