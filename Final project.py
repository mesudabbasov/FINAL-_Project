

from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Combobox
import json
from PIL import Image, ImageTk


try:
    with open("allUsers.json", "r") as f:
        Users = json.load(f)
except FileNotFoundError:
    Users = {}
    with open("allUsers.json", "w") as f:
        json.dump(Users, f, indent=4)
with open("allUsers.json","r") as f:
    Users = json.load(f)



window = Tk()
window.geometry('800x600+1000+80')
window.state('zoomed')


loginButtonImage = PhotoImage(file="images/loginButton.gif")
showImage = PhotoImage(file="images/show.gif")
hideImage = PhotoImage(file="images/hide.gif")
adduserPhoto = PhotoImage(file="images/addUser.gif")
edituserPhoto = PhotoImage(file="images/editUser.gif")
deleteuserPhoto = PhotoImage(file="images/deleteUser.gif")
printuserPhoto = PhotoImage(file="images/listUsers.gif")
login_button_image = PhotoImage(file="images/login.gif")
signup_button_image = PhotoImage(file="images/signup.gif")
back_button_image = PhotoImage(file="images/back.gif")
showPropertyImage = PhotoImage(file="images/showProperty.gif")
deleteImage = PhotoImage(file="images/delete.gif")
searchImage = PhotoImage(file="images/search.gif")
signupButtonImage = PhotoImage(file="images/signupButton.gif")




visible = True

def formLogin():
    frameLogin = Frame(window)
    frameLogin.pack(expand=True, fill='both')

    w = window.winfo_screenwidth()
    h = window.winfo_screenheight()

    img = Image.open(r"C:\Users\user\Downloads\background_converted.png")
    img = img.resize((w, h), Image.LANCZOS)

    bg_image = ImageTk.PhotoImage(img)

    bg_label = Label(frameLogin, image=bg_image)
    bg_label.image = bg_image
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)



    def back():
        frameLogin.pack_forget()



    def passwordShow():
        global visible
        if visible:
            entryPassword.config(show="")
            logincheckButton.config(image=showImage)
            visible = False
        else:
            entryPassword.config(show="*")
            logincheckButton.config(image=hideImage)
            visible = True


    def login():
        mail = entryMail.get()
        password = entryPassword.get()

        if mail == "admin" and password == "admin":
            entryMail.delete(0, END)
            entryPassword.delete(0, END)
            labelInfo.config(text="")
            frameLogin.pack_forget()
            adminForm()
            return


        if mail in Users and Users[mail]['password'] == password:
            messagebox.showinfo("Ugurlu", f"Welcome {Users[mail]['name']}!")
            entryMail.delete(0, END)
            entryPassword.delete(0, END)
            labelInfo.config(text="")
        else:
            labelInfo.config(text="Invalid email or password", fg="red")

    def adminForm():

        frameAdmin = Frame(window, bg="white")
        frameAdmin.pack(expand=True, fill='both')
        framesol = Frame(frameAdmin, bg="white")
        framesol.place(relx=0, rely=0, relwidth=0.2, relheight=1)
        framesag = Frame(frameAdmin, bg="white")
        framesag.place(relx=0.2, rely=0, relwidth=1, relheight=1)








        def add_worker():
            nonlocal framesag

            framesag.destroy()

            framesag = Frame(frameAdmin, bg="white")
            framesag.place(relx=0.2, rely=0, relwidth=1, relheight=1)



            w = window.winfo_screenwidth()
            h = window.winfo_screenheight()

            img = Image.open(r"C:\Users\user\Pictures\download.png")
            img = img.resize((w, h), Image.LANCZOS)

            bg_image = ImageTk.PhotoImage(img)

            bg_label = Label(framesag, image=bg_image)
            bg_label.image = bg_image
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)



            try:
                with open("allWorker.json", "r") as file:
                    allWorkear = json.load(file)
            except FileNotFoundError:
                allWorkear = {}
                with open("allWorker.json", "w") as file:
                    json.dump(allWorkear, file, indent=4)
            with open("allWorker.json", "r") as file:
                allWorkear = json.load(file)

            labelName = Label(framesag, text='Name:', bg='white', font=('Arial', 18))
            labelName.place(relx=0.05, rely=0.05)
            entryName = Entry(framesag, font=('Arial', 14))
            entryName.place(relx=0.15, rely=0.05, relwidth=0.25)

            labelSurname = Label(framesag, text='Surname:', bg='white', font=('Arial', 18))
            labelSurname.place(relx=0.45, rely=0.05)
            entrySurname = Entry(framesag, font=('Arial', 14))
            entrySurname.place(relx=0.60, rely=0.05, relwidth=0.25)

            labelAtaadi = Label(framesag, text='Ata adi:', bg='white', font=('Arial', 18))
            labelAtaadi.place(relx=0.05, rely=0.12)
            entryAtaadi = Entry(framesag, font=('Arial', 14))
            entryAtaadi.place(relx=0.15, rely=0.12, relwidth=0.25)

            labelEmail = Label(framesag, text='Email:', bg='white', font=('Arial', 18))
            labelEmail.place(relx=0.45, rely=0.12)
            entryEmail = Entry(framesag, font=('Arial', 14))
            entryEmail.place(relx=0.60, rely=0.12, relwidth=0.25)

            labelBirthday = Label(framesag, text='Birthday:', bg='white', font=('Arial', 18))
            labelBirthday.place(relx=0.05, rely=0.20)

            months = ["Yanvar", "Fevral", "Mart", "Aprel", "May", "Iyun", "Iyul", "Avqust", "Sentyabr", "Oktyabr",
                      "Noyabr",
                      "Dekabr"]
            days = [
                1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21,
                22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32
            ]
            years = [
                1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959,
                1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969,
                1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979,
                1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989,
                1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999,
                2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009,
                2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019,
                2020, 2021, 2022, 2023, 2024, 2025
            ]

            comboboxday = Combobox(framesag, font=('Arial', 14), state='readonly', values=days)
            comboboxday.place(relx=0.15, rely=0.20, relwidth=0.1)

            comboboxmonth = Combobox(framesag, font=('Arial', 14), state='readonly', values=months)
            comboboxmonth.place(relx=0.27, rely=0.20, relwidth=0.2)

            comboboxyear = Combobox(framesag, font=('Arial', 14), state='readonly', values=years)
            comboboxyear.place(relx=0.50, rely=0.20, relwidth=0.15)

            labelGender = Label(framesag, text='Gender:', bg='white', font=('Arial', 18))
            labelGender.place(relx=0.65, rely=0.20)

            gendersecimleri = IntVar()
            radiobutton1 = Radiobutton(framesag, text='Male', bg='white', font=('Arial', 14), value=1,
                                       variable=gendersecimleri)
            radiobutton1.place(relx=0.70, rely=0.20)
            radiobutton2 = Radiobutton(framesag, text='Female', bg='white', font=('Arial', 14), value=2,
                                       variable=gendersecimleri)
            radiobutton2.place(relx=0.75, rely=0.20)

            labelJob = Label(framesag, text='Job:', bg='white', font=('Arial', 18))
            labelJob.place(relx=0.05, rely=0.30)
            job_options = ["Teacher", "Doctor", "Engineer", "Chef", "Pilot", "Police", "Developer"]
            job_var = StringVar()
            comboboxJob = Combobox(framesag, font=('Arial', 14), state='readonly', textvariable=job_var, values=job_options)
            comboboxJob.place(relx=0.15, rely=0.30, relwidth=0.25)

            labelExp = Label(framesag, text='Experience:', bg='white', font=('Arial', 18))
            labelExp.place(relx=0.45, rely=0.30)
            exp_options = ["<1 year", "1-3 years", ">3 years"]
            comboboxExp = Combobox(framesag, font=('Arial', 14), state='readonly', values=exp_options)
            comboboxExp.place(relx=0.60, rely=0.30, relwidth=0.25)

            labelCity = Label(framesag, text='City:', bg='white', font=('Arial', 18))
            labelCity.place(relx=0.05, rely=0.40)
            city_options = ["Baki", "Gence", "Sumqayit", "Seki", "Mingecevir"]
            comboboxCity = Combobox(framesag, font=('Arial', 14), state='readonly', values=city_options)
            comboboxCity.place(relx=0.15, rely=0.40, relwidth=0.25)

            labelAddress = Label(framesag, text='Address:', bg='white', font=('Arial', 18))
            labelAddress.place(relx=0.45, rely=0.40)
            entryAddress = Entry(framesag, font=('Arial', 14))
            entryAddress.place(relx=0.60, rely=0.40, relwidth=0.30)

            labelAbout = Label(framesag, text='About:', bg='white', font=('Arial', 18))
            labelAbout.place(relx=0.05, rely=0.50)

            textAbout = Text(framesag, font=('Arial', 14))
            textAbout.place(relx=0.15, rely=0.50, relwidth=0.75, relheight=0.25)

            labelAdminError = Label(framesag, text='', fg='red', bg='white', font=('Arial', 15))
            labelAdminError.place(relx=0.65, rely=0.80)



            def save_worker():
                name = entryName.get()
                surname = entrySurname.get()
                father = entryAtaadi.get()
                email = entryEmail.get()
                birth_day = comboboxday.get()
                birth_month = comboboxmonth.get()
                birth_year = comboboxyear.get()
                gender = gendersecimleri.get()
                job = comboboxJob.get()
                exp = comboboxExp.get()
                city = comboboxCity.get()
                address = entryAddress.get()
                about = textAbout.get("1.0", END).strip()



                errorsAdmin = []


                if not name:
                    errorsAdmin.append("Name is required.")
                if not surname:
                    errorsAdmin.append("Surname is required.")
                if not father:
                    errorsAdmin.append("Father name is required.")
                if not email:
                    errorsAdmin.append("Email is required.")
                if not birth_day:
                    errorsAdmin.append("Birth day is required.")
                if not birth_month:
                    errorsAdmin.append("Birth month is required.")
                if not birth_year:
                    errorsAdmin.append("Birth year is required.")
                if gender not in (1, 2):
                    errorsAdmin.append("Gender must be selected.")
                if not job:
                    errorsAdmin.append("Job must be selected.")
                if not exp:
                    errorsAdmin.append("Experience must be selected.")
                if not city:
                        errorsAdmin.append("City is required.")
                if not address:
                    errorsAdmin.append("Address is required.")
                if not about:
                    errorsAdmin.append("About section cannot be empty.")


                if len(name) < 3:
                    errorsAdmin.append("Name must be at least 3 letters.")
                if len(surname) < 3:
                    errorsAdmin.append("Surname must be at least 3 letters.")
                if len(father) < 3:
                    errorsAdmin.append("Father name must be at least 3 letters.")
                if not name.isalpha():
                    errorsAdmin.append("Name must contain only letters.")

                if not surname.isalpha():
                    errorsAdmin.append("Surname must contain only letters.")

                if not father.isalpha():
                    errorsAdmin.append("Father name must contain only letters.")

                if len(email) < 10:
                    errorsAdmin.append("Email must be at least 10 characters.")
                if not (email.endswith("@gmail.com") or email.endswith("@mail.ru")):
                    errorsAdmin.append("Email must end with @gmail.com or @mail.ru")


                if email in allWorkear:
                    errorsAdmin.append("This worker email already exists.")


                if errorsAdmin:
                    messagebox.showerror('Error details', '\n'.join(errorsAdmin))
                    return


                new_worker = {
                        "name": name,
                        "surname": surname,
                        "fathername": father,
                        "email": email,
                        "birthday": f"{birth_day}/{birth_month}/{birth_year}",
                        "gender": "Male" if gender == 1 else "Female",
                        "job": job,
                        "experience": exp,
                        "city": city,
                        "address": address,
                        "about": about
                }


                allWorkear[email] = new_worker

                with open("allWorker.json", "w") as file:
                    json.dump(allWorkear, file, indent=4)


                labelAdminError.config(text="", bg="white")
                messagebox.showinfo("Success", "Worker added successfully!")

            Button(framesag, text='Save Worker', bg='lightgreen', image=adduserPhoto, font=('Arial', 18),
                command=save_worker).place(x=300, y=620)



            entryName.delete(0, END)
            entrySurname.delete(0, END)
            entryAtaadi.delete(0, END)
            entryEmail.delete(0, END)
            comboboxday.set("")
            comboboxmonth.set("")
            comboboxyear.set("")
            gendersecimleri.set(0)
            comboboxJob.set("")
            comboboxExp.set("")
            comboboxCity.set("")
            entryAddress.delete(0, END)
            textAbout.delete("1.0", END)


        def edit_worker():
            nonlocal framesag

            framesag.destroy()

            framesag = Frame(frameAdmin, bg="white")
            framesag.place(relx=0.2, rely=0, relwidth=1, relheight=1)

            try:
                with open("allWorker.json", "r") as file:
                    allWorker = json.load(file)
            except FileNotFoundError:
                messagebox.showerror("Error", "Worker database not found!")
                return



            Label(framesag, text="Name:", bg="white", font=("Arial", 16)).place(relx=0.05, rely=0.05)
            entryName = Entry(framesag, font=("Arial", 14))
            entryName.place(relx=0.18, rely=0.05, relwidth=0.25)

            Label(framesag, text="Surname:", bg="white", font=("Arial", 16)).place(relx=0.45, rely=0.05)
            entrySurname = Entry(framesag, font=("Arial", 14))
            entrySurname.place(relx=0.63, rely=0.05, relwidth=0.25)

            Label(framesag, text="Father name:", bg="white", font=("Arial", 16)).place(relx=0.05, rely=0.12)
            entryFather = Entry(framesag, font=("Arial", 14))
            entryFather.place(relx=0.18, rely=0.12, relwidth=0.25)

            labelResult = Label(framesag, text="", bg="white", fg="red", font=("Arial", 14))
            labelResult.place(relx=0.05, rely=0.20)

            def search_worker():
                name = entryName.get().strip()
                surname = entrySurname.get().strip()
                father = entryFather.get().strip()

                if not name or not surname or not father:
                    labelResult.config(text="Fill all search fields!")
                    return

                # Tapılan işçiləri saxla
                matches = []
                for email, data in allWorker.items():
                    if (data["name"].lower() == name.lower() and
                            data["surname"].lower() == surname.lower() and
                            data["fathername"].lower() == father.lower()):
                        matches.append((email, data))

                if len(matches) == 0:
                    labelResult.config(text="Worker not found!")
                    return


                # Məhz 1 işçi tapıldı
                labelResult.config(text="Worker found!", fg="green")

                email, worker = matches[0]

                # --- Edit formunu göstər ---
                Label(framesag, text="City:", bg="white", font=("Arial", 16)).place(relx=0.05, rely=0.30)
                cities = ["Baki", "Gence", "Sumqayit", "Seki", "Mingecevir"]
                comboCity = Combobox(framesag, font=("Arial", 14), values=cities, state='readonly')
                comboCity.place(relx=0.18, rely=0.30, relwidth=0.25)
                comboCity.set(worker["city"])

                Label(framesag, text="Address:", bg="white", font=("Arial", 16)).place(relx=0.45, rely=0.30)
                entryAddress = Entry(framesag, font=("Arial", 14))
                entryAddress.place(relx=0.63, rely=0.30, relwidth=0.3)
                entryAddress.insert(0, worker["address"])

                Label(framesag, text="Job:", bg="white", font=("Arial", 16)).place(relx=0.05, rely=0.38)
                jobs = ["Teacher", "Doctor", "Engineer", "Chef", "Pilot", "Police", "Developer"]
                comboJob = Combobox(framesag, font=("Arial", 14), values=jobs, state='readonly')
                comboJob.place(relx=0.18, rely=0.38, relwidth=0.25)
                comboJob.set(worker["job"])

                def save_changes():
                    worker["city"] = comboCity.get()
                    worker["address"] = entryAddress.get()
                    worker["job"] = comboJob.get()


                    allWorker[email] = worker
                    with open("allWorker.json", "w") as file:
                        json.dump(allWorker, file, indent=4)

                    messagebox.showinfo("Success", "Worker data updated successfully!")

                Button(framesag, text="Save changes", font=("Arial", 16), bg="lightgreen",
                       command=save_changes).place(relx=0.40, rely=0.50)

            Button(framesag, text="Search", font=("Arial", 16), image=searchImage, bg="lightblue",
                    command=search_worker).place(relx=0.75, rely=0.12)

        def del_worker():
            nonlocal framesag

            framesag.destroy()

            framesag = Frame(frameAdmin, bg="white")
            framesag.place(relx=0.2, rely=0, relwidth=1, relheight=1)

            try:
                with open("allWorker.json", "r") as file:
                    allWorker = json.load(file)
            except FileNotFoundError:
                messagebox.showerror("Error", "Worker database not found!")
                return

            # --- Search fields ---
            Label(framesag, text="Name:", bg="white", font=("Arial", 16)).place(relx=0.05, rely=0.05)
            entryName = Entry(framesag, font=("Arial", 14))
            entryName.place(relx=0.18, rely=0.05, relwidth=0.25)

            Label(framesag, text="Surname:", bg="white", font=("Arial", 16)).place(relx=0.45, rely=0.05)
            entrySurname = Entry(framesag, font=("Arial", 14))
            entrySurname.place(relx=0.63, rely=0.05, relwidth=0.25)

            Label(framesag, text="Father name:", bg="white", font=("Arial", 16)).place(relx=0.05, rely=0.12)
            entryFather = Entry(framesag, font=("Arial", 14))
            entryFather.place(relx=0.18, rely=0.12, relwidth=0.25)

            labelResult = Label(framesag, text="", bg="white", fg="red", font=("Arial", 14))
            labelResult.place(relx=0.05, rely=0.20)

            def search_and_delete():
                name = entryName.get().strip()
                surname = entrySurname.get().strip()
                father = entryFather.get().strip()

                if not name or not surname or not father:
                    labelResult.config(text="Fill all search fields!")
                    return

                matches = []
                for email, data in allWorker.items():
                    if (data["name"].lower() == name.lower() and
                            data["surname"].lower() == surname.lower() and
                            data["fathername"].lower() == father.lower()):
                        matches.append(email)

                if len(matches) == 0:
                    labelResult.config(text="Worker not found!")
                    return

                if len(matches) > 1:
                    labelResult.config(text="More than 1 worker found!")
                    return

                email_to_delete = matches[0]

                # --- Confirmation ---
                confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete {name} {surname}?")
                if confirm:
                    del allWorker[email_to_delete]
                    with open("allWorker.json", "w") as file:
                        json.dump(allWorker, file, indent=4)
                    messagebox.showinfo("Success", "Worker deleted successfully!")
                    labelResult.config(text="")
                    entryName.delete(0, END)
                    entrySurname.delete(0, END)
                    entryFather.delete(0, END)
                else:
                    labelResult.config(text="Deletion cancelled.", fg="blue")

            Button(framesag, text="Delete Worker", font=("Arial", 16), image=deleteImage, bg="red", fg="white",
                   command=search_and_delete).place(relx=0.40, rely=0.30)

        def list_workers():
            nonlocal framesag

            framesag.destroy()

            framesag = Frame(frameAdmin, bg="white")
            framesag.place(relx=0.2, rely=0, relwidth=1, relheight=1)

            try:
                with open("allWorker.json", "r") as file:
                    allWorker = json.load(file)
            except FileNotFoundError:
                messagebox.showerror("Error", "Worker database not found!")
                return

            Label(framesag, text="Filter by Job:", bg="white", font=("Arial", 16)).place(relx=0.05, rely=0.02)
            jobs = ["All", "Teacher", "Doctor", "Engineer", "Chef", "Pilot", "Police", "Developer"]
            comboJobFilter = Combobox(framesag, font=("Arial", 14), values=jobs, state='readonly')
            comboJobFilter.place(relx=0.25, rely=0.02, relwidth=0.25)
            comboJobFilter.set("All")

            Label(framesag, text="Sort by:", bg="white", font=("Arial", 16)).place(relx=0.55, rely=0.02)
            sort_options = ["Name", "Surname", "Job"]
            comboSort = Combobox(framesag, font=("Arial", 14), values=sort_options, state='readonly')
            comboSort.place(relx=0.65, rely=0.02, relwidth=0.25)
            comboSort.set("Name")

            textWorkers = Text(framesag, font=("Arial", 14))
            textWorkers.place(relx=0.05, rely=0.10, relwidth=0.9, relheight=0.85)

            def show_workers():
                job_filter = comboJobFilter.get()
                sort_by = comboSort.get()

                filtered_workers = list(allWorker.values())

                if job_filter != "All":
                    filtered_workers = []
                    for w in allWorker.values():
                        if w["job"] == job_filter:
                            filtered_workers.append(w)

                if sort_by == "Name":
                    filtered_workers.sort(key=lambda x: x["name"].lower())
                elif sort_by == "Surname":
                    filtered_workers.sort(key=lambda x: x["surname"].lower())
                elif sort_by == "Job":
                    filtered_workers.sort(key=lambda x: x["job"].lower())

                textWorkers.delete("1.0", END)
                for w in filtered_workers:
                    textWorkers.insert(END, f'{w["name"]} {w["surname"]} {w["fathername"]} - {w["job"]}\n')

            Button(framesag, text="Show", font=("Arial", 16), bg="lightblue", image=showPropertyImage, command=show_workers).place(relx=0.45,
                                                                                                                                   rely=0.02)

        btn_add_worker = Button(framesol, text='Add worker', image=adduserPhoto, command=add_worker)
        btn_add_worker.place(y=10,height=100,width=400)

        btn_edit_worker = Button(framesol, text='Edit worker', image=edituserPhoto, command=edit_worker)
        btn_edit_worker.place(y=150,height=100, width=400)

        btn_del_worker = Button(framesol, text='Delete worker', image=deleteuserPhoto, command=del_worker)
        btn_del_worker.place(y=300,height=100, width=400)

        btn_list_workers = Button(framesol, text='List workers', image=printuserPhoto, command=list_workers)
        btn_list_workers.place(y=450,height=100, width=400)



    btnBack = Button(frameLogin, text="Back", bg="White", image=back_button_image, command=back)
    btnBack.place(relx = 0.05, rely= 0.05, relwidth=0.1, relheight =0.05)

    labelMail = Label(frameLogin, text='Mail:',bg='white',font=('Arial',25))
    labelMail.place(relx=0.2, rely=0.15)

    labelPassword = Label(frameLogin, text='Password:',bg='white',font=('Arial',25))
    labelPassword.place(relx=0.2, rely=0.25)

    labelInfo = Label(frameLogin, text="",bg='white',fg='red',font=('Arial',20))
    labelInfo.place(relx=0.2, rely=0.35)

    entryMail = Entry(frameLogin,bg='white',fg='black',font=('Arial',25))
    entryMail.place(relx=0.4, rely=0.15, relwidth=0.35)

    entryPassword = Entry(frameLogin, bg='white', fg='black', font=('Arial', 25))
    entryPassword.place(relx=0.4, rely=0.25, relwidth=0.35)

    buttonLogin = Button(frameLogin,text='Login',bg='white',image=loginButtonImage, font=('arial',20), command=login)
    buttonLogin.place(relx=0.5, rely=0.45, relwidth=0.15, relheight=0.07)

    logincheckButton = Button(frameLogin, image=showImage, command=passwordShow)
    logincheckButton.place(relx=0.82, rely=0.240, relwidth=0.05, relheight=0.06)




def formSignUp():
    frameSignUp = Frame(window, bg="white")
    frameSignUp.pack(expand=True, fill='both')

    w = window.winfo_screenwidth()
    h = window.winfo_screenheight()

    img = Image.open(r"C:\Users\user\Pictures\images.png")
    img = img.resize((w, h), Image.LANCZOS)

    bg_image = ImageTk.PhotoImage(img)

    bg_label = Label(frameSignUp, image=bg_image)
    bg_label.image = bg_image
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    btnBack = Button(frameSignUp, text="Back",image=back_button_image, bg="White", command=lambda : Back())
    btnBack.place(relx = 0.05, rely= 0.05, relwidth=0.1, relheight =0.05)

    def Back():
        frameSignUp.forget()

    def signup():
        name = entryName.get()
        surname = entrySurname.get()
        email = entryEmail.get()
        password = entryPassword.get()
        confirm = entryConfrimpassword.get()
        birth_day = comboboxday.get()
        birth_month = comboboxmonth.get()
        birth_year = comboboxyear.get()

        errors = []

        if email in Users:
            errors.append("This email is already registered")

        if len(name) < 3:
            errors.append("Name must be at least 3 letters")
        if len(surname) < 3:
            errors.append("Surname must be at least 3 letters")

        if len(email) < 10:
            errors.append("Email must be at least 10 characters")
        if not (email.endswith("@gmail.com") or email.endswith("@mail.ru")):
            errors.append("Email must end with @gmail.com or @mail.ru")

        if len(password) < 6 or len(password) > 14:
            errors.append("Password must be 6-14 characters")
        if password != confirm:
            errors.append("Password and confirm password must match")
        has_upper = False
        has_lower = False
        for i in password:
            if i.isupper():
                has_upper = True
            if i.islower():
                has_lower = True
        if not has_upper:
            errors.append("Password must contain at least 1 uppercase letter")
        if not has_lower:
            errors.append("Password must contain at least 1 lowercase letter")

        if errors:
            labelError.config(text="\n".join(errors), fg="red")
        else:

            Users[email] = {
                "name": name,
                "surname": surname,
                "email": email,
                "password": password,
                "birth_date": f"{birth_day}/{birth_month}/{birth_year}"
            }

            with open("allUsers.json", 'w') as file:
                json.dump(Users,file, indent=4)

            labelError.config(text="Registration Successful!", fg="green")

            frameSignUp.pack_forget()
            formLogin()


    labelName = Label(frameSignUp,text='name:',bg='white',font=('arial',25))
    labelName.place(relx=0.1, rely=0.1)
    entryName = Entry(frameSignUp, bg='white',fg='black',font=('arial',15))
    entryName.place(relx=0.25, rely=0.1, relwidth=0.25)

    labelSurname = Label(frameSignUp,text='surName:',bg='white',font=('arial',25))
    labelSurname.place(relx=0.55, rely=0.1)
    entrySurname = Entry(frameSignUp, bg='white', fg='black', font=('arial', 15))
    entrySurname.place(relx=0.7, rely=0.1, relwidth=0.25)

    labelEmail = Label(frameSignUp, text="Email:", bg='white', font=('Arial', 25))
    labelEmail.place(relx=0.1, rely=0.2)
    entryEmail = Entry(frameSignUp, font=('Arial', 15))
    entryEmail.place(relx=0.3, rely=0.2, relwidth=0.4)

    labelBirthday = Label(frameSignUp, text='Dogum ili:',bg='white', font=('Arial',25))
    labelBirthday.place(relx=0.1, rely=0.3)
    months = ["Yanvar", "Fevral", "Mart", "Aprel", "May", "Iyun","Iyul",
              "Avqust","Sentyabr", "Oktyabr", "Noyabr","Dekabr"]
    days = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31]
    years = [1950,1951,1952,1953,1954,1955,1956,1957,1958,1959,1960,1961,1962,1963,1964,1965,1966,
             1967,1968,1969,1970,1971,1972,1973,1974,1975,1976,1977,1978,1979,1980,1981,1982,1983,
             1984,1985,1986,1987,1988,1989,1990,1991,1992,1993,1994,1995,1996,1997,1998,1999,2000,
             2001,2002,2003,2004,2005,2006,2007,2008,2009,2010,2011,2012,2013,2014,2015,2016,2017,
             2018,2019,2020,2021,2022,2023,2024,2025]
    comboboxday = Combobox(frameSignUp, font=('arial',15),state='readonly', values=days)
    comboboxday.place(relx=0.25, rely=0.3, relwidth=0.1)
    comboboxmonth = Combobox(frameSignUp, font=('arial',15),state='readonly', values=months)
    comboboxmonth.place(relx=0.4, rely=0.3, relwidth=0.15)
    comboboxyear = Combobox(frameSignUp, font=('arial',15),state='readonly', values=years)
    comboboxyear.place(relx=0.6, rely=0.3, relwidth=0.15)

    labelGender = Label(frameSignUp,text='Gender:',bg='white',font=('arial',25))
    labelGender.place(relx=0.1, rely=0.4)
    gendersecimleri = IntVar()
    radiobuttonGender1 = Radiobutton(frameSignUp, text='Male',bg='white', font=('arial',15), value=1, variable=gendersecimleri)
    radiobuttonGender1.place(relx=0.25, rely=0.4)
    radiobuttonGender2 = Radiobutton(frameSignUp, text='Female',bg='white', font=('arial', 15),value=2, variable=gendersecimleri)
    radiobuttonGender2.place(relx=0.35, rely=0.4)

    labelPassword = Label(frameSignUp, text="Password:", bg='white', font=('Arial', 25))
    labelPassword.place(relx=0.1, rely=0.5)
    entryPassword = Entry(frameSignUp, font=('Arial', 15))
    entryPassword.place(relx=0.3, rely=0.5, relwidth=0.4)

    labelConfirmpassword = Label(frameSignUp, text="Confirm password:", bg='white', font=('Arial', 25))
    labelConfirmpassword.place(relx=0.1, rely=0.6)
    entryConfrimpassword = Entry(frameSignUp,font=('Arial', 15))
    entryConfrimpassword.place(relx=0.35, rely=0.6, relwidth=0.4)

    labelError = Label(frameSignUp, text="",fg='red', bg='white', font=('Arial', 12))
    labelError.place(relx=0.25, rely=0.75)

    btnSignup = Button(frameSignUp, text="SignUp", image=signupButtonImage, font=('Arial', 15), bg='white', command=signup)
    btnSignup.place(relx=0.6, rely=0.75, relwidth=0.15, relheight=0.07)



buttonLOGIN = Button(window,
                     text='LogIn',
                     width=10,
                     font=('comic sans ms',20),
                     image=login_button_image,
                     command=formLogin)
buttonLOGIN.place(relx=0.35, rely=0.2, relwidth=0.3, relheight=0.08)

buttonSIGNUP = Button(window,
                      text='SignUp',
                      width=10,
                      font=('comic sans ms',20),
                      image=signup_button_image,
                      command=formSignUp)
buttonSIGNUP.place(relx=0.35, rely=0.35, relwidth=0.3, relheight=0.08)




window.mainloop()



