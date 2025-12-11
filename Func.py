
import Variables


def showPassword():
    global visible_password
    if visible_password == False:
        Variables.entry_userPassword.config(show='')
        visible_password = True
    else:
        Variables.entry_userPassword.config(show='*')
        visible_password = False

def logIn():
    user_email = Variables.entry_userLogin.get()
    user_password = Variables.entry_userPassword.get()
    for user in Variables.allUsers:
        if user['email'] == user_email:
            if user['password'] == user_password:
                Variables.lbl_message.config(text=f"Welcome {user_email}", fg='green')
                return
            else:
                Variables.lbl_message.config(text="Invalid password", fg='red')
                return
        Variables.lbl_message.config(text="Invalid email", fg='red')











































