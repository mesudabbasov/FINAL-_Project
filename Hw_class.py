
# # Task 1:

# class Circle:
#     def __init__(self,radius):
#         self.pi = 3.14
#         self.radius = radius
#
#     def cevre_sahe(self):
#         print(self.pi * (self.radius ** 2))
#     def cevre_uzunluq(self):
#         print(self.pi * (self.radius * 2))
#     def cevre_diametr(self):
#         print(self.radius * 2)
#
# radius = float(input("Radius: "))
# Cevre = Circle(radius)
# Cevre.cevre_sahe()
# Cevre.cevre_uzunluq()
# Cevre.cevre_diametr()


# # Task 2:

# class Duzbucaqli:
#     def __init__(self,en,uzunluq):
#         self.en = en
#         self.uzunluq = uzunluq
#
#     def perimetr(self):
#         print(2 * (self.en + self.uzunluq))
#     def sahe(self):
#         print(self.en * self.uzunluq)
#     def diaqonal(self):
#         print(((self.en ** 2) + (self.uzunluq ** 2)) ** 0.5)
#
# en = float(input("En: "))
# uzunluq = float(input("Uzunluq: "))
# duzbucaqli = Duzbucaqli(en,uzunluq)
# duzbucaqli.perimetr()
# duzbucaqli.sahe()
# duzbucaqli.diaqonal()

# # Task 3:

# class Ucbucaq:
#     def __init__(self, a, b):
#         self.a = a
#         self.b = b
#         self.c = (a**2 + b**2) ** 0.5
#
#     def perimetr(self):
#         print(self.a + self.b + self.c)
#
#     def sahe(self):
#         print((self.a * self.b) / 2)
#
#     def hundurluk(self):
#         print((self.a * self.b) / self.c)
#
#
# a = float(input("Birinci kateti daxil edin: "))
# b = float(input("İkinci kateti daxil edin: "))
#
# ucbucaq = Ucbucaq(a, b)
# ucbucaq.perimetr()
# ucbucaq.sahe()
# ucbucaq.hundurluk()





# from tkinter import *
# from tkinter import messagebox
# from tkinter.ttk import Combobox
#
#
# Users = {}
#
# window = Tk()
# window.geometry('800x600+1000+80')
#
# def formLogin():
#     frameLogin = Frame(window, bg="white")
#     frameLogin.pack(expand=True, fill='both')
#
#     def back():
#         frameLogin.forget()
#
#     def login():
#         mail = entryMail.get()
#         password = entryPassword.get()
#         if mail in Users and Users[mail]['password'] == password:
#             messagebox.showinfo("Ugurlu", f"Welcome {Users[mail]['name']}!")
#             entryMail.delete(0, END)
#             entryPassword.delete(0, END)
#             labelInfo.config(text="")
#         else:
#             labelInfo.config(text="Invalid email or password", fg="red")
#
#
#
#     btnBack = Button(frameLogin, text="Back", bg="White", command=back)
#     btnBack.place(relx = 0.05, rely= 0.05, relwidth=0.1, relheight =0.05)
#
#     labelMail = Label(frameLogin, text='Mail:',bg='white',font=('Arial',25))
#     labelMail.place(x=200, y=100)
#
#     labelPassword = Label(frameLogin, text='Password:',bg='white',font=('Arial',25))
#     labelPassword.place(x=200, y=200)
#
#     labelInfo = Label(frameLogin, text="",bg='white',fg='red',font=('Arial',20))
#     labelInfo.place(x=200, y=250)
#
#     entryMail = Entry(frameLogin,bg='white',fg='black',font=('Arial',25))
#     entryMail.place(x=400, y=100)
#
#     entryPassword = Entry(frameLogin, bg='white', fg='black', font=('Arial', 25))
#     entryPassword.place(x=400, y=200)
#
#     buttonLogin = Button(frameLogin,text='Login',bg='white',font=('arial',20), command=login)
#     buttonLogin.place(x=500, y=300)
#
#
#
#
# def formSignUp():
#     frameSignUp = Frame(window, bg="white")
#     frameSignUp.pack(expand=True, fill='both')
#
#     btnBack = Button(frameSignUp, text="Back", bg="White", command=lambda : Back())
#     btnBack.place(relx = 0.05, rely= 0.05, relwidth=0.1, relheight =0.05)
#
#     def Back():
#         frameSignUp.forget()
#
#     def signup():
#         name = entryName.get()
#         surname = entrySurname.get()
#         email = entryEmail.get()
#         password = entryPassword.get()
#         confirm = entryConfrimpassword.get()
#         birth_day = comboboxday.get()
#         birth_month = comboboxmonth.get()
#         birth_year = comboboxyear.get()
#
#         errors = []
#
#         if email in Users:
#             errors.append("This email is already registered")
#
#         if len(name) < 3:
#             errors.append("Name must be at least 3 letters")
#         if len(surname) < 3:
#             errors.append("Surname must be at least 3 letters")
#
#         if len(email) < 10:
#             errors.append("Email must be at least 10 characters")
#         if not (email.endswith("@gmail.com") or email.endswith("@mail.ru")):
#             errors.append("Email must end with @gmail.com or @mail.ru")
#
#         if len(password) < 6 or len(password) > 14:
#             errors.append("Password must be 6-14 characters")
#         if password != confirm:
#             errors.append("Password and confirm password must match")
#         has_upper = False
#         has_lower = False
#         for i in password:
#             if i.isupper():
#                 has_upper = True
#             if i.islower():
#                 has_lower = True
#         if not has_upper:
#             errors.append("Password must contain at least 1 uppercase letter")
#         if not has_lower:
#             errors.append("Password must contain at least 1 lowercase letter")
#
#         if errors:
#             labelError.config(text="\n".join(errors), fg="red")
#         else:
#
#             Users[email] = {
#                 "name": name,
#                 "surname": surname,
#                 "email": email,
#                 "password": password,
#                 "birth_date": f"{birth_day}/{birth_month}/{birth_year}"
#             }
#
#             with open("allUsers.json",'a') as file:
#                 file.write(f"{Users[email]}\n")
#
#             labelError.config(text="Registration Successful!", fg="green")
#
#             frameSignUp.pack_forget()
#             formLogin()
#
#
#     labelName = Label(frameSignUp,text='name:',bg='white',font=('arial',25))
#     labelName.place(x=200, y=120)
#     entryName = Entry(frameSignUp, bg='white',fg='black',font=('arial',15))
#     entryName.place(x=300, y=130)
#
#     labelSurname = Label(frameSignUp,text='surName:',bg='white',font=('arial',25))
#     labelSurname.place(x=600,y=120)
#     entrySurname = Entry(frameSignUp, bg='white', fg='black', font=('arial', 15))
#     entrySurname.place(x=800, y=130)
#
#     labelEmail = Label(frameSignUp, text="Email:", bg='white', font=('Arial', 25))
#     labelEmail.place(x=200, y=200)
#     entryEmail = Entry(frameSignUp, font=('Arial', 15))
#     entryEmail.place(x=350, y=210)
#
#     labelBirthday = Label(frameSignUp, text='Dogum ili:',bg='white', font=('Arial',25))
#     labelBirthday.place(x=200, y=300)
#     months = ["Yanvar", "Fevral", "Mart", "Aprel", "May", "Iyun","Iyul",
#               "Avqust","Sentyabr", "Oktyabr", "Noyabr","Dekabr"]
#     days = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31]
#     years = [1950,1951,1952,1953,1954,1955,1956,1957,1958,1959,1960,1961,1962,1963,1964,1965,1966,
#              1967,1968,1969,1970,1971,1972,1973,1974,1975,1976,1977,1978,1979,1980,1981,1982,1983,
#              1984,1985,1986,1987,1988,1989,1990,1991,1992,1993,1994,1995,1996,1997,1998,1999,2000,
#              2001,2002,2003,2004,2005,2006,2007,2008,2009,2010,2011,2012,2013,2014,2015,2016,2017,
#              2018,2019,2020,2021,2022,2023,2024,2025]
#     combo_str = StringVar
#     comboboxday = Combobox(frameSignUp, font=('arial',15),state='readonly', values=days)
#     comboboxday.place(x=400, y=310)
#     comboboxmonth = Combobox(frameSignUp, font=('arial',15),state='readonly', values=months)
#     comboboxmonth.place(x=700, y=310)
#     comboboxyear = Combobox(frameSignUp, font=('arial',15),state='readonly', values=years)
#     comboboxyear.place(x=1000, y=310)
#
#     labelGender = Label(frameSignUp,text='Gender:',bg='white',font=('arial',25))
#     labelGender.place(x=200, y=400)
#     gendersecimleri = IntVar()
#     radiobuttonGender1 = Radiobutton(frameSignUp, text='Male',bg='white', font=('arial',15), value=1, variable=gendersecimleri)
#     radiobuttonGender1.place(x=400, y=410)
#     radiobuttonGender2 = Radiobutton(frameSignUp, text='Female',bg='white', font=('arial', 15),value=2, variable=gendersecimleri)
#     radiobuttonGender2.place(x=550, y=410)
#
#     labelPassword = Label(frameSignUp, text="Password:", bg='white', font=('Arial', 25))
#     labelPassword.place(x=200, y=500)
#     entryPassword = Entry(frameSignUp, font=('Arial', 15))
#     entryPassword.place(x=400, y=510)
#
#     labelConfirmpassword = Label(frameSignUp, text="Confirm password:", bg='white', font=('Arial', 25))
#     labelConfirmpassword.place(x=200, y=600)
#     entryConfrimpassword = Entry(frameSignUp,font=('Arial', 15))
#     entryConfrimpassword.place(x=500, y=610)
#
#     labelError = Label(frameSignUp, text="",fg='red', bg='white', font=('Arial', 12))
#     labelError.place(x=400, y=700)
#
#     btnSignup = Button(frameSignUp, text="SignUp", font=('Arial', 15), bg='white', command=signup)
#     btnSignup.place(x=700, y=700)
#
#
#
# buttonLOGIN = Button(window,
#                      text='LogIn',
#                      width=10,
#                      font=('comic sans ms',20),
#                      command=formLogin)
# buttonLOGIN.place(x=300,y=100)
#
# buttonSIGNUP = Button(window,
#                       text='SignUp',
#                       width=10,
#                       font=('comic sans ms',20),
#                       command=formSignUp)
# buttonSIGNUP.place(x=300,y=200)
#
#
#
#
# window.mainloop()
#





















































































