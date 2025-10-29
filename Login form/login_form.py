import tkinter
from tkinter import messagebox

window = tkinter.Tk()
window.title('Login Form')
window.geometry('300x400')
window.config(bg='#353839')
# window.resizable(False,False)

frame = tkinter.Frame(bg= '#353839')


def login():
    username = 'Raj Sekhar pal'
    password = '12345'
    if username_entry.get() == username and password_Entry.get()== password:
        messagebox.showinfo(title='Login status ',message='Logged in Sucessfully')
    else:
        messagebox.showerror(title='Error',message='Invalid password')
# Creating widgets
login_label = tkinter.Label(frame,text='Login',bg='#353839',fg ='#84E8F6',font=('arial',20,'bold'))
username_label = tkinter.Label(frame,text='Username',bg ='#353839',fg='#84E8F6',font=('arial',16))
username_entry = tkinter.Entry(frame)
password_label = tkinter.Label(frame,text='Password',bg= '#353839',fg="#84E8F6",font=('arial',16))
password_Entry = tkinter.Entry(frame,show='*')
login_button = tkinter.Button(frame,text='Login',bg='#84E8F6',fg="#8F09F6",font=('arial',12),command=login)



# placing widgets
login_label.grid(row=0,column=0,columnspan=2,sticky='news',pady=40)
username_label.grid(row=1,column=0,padx=10)
username_entry.grid(row=1,column=1,pady=20)
password_label.grid(row=2,column=0,padx=10)
password_Entry.grid(row=2,column=1)
login_button.grid(row=3,column=0,columnspan=2,pady=30)

frame.pack()

window.mainloop()