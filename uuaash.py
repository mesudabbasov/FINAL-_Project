# userList = [["Kamran", "Karimzada", "kamran@gmail.com", "Kamran123", True]]
#
# from tkinter import *
#
# window = Tk()
#
# window.geometry("800x500+450+200")
#
# # #############################################################################################################################################
# # # Sehifemizde olacaq butun sekiller
#
# loginButtonImage = PhotoImage(file="images/loginButton.gif")
# showImage = PhotoImage(file="images/show.gif")
# hideImage = PhotoImage(file="images/hide.gif")
# adduserPhoto = PhotoImage(file="images/addUser.gif")
# edituserPhoto = PhotoImage(file="images/editUser.gif")
# deleteuserPhoto = PhotoImage(file="images/deleteUser.gif")
# printuserPhoto = PhotoImage(file="images/addUser.gif")
#
# # #############################################################################################################################################
#
# ## butun frame-ler
# login_frame = Frame(window, bg="blue")
# frame_sol = Frame(login_frame)
# frame_sag = Frame(login_frame, bg="yellow")
# frame_sagAdd = Frame(frame_sag)
# frame_sagEdit = Frame(frame_sag)
# frame_sagDelete = Frame(frame_sag)
# frame_sagPrint = Frame(frame_sag)
#
# # Example: Frame-lere globalda elave ede bilersiniz
#
# text_label = Label(frame_sagAdd, text="Borani Restoran", bg="grey", fg="skyblue", font=("Comic Sans MS", 20, "bold"))
# text_label.place(relx=0.25, rely=0.05, relwidth=0.5, relheight=0.1)
#
#
#
#
#
# ## buttonlarin funksiyalari
# def addUserButton():
#     frame_sagPrint.forget()
#     frame_sagDelete.forget()
#     frame_sagEdit.forget()
#     frame_sagAdd.pack(expand=True, fill=BOTH)
#     frame_sagAdd.config(bg="white")
#
#
# def sagEditButton():
#     frame_sagPrint.forget()
#     frame_sagDelete.forget()
#     frame_sagAdd.forget()
#     frame_sagEdit.pack(expand=True, fill=BOTH)
#     frame_sagEdit.config(bg="black")
#
#
# def sagDeleteButton():
#     frame_sagPrint.forget()
#     frame_sagAdd.forget()
#     frame_sagEdit.forget()
#     frame_sagDelete.pack(expand=True, fill=BOTH)
#     frame_sagDelete.config(bg="red")
#
#
# def sagPrintButton():
#     frame_sagAdd.forget()
#     frame_sagDelete.forget()
#     frame_sagEdit.forget()
#     frame_sagPrint.pack(expand=True, fill=BOTH)
#     frame_sagPrint.config(bg="green")
#
#
#
# def login_form():
#     baslangic_sehife.forget()
#     login_frame.pack(expand=True, fill=BOTH)
#     frame_sol.place(relx=0, rely=0, relwidth=1, relheight=1)
#     frame_sag.place(relx=0.2, rely=0, relwidth=1, relheight=1)
#
#
#
# ## framede olan buttonlar
# button1 = Button(frame_sol, image=adduserPhoto, command=lambda: addUserButton())
# button1.place(relx=0.07, rely=0.15, relwidth=0.07, relheight=0.15)
# button2 = Button(frame_sol, image=edituserPhoto, command=lambda: sagEditButton())
# button2.place(relx=0.07, rely=0.35, relwidth=0.07, relheight=0.15)
# button3 = Button(frame_sol, image=deleteuserPhoto, command=lambda: sagDeleteButton())
# button3.place(relx=0.07, rely=0.55, relwidth=0.07, relheight=0.15)
# button4 = Button(frame_sol, image=printuserPhoto, command=lambda: sagPrintButton())
# button4.place(relx=0.07, rely=0.75, relwidth=0.07, relheight=0.15)
#
#
#
# # #############################################################################################################################################
# # # Baslangic sehifenin dizayni ve funksiyanalligi
#
# baslangic_sehife = Frame(window, bg="grey")
# baslangic_sehife.pack(expand=True, fill=BOTH)
#
# # Ilk Sehifenin gorunusu
# text_label = Label(baslangic_sehife, text="Borani Restoran", bg="grey", fg="skyblue", font=("Comic Sans MS", 20, "bold"))
# text_label.place(relx=0.25, rely=0.05, relwidth=0.5, relheight=0.1)
#
# text_username = Label(baslangic_sehife, text="User Name", bg="grey",fg="skyblue", font=("Comic Sans Ms", 25, "bold"))
# text_username.place(relx=0.05, rely=0.2, relwidth=0.4, relheight=0.1)
# text_password = Label(baslangic_sehife, text="Password", bg="grey", fg="skyblue", font=("Comic Sans Ms", 25, "bold"))
# text_password.place(relx=0.05, rely=0.3, relwidth=0.4, relheight=0.1)
#
# entry_username = Entry(baslangic_sehife, fg="black", bg="white", font=("Comic Sans MS", 20, "bold"))
# entry_username.place(relx=0.5, rely=0.2, relwidth=0.4, relheight=0.08)
# entry_password = Entry(baslangic_sehife, fg="black", bg="white", font=("Comic Sans MS", 20, "bold"), show="*")
# entry_password.place(relx=0.5, rely=0.3, relwidth=0.4, relheight=0.08)
#
#
# labelbosluq = Label(baslangic_sehife, text="",bg="grey", fg="#D0CD94", font=("Comic Sans Ms", 20, "bold"))
# labelbosluq.place(relx=0.3, rely=0.7, relwidth=0.4, relheight=0.1)
#
# visible = True
# def passwordShow():
#     global visible
#     if isCheck:
#         entry_password.config(show="")
#         logincheckButton.config(image=hideImage)
#         isCheck = False
#     else:
#         entry_password.config(show="*")
#         logincheckButton.config(image=showImage)
#         isCheck = True
#
# def yoxlanis():
#     # userList
#     if entry_username.get() == userList[0][2] :
#         if entry_password.get() == userList[0][3]:
#             labelbosluq.config(text="")
#             login_form()
#         else:
#             labelbosluq.config(text="Password sehvdir")
#     else:
#         labelbosluq.config(text="Username sehvdir")
#
#
# logincheckButton = Button(baslangic_sehife, image=showImage, command=passwordShow)
# logincheckButton.place(relx=0.92, rely=0.315, relwidth=0.05, relheight=0.07)
#
#
# btnLogin = Button(baslangic_sehife, image=loginButtonImage, command=yoxlanis).place(relx=0.40, rely=0.45, relwidth=0.18, relheight=0.15)
#
# window.mainloop()