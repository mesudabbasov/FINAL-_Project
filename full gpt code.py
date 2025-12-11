"""
Full Admin Worker Panel (Tkinter)
Features:
- Load / Save workers to allWorker.json
- Add / Edit / Delete workers using modal dialogs
- List workers in a table (ttk.Treeview)
- Search (by name/surname/email), Filter (city, job, experience), Sort (by column toggles)
- Validation and user-friendly messages

Run with: python3 admin_panel.py
"""

import json
import os
from tkinter import *
from tkinter import messagebox, simpledialog
from tkinter import ttk

DATA_FILE = "allWorker.json"

# ---------- helpers for data persistence ----------

def load_workers():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump({}, f, indent=4)
        return {}
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        # Corrupted file -> reset
        with open(DATA_FILE, "w") as f:
            json.dump({}, f, indent=4)
        return {}


def save_workers(workers):
    with open(DATA_FILE, "w") as f:
        json.dump(workers, f, indent=4)


# ---------- validation ----------

def validate_worker(data, existing_emails=None, editing_email=None):
    errors = []
    name = data.get("name", "").strip()
    surname = data.get("surname", "").strip()
    father = data.get("fathername", "").strip()
    email = data.get("email", "").strip()

    if not name or len(name) < 2 or not name.replace(" ", "").isalpha():
        errors.append("Name must be at least 2 letters and only letters.")
    if not surname or len(surname) < 2 or not surname.replace(" ", "").isalpha():
        errors.append("Surname must be at least 2 letters and only letters.")
    if not father or len(father) < 2 or not father.replace(" ", "").isalpha():
        errors.append("Father name must be at least 2 letters and only letters.")

    if not email or len(email) < 6 or "@" not in email:
        errors.append("Enter a valid email.")

    if existing_emails is not None:
        # if we're editing, allow same email as before
        if email in existing_emails and email != editing_email:
            errors.append("This email already exists.")

    return errors


# ---------- GUI ----------

class AdminPanel:
    def __init__(self, root):
        self.root = root
        root.title("Admin Worker Panel")
        root.geometry("1000x600")

        # Data
        self.workers = load_workers()  # dict keyed by email
        self.filtered_keys = list(self.workers.keys())
        self.sort_state = {"column": None, "reverse": False}

        # Top frame: search + filters + actions
        top = Frame(root)
        top.pack(fill="x", padx=10, pady=6)

        Label(top, text="Search:").pack(side=LEFT)
        self.search_var = StringVar()
        search_entry = Entry(top, textvariable=self.search_var)
        search_entry.pack(side=LEFT, padx=6)
        search_entry.bind("<KeyRelease>", lambda e: self.apply_filters())

        Label(top, text="City:").pack(side=LEFT, padx=(10,0))
        self.city_var = StringVar()
        self.city_filter = ttk.Combobox(top, textvariable=self.city_var, state="readonly")
        self.city_filter.pack(side=LEFT, padx=6)
        self.city_filter.bind("<<ComboboxSelected>>", lambda e: self.apply_filters())

        Label(top, text="Job:").pack(side=LEFT, padx=(10,0))
        self.job_var = StringVar()
        self.job_filter = ttk.Combobox(top, textvariable=self.job_var, state="readonly")
        self.job_filter.pack(side=LEFT, padx=6)
        self.job_filter.bind("<<ComboboxSelected>>", lambda e: self.apply_filters())

        Label(top, text="Experience:").pack(side=LEFT, padx=(10,0))
        self.exp_var = StringVar()
        self.exp_filter = ttk.Combobox(top, textvariable=self.exp_var, state="readonly")
        self.exp_filter.pack(side=LEFT, padx=6)
        self.exp_filter.bind("<<ComboboxSelected>>", lambda e: self.apply_filters())

        Button(top, text="Clear Filters", command=self.clear_filters).pack(side=LEFT, padx=10)

        Button(top, text="Add", command=self.open_add_modal, bg="#7bd389").pack(side=RIGHT, padx=6)
        Button(top, text="Edit", command=self.open_edit_selected, bg="#ffd27f").pack(side=RIGHT, padx=6)
        Button(top, text="Delete", command=self.delete_selected, bg="#ff9b9b").pack(side=RIGHT, padx=6)

        # Middle: Treeview
        columns = ("email", "name", "surname", "father", "job", "exp", "city", "birthday", "gender")
        self.tree = ttk.Treeview(root, columns=columns, show="headings")
        self.tree.pack(expand=True, fill="both", padx=10, pady=6)

        # Define headings
        headings = {
            "email": "Email",
            "name": "Name",
            "surname": "Surname",
            "father": "Father",
            "job": "Job",
            "exp": "Experience",
            "city": "City",
            "birthday": "Birthday",
            "gender": "Gender",
        }
        for col in columns:
            self.tree.heading(col, text=headings[col], command=lambda c=col: self.sort_by_column(c))
            self.tree.column(col, anchor=W, width=110, stretch=True)

        # Bottom: status
        self.status = Label(root, text="Ready", anchor=W)
        self.status.pack(fill="x", padx=10, pady=(0,10))

        self.refresh_filter_options()
        self.refresh_tree()

    # ---------- data -> tree ----------
    def refresh_filter_options(self):
        cities = sorted({w.get("city", "") for w in self.workers.values() if w.get("city")})
        jobs = sorted({w.get("job", "") for w in self.workers.values() if w.get("job")})
        exps = sorted({w.get("experience", "") for w in self.workers.values() if w.get("experience")})
        self.city_filter["values"] = [""] + cities
        self.job_filter["values"] = [""] + jobs
        self.exp_filter["values"] = [""] + exps

    def refresh_tree(self):
        self.tree.delete(*self.tree.get_children())
        # apply filters + search to determine keys to show
        keys = self.filtered_keys
        for k in keys:
            w = self.workers[k]
            values = (
                w.get("email", ""),
                w.get("name", ""),
                w.get("surname", ""),
                w.get("fathername", ""),
                w.get("job", ""),
                w.get("experience", ""),
                w.get("city", ""),
                w.get("birthday", ""),
                w.get("gender", ""),
            )
            self.tree.insert("", "end", iid=k, values=values)
        self.status.config(text=f"Showing {len(keys)} workers")

    # ---------- filtering / searching ----------
    def apply_filters(self):
        q = self.search_var.get().strip().lower()
        city = self.city_var.get()
        job = self.job_var.get()
        exp = self.exp_var.get()

        result = []
        for key, w in self.workers.items():
            text = " ".join([str(w.get(f, "")).lower() for f in ("name", "surname", "email")])
            if q and q not in text:
                continue
            if city and w.get("city") != city:
                continue
            if job and w.get("job") != job:
                continue
            if exp and w.get("experience") != exp:
                continue
            result.append(key)

        self.filtered_keys = result
        # If sorted previously, apply same sort
        if self.sort_state["column"]:
            self._apply_sort()
        self.refresh_tree()

    def clear_filters(self):
        self.search_var.set("")
        self.city_var.set("")
        self.job_var.set("")
        self.exp_var.set("")
        self.filtered_keys = list(self.workers.keys())
        self.refresh_tree()

    # ---------- sorting ----------
    def sort_by_column(self, column):
        # toggle
        if self.sort_state["column"] == column:
            self.sort_state["reverse"] = not self.sort_state["reverse"]
        else:
            self.sort_state["column"] = column
            self.sort_state["reverse"] = False
        self._apply_sort()
        self.refresh_tree()

    def _apply_sort(self):
        col = self.sort_state["column"]
        reverse = self.sort_state["reverse"]
        if not col:
            return
        def keyfn(k):
            return (self.workers[k].get(col, "") or "").lower()
        try:
            self.filtered_keys.sort(key=keyfn, reverse=reverse)
        except Exception:
            pass

    # ---------- CRUD operations ----------
    def open_add_modal(self):
        WorkerModal(self.root, "Add Worker", on_save=self.add_worker, workers=self.workers)

    def add_worker(self, data):
        # validate
        errors = validate_worker(data, existing_emails=set(self.workers.keys()))
        if errors:
            messagebox.showerror("Validation error", "\n".join(errors))
            return False
        email = data["email"].strip()
        self.workers[email] = data
        save_workers(self.workers)
        self.filtered_keys = list(self.workers.keys())
        self.refresh_filter_options()
        self.apply_filters()
        self.status.config(text=f"Added {email}")
        return True

    def open_edit_selected(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Select", "Please select a worker to edit")
            return
        key = sel[0]
        WorkerModal(self.root, "Edit Worker", initial=self.workers[key], on_save=lambda d: self.edit_worker(key, d), workers=self.workers)

    def edit_worker(self, old_key, data):
        # allow changing email
        errors = validate_worker(data, existing_emails=set(self.workers.keys()), editing_email=old_key)
        if errors:
            messagebox.showerror("Validation error", "\n".join(errors))
            return False
        new_email = data["email"].strip()
        # replace key if changed
        if new_email != old_key:
            del self.workers[old_key]
        self.workers[new_email] = data
        save_workers(self.workers)
        self.refresh_filter_options()
        self.filtered_keys = list(self.workers.keys())
        self.apply_filters()
        self.status.config(text=f"Edited {new_email}")
        return True

    def delete_selected(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Select", "Please select a worker to delete")
            return
        key = sel[0]
        w = self.workers.get(key, {})
        if not messagebox.askyesno("Confirm", f"Delete worker {w.get('name')} {w.get('surname')} ({key})?"):
            return
        del self.workers[key]
        save_workers(self.workers)
        self.filtered_keys = list(self.workers.keys())
        self.refresh_filter_options()
        self.apply_filters()
        self.status.config(text=f"Deleted {key}")


# ---------- Modal for Add / Edit ----------
class WorkerModal:
    def __init__(self, parent, title, on_save, initial=None, workers=None):
        self.on_save = on_save
        self.workers = workers or {}
        self.top = Toplevel(parent)
        self.top.title(title)
        self.top.transient(parent)
        self.top.grab_set()
        self.top.geometry("600x450")

        frame = Frame(self.top)
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        # left column labels, right column inputs
        labels = ["Name", "Surname", "Father name", "Email", "Birthday (d/m/Y)", "Gender", "Job", "Experience", "City", "Address", "About"]
        self.entries = {}

        r = 0
        for label_text in labels:
            Label(frame, text=label_text).grid(row=r, column=0, sticky=W, pady=6)
            if label_text == "Gender":
                gender_var = IntVar()
                rbm = Radiobutton(frame, text="Male", variable=gender_var, value=1)
                rbf = Radiobutton(frame, text="Female", variable=gender_var, value=2)
                rbm.grid(row=r, column=1, sticky=W)
                rbf.grid(row=r, column=1, sticky=E)
                self.entries["gender_var"] = gender_var
            elif label_text == "Job":
                job_cb = ttk.Combobox(frame, values=["Teacher","Doctor","Engineer","Chef","Pilot","Police","Developer"], state="readonly")
                job_cb.grid(row=r, column=1, sticky=W+E)
                self.entries["job"] = job_cb
            elif label_text == "Experience":
                exp_cb = ttk.Combobox(frame, values=["<1 year","1-3 years",">3 years"], state="readonly")
                exp_cb.grid(row=r, column=1, sticky=W+E)
                self.entries["experience"] = exp_cb
            elif label_text == "City":
                city_cb = ttk.Combobox(frame, values=["Baki","Gence","Sumqayit","Seki","Mingecevir"], state="readonly")
                city_cb.grid(row=r, column=1, sticky=W+E)
                self.entries["city"] = city_cb
            elif label_text == "About":
                about_txt = Text(frame, height=5)
                about_txt.grid(row=r, column=1, sticky=W+E)
                self.entries["about"] = about_txt
            else:
                e = Entry(frame)
                e.grid(row=r, column=1, sticky=W+E)
                key = label_text.lower().split()[0]
                # map keys: birthday -> birthday, email-> email, address->address
                if label_text == "Father name":
                    key = "fathername"
                elif label_text == "Birthday (d/m/Y)":
                    key = "birthday"
                elif label_text == "About":
                    key = "about"
                elif label_text == "Address":
                    key = "address"
                self.entries[key] = e
            r += 1

        # buttons
        btn_frame = Frame(self.top)
        btn_frame.pack(fill="x", pady=8)
        save_btn = Button(btn_frame, text="Save", command=self.save)
        save_btn.pack(side=RIGHT, padx=6)
        cancel_btn = Button(btn_frame, text="Cancel", command=self.top.destroy)
        cancel_btn.pack(side=RIGHT, padx=6)

        # if editing, fill values
        if initial:
            self.fill_initial(initial)

    def fill_initial(self, data):
        for k, widget in self.entries.items():
            if k == "gender_var":
                widget.set(1 if data.get("gender") == "Male" else 2)
            elif k == "about":
                widget.delete("1.0", END)
                widget.insert(END, data.get("about", ""))
            else:
                val = data.get(k, "")
                try:
                    widget.delete(0, END)
                except Exception:
                    pass
                # for combobox
                try:
                    widget.set(val)
                except Exception:
                    try:
                        widget.insert(0, val)
                    except Exception:
                        pass

    def save(self):
        # gather
        data = {
            "name": self.entries["name"].get().strip(),
            "surname": self.entries["surname"].get().strip(),
            "fathername": self.entries["fathername"].get().strip(),
            "email": self.entries["email"].get().strip(),
            "birthday": self.entries["birthday"].get().strip(),
            "gender": "Male" if self.entries["gender_var"].get() == 1 else "Female",
            "job": self.entries["job"].get().strip(),
            "experience": self.entries["experience"].get().strip(),
            "city": self.entries["city"].get().strip(),
            "address": self.entries["address"].get().strip(),
            "about": self.entries["about"].get("1.0", END).strip(),
        }
        ok = self.on_save(data)
        if ok:
            self.top.destroy()


# ---------- run ----------

if __name__ == "__main__":
    root = Tk()
    app = AdminPanel(root)
    root.mainloop()
