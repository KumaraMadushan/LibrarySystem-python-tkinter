from tkinter import*
from tkinter import ttk
from tkinter import messagebox as mb
import csv
import subprocess

member_csv = 'DB\\member.csv'
field = ['Member Id','Member','Email',"Number"]

def exit():
    window.destroy()
    subprocess.Popen(["python", "windows\\Main.py"])

def addData(table):
    
    with open(member_csv,'r') as readData:

        memread = csv.DictReader(readData)

        for last_memid in memread:
            last = last_memid
            memid = last['Member Id']
            member = last['Member']
            email = last['Email']
            number = last['Number']
            data = (memid,member,email,number)
            table.insert('',END,value = (data))
    

def adddata():
    global table
    memid = 0

    if not name_entry.get() or not email_entry.get() or not number_entry.get() :
        mb.showerror("Input Error","Fill the fileads")
    else:

        with open(member_csv, 'r', newline='') as file:
            reader = csv.DictReader(file)

            memid = 0
            rows = []
            for row in reader:
                memid = int(row['Member Id'])
                rows.append(row)
            memid+=1

            MemberId = memid
            Member = name_entry.get()
            Email = email_entry.get()
            Number = number_entry.get()
            data = (MemberId,Member,Email,Number)
            memdata={'Member Id':MemberId,'Member':Member,'Email':Email,'Number':Number}
            rows.append(memdata)

        with open(member_csv, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=field)
            writer.writeheader()
            writer.writerows(rows)
        table.insert('',END,values=(data))
        name_entry.delete(0,END)
        email_entry.delete(0,END)
        number_entry.delete(0,END)


def edit():
    
    global id
    select = table.selection()
    selected = table.item(select,'values')

    id = selected[0]
    name_entry.insert(0,selected[1])
    email_entry.insert(0,selected[2])
    number_entry.insert(0,selected[3])


def update():
    select = table.selection()
    if not select:
        mb.showerror("Selection Error", "Please select a member to update.")
        return

    iid = select[0]
    selected = table.item(iid, 'values')

    MemberId = selected[0]
    Member = name_entry.get()
    Email = email_entry.get()
    Number = number_entry.get()

    if not Member or not Email or not Number:
        mb.showerror("Input Error", "Fill the fields")
        return

    rows = []
    updated = False

    with open(member_csv, 'r', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['Member Id'] == str(MemberId):
                row['Member'] = Member
                row['Email'] = Email
                row['Number'] = Number
                updated = True
            rows.append(row)

    if not updated:
        mb.showerror("Update Error", "Member ID not found in CSV.")
        return

    with open(member_csv, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=field)
        writer.writeheader()
        writer.writerows(rows)

    table.item(iid, values=(MemberId, Member, Email, Number))

    name_entry.delete(0, END)
    email_entry.delete(0, END)
    number_entry.delete(0, END)

def delete():

    select = table.selection()
    selected = table.item(select,'values')

    with open(member_csv, 'r', newline='') as file:
        reader = csv.DictReader(file)

        rows = []
        for read in reader:
            
            if read['Member Id'] != selected[0]:
                rows.append(read)
    with open(member_csv, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=field)
        writer.writeheader()
        writer.writerows(rows)
 
#-----------------------GUI-----------------------------------------
window = Tk()
window.geometry("900x600")
window.title("Library Members")

style = ttk.Style()
style.theme_use("classic")


style.configure("Treeview.Heading",
                font=("Segoe UI", 10, "bold"),
                padding=8)
#-----------------------Top Frame-----------------------------------
top_frame = Frame(window,width=900,height=200,bd=2,bg = 'green',relief='solid')
top_frame.pack(side=TOP, fill=BOTH, padx=1, pady=1)

#----------------title--------------------------------------------------

title_lbl = Label(top_frame, text="Member Management",
                  font=("Segoe UI", 25, "bold"),
                  bg='green',fg='white')
title_lbl.grid(row=0, column=0, columnspan=6, sticky="w", padx=12, pady=(10, 6))

# name label and entry

name_label = Label(top_frame,
                   text="Name",
                   width=15,
                   font = ('Arial',10,"bold"),bg="green",)
name_label.grid(row=1, column=0, sticky="w", padx=12, pady=(6, 2))

name_entry = Entry(top_frame,font=("Segoe UI", 10), width=28)
name_entry.grid(row=2, column=0, sticky="w", padx=12, pady=(0, 10))

# email label and entry

email_label = Label(top_frame,
                    text="Email",
                    width=15,
                    font = ('Arial',10,'bold'),
                    bg="green",)
email_label.grid(row=1, column=1, sticky="w", padx=12, pady=(6, 2))
email_entry = Entry(top_frame,font=("Segoe UI", 10), width=28)
email_entry.grid(row=2, column=1, sticky="w", padx=12, pady=(0, 10))


number_label = Label(top_frame,
                     text="Number",
                     width=15,
                     font = ('Arial',10,'bold'),
                     bg="green").grid(row=1, column=2, sticky="w", padx=12, pady=(6, 2))

number_entry = Entry(top_frame,font=("Segoe UI", 10), width=28)
number_entry.grid(row=2, column=2, sticky="w", padx=12, pady=(0, 10))

add_button = Button(top_frame,
                    text="Add",
                    font=('Arial',10,'bold'),
                    command=adddata)
add_button.grid(row=2, column=4, padx=6)
update_button = Button(top_frame,
                    text="Update",
                    font=('Arial',10,'bold'),
                    command=update)
update_button.grid(row=2, column=5, padx=6)

exit_button = Button(top_frame,
                    text="Exit",
                    font=('Arial',10,'bold'),
                    command=exit)
exit_button.grid(row=2, column=6, padx=6)


#------------------Grid setup-------------------------

#----------------------Table Frame---------------------------------
table_frame = Frame(window,
                    width=900,height=400)

table = ttk.Treeview(table_frame,
                     columns=('memid','member','email','number'),
                     selectmode='extended',
                     show='headings',)

table.heading('memid',text="Member ID")
table.heading('member',text="Member")
table.heading('email',text="Email")
table.heading('number',text="Number")

table.pack(fill=BOTH,
           expand=True)
table_frame.pack(side=TOP,
                 fill=BOTH,
                 expand=True)

edit_menu = Menu(table_frame,tearoff=0)
edit_menu.add_command(label="Delete",command=delete)
edit_menu.add_separator()
edit_menu.add_command(label="Edit",command=edit)
def showEditMenu(event):
    edit_menu.post(event.x_root,event.y_root)

table.bind('<Button-3>',showEditMenu)
addData(table)


window.mainloop()

