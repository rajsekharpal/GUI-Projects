from tkinter import*
from tkinter.ttk import Combobox
from tkinter import messagebox
import openpyxl,xlrd
from openpyxl import Workbook
import pathlib
import tkinter as tk

root = tk.Tk()
root.title("Data Entry")
root.geometry('700x400+300+200')
root.resizable(False,False)
root.configure(bg="#000000" )

file = pathlib.Path('Data.xlsx')
if file.exists():
    pass
else:
    file = Workbook()
    sheet = file.active
    sheet['A1'] = 'Full Name'
    sheet['B1'] = 'phoneNumber'
    sheet['C1'] = 'Age'
    sheet['D1'] = 'Gender'
    sheet['E1'] = 'Address'

    file.save('Data.xlsx')


#fucntions
def clear():
    name.set(' ')
    contact.set(' ')
    age.set(' ')
    addressEntry.delete(1.0,END)

def Submit():
    getname = name.get()
    getcontact = contact.get()
    getage =age.get()
    address = addressEntry.get(1.0,END)
    gender = gender_combobox.get()

    file = openpyxl.load_workbook('DATA.xlsx')
    sheet = file.active
    sheet.cell(column=1,row=sheet.max_row+1,value=getname)
    sheet.cell(column=2,row=sheet.max_row,value=getcontact)
    sheet.cell(column=3,row=sheet.max_row,value=getage)
    sheet.cell(column=4,row=sheet.max_row,value=gender)
    sheet.cell(column=5,row=sheet.max_row,value=address)
    
    file.save('Data.xlsx')
    messagebox.showinfo('info','Details added Successfully')

    clear()

    # print(getname)
    # print(getcontact)
    # print(getage)
    # print(address)





#icons
icon_pic = PhotoImage(file=r'C:\Users\rajse\OneDrive\Desktop\project\DataEntryApp\icon.png')
root.iconphoto(False,icon_pic)

#heading
Label(root,text= 'Fill out this form',bg="#000000",fg="#FFFFFF",font=('arial',20,'bold')).place(x=20,y=20)

# Labeling
Label(root,text='Name',font=13,bg="#000000",fg="#FFFFFF",).place(x=50,y=100)
Label(root,text='Contact no.',font=13,bg="#000000",fg="#FFFFFF",).place(x=50,y=150)
Label(root,text='Age',font=13,bg="#000000",fg="#FFFFFF",).place(x=50,y=200)
Label(root,text='Gender',font=13,bg="#000000",fg="#FFFFFF",).place(x=400,y=200)
Label(root,text='Address',font=13,bg="#000000",fg="#FFFFFF",).place(x=50,y=250)

# Entry
name = StringVar()
contact = StringVar()
age = StringVar()

nameEntry = Entry(root,textvariable=name,width=40,bd=2,font=13,bg="#ED5454")
contactEntry = Entry(root,textvariable=contact,width=40,bd=2,font=13,bg="#ED5454")
ageEntry = Entry(root,textvariable=age,width=13,bd=2,font=13,bg="#ED5454")


#gender
gender_combobox =Combobox(root,values=['male','female','other'],font ='arial 15',state='r',width=9)
gender_combobox.place(x=500,y=200)
gender_combobox.set('Male')

#Adddress
addressEntry = Text(root,width=50,height=4,bd = 2)



nameEntry.place(x=180,y=100)
ageEntry.place(x=180,y=200)
contactEntry.place(x=180,y=150)
addressEntry.place(x=180,y=250)

Button(root,text= "Submit",bg="#DF5F5F",fg="#FFFFFF",width=13,height=2,command = Submit).place(x=180,y=330)
Button(root,text= "Clear response",bg="#DF5F5F",fg="#FFFFFF",width=13,height=2,command= clear).place(x=320,y=330)
Button(root,text= "Exit",bg="#DF5F5F",fg="#FFFFFF",width=13,height=2,command=lambda:root.destroy()).place(x=460,y=330)

root.mainloop()
