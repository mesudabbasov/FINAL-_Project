from tkinter import *
from tkinter.ttk import Combobox

window = Tk()
window.geometry("1200x700")
window.title("Employee Form")


def open_form():
    main_frame = Frame(window, bg="white")
    main_frame.pack(expand=True, fill="both")

    # SOL PANEL
    left_panel = Frame(main_frame, bg="#d9d9d9")
    left_panel.place(relx=0, rely=0, relwidth=0.18, relheight=1)

    # MENYU DÜYMƏLƏRİ
    menu_items = [
        "Yeni işçi əlavə",
        "İşçi məlumatlarının edit edilməsi",
        "İşçinin silinməsi",
        "Bütün işçilərin siyahısı"
    ]

    for i, text in enumerate(menu_items):
        Button(left_panel, text=text, font=("Arial", 12), bg="white").place(
            x=10, y=20 + i * 60, width=180, height=40
        )

    # SAĞ PANEL (AĞ ZONA)
    right_panel = Frame(main_frame, bg="white", highlightbackground="brown", highlightthickness=3)
    right_panel.place(relx=0.18, rely=0, relwidth=0.82, relheight=1)

    # ---------------- FORM ELEMENTLƏRİ ---------------- #

    Label(right_panel, text="Ad:", bg="white", font=("Arial", 14)).place(x=40, y=40)
    Entry(right_panel, font=("Arial", 12)).place(x=120, y=45, width=200)

    Label(right_panel, text="Soyad:", bg="white", font=("Arial", 14)).place(x=360, y=40)
    Entry(right_panel, font=("Arial", 12)).place(x=450, y=45, width=200)

    Label(right_panel, text="Ata Adı:", bg="white", font=("Arial", 14)).place(x=700, y=40)
    Entry(right_panel, font=("Arial", 12)).place(x=790, y=45, width=200)

    # Doğum Tarixi
    Label(right_panel, text="Doğum tarixi:", bg="white", font=("Arial", 14)).place(x=40, y=110)
    Entry(right_panel, width=5).place(x=180, y=115)  # gün
    Entry(right_panel, width=10).place(x=240, y=115)  # ay
    Entry(right_panel, width=6).place(x=330, y=115)  # il

    # Gender
    Label(right_panel, text="Gender:", bg="white", font=("Arial", 14)).place(x=450, y=110)
    gender = IntVar()
    Radiobutton(right_panel, text="Male", variable=gender, value=1, bg="white").place(x=550, y=110)
    Radiobutton(right_panel, text="Female", variable=gender, value=2, bg="white").place(x=620, y=110)

    # Vəzifə
    Label(right_panel, text="Vəzifə:", bg="white", font=("Arial", 14)).place(x=40, y=180)
    Entry(right_panel, font=("Arial", 12)).place(x=120, y=185, width=200)

    # Təcrübə
    Label(right_panel, text="İş təcrübəsi:", bg="white", font=("Arial", 14)).place(x=360, y=180)
    Entry(right_panel, font=("Arial", 12)).place(x=480, y=185, width=200)

    # Şəhər
    Label(right_panel, text="Şəhər:", bg="white", font=("Arial", 14)).place(x=40, y=250)
    Entry(right_panel, font=("Arial", 12)).place(x=120, y=255, width=200)

    # Ünvan
    Label(right_panel, text="Ünvan:", bg="white", font=("Arial", 14)).place(x=360, y=250)
    Entry(right_panel, font=("Arial", 12)).place(x=450, y=255, width=200)

    # ABOUT
    Label(right_panel, text="ABOUT:", bg="white", font=("Arial", 14)).place(x=40, y=330)
    Text(right_panel, height=10, width=103).place(x=40, y=360)

    Label(right_panel, text="Error Label", fg="red", bg="white", font=("Arial", 10)).place(x=1000, y=660)


Button(window, text="Formu Aç", command=open_form, font=("Arial", 18), bg="lightblue").pack(pady=50)

window.mainloop()
