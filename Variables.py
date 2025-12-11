
from tkinter import *

import Codes
import Func

allUsers = [
    {"email": "azim.tech92@gmail.com", "password": "Qwerty!54#"},
    {"email": "masud_dev21@yahoo.com", "password": "CodeMaster2024*"},
    {"email": "random.user448@outlook.com", "password": "SkyBlue!993"},
    {"email": "demo.acc55@gmail.com", "password": "PassWord_77!"},
    {"email": "testprofile999@mail.com", "password": "StarLight#508"}
]

visible_password = False

lbl_message = Label(Codes.window, text="", fg='red', font=('comic sans ms', 16))
lbl_message.place(x=330, y=380)


lbl_login_page = Label(Codes.window,
                       text='Log in Page',
                       fg='black',
                       font=('comic sans ms', 20))
lbl_login_page.pack()

lbl_userLogin = Label(Codes.window,
                      text='User Login :',
                      fg='black',
                      font=('comic sans ms', 20))
lbl_userLogin.place(x=40, y=100)

lbl_userPassword = Label(Codes.window,
                      text='User Password :',
                      fg='black',
                      font=('comic sans ms', 20))
lbl_userPassword.place(x=40, y=200)





entry_userLogin = Entry(Codes.window,
                        fg='black',
                        font=('comic sans ms', 20))
entry_userLogin.place(x=300, y=100)

entry_userPassword = Entry(Codes.window,
                        fg='black',
                        show='*',
                        font=('comic sans ms', 20))
entry_userPassword.place(x=300, y=200)





button_showPassword = Button(Codes.window,
                             text='👀',
                             command=Func.showPassword)
button_showPassword.place(x=650, y=210)

button_login = Button(Codes.window,
                      text='log in',
                      fg='black',
                      command=Func.logIn,
                      font=('comic sans ms',20))
button_login.place(x=350, y=300)




















