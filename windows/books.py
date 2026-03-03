from tkinter import*
from tkinter import ttk
from tkinter import messagebox as mb
import subprocess
import csv

book_csv = 'DB\\books.csv'
field = ['Book Id','Title','Author',"ISBN","Quantity"]

def exit():
    window.destroy()
    subprocess.Popen(["python", "windows\\Main.py"])

def addData(table):
    
    with open(book_csv,'r') as readData:

        memread = csv.DictReader(readData)

        for last_memid in memread:
            last = last_memid
            bookid = last['Book Id']
            title = last['Title']
            author = last['Author']
            isbn = last['ISBN']
            quntity = last['Quantity']
            data = (bookid,title,author,isbn,quntity)
            table.insert('',END,value = (data))

def adddata():
    global table
    memid = 0

    if not title_entry.get() or not Author_entry.get() or not ISBN_entry.get() or not Quantity_entry.get():
        mb.showerror("Input Error","Fill the fileads")
    else:

        with open(book_csv, 'r', newline='') as file:
            reader = csv.DictReader(file)

            memid = 0
            rows = []
            for row in reader:
                memid = int(row['Book Id'])
                rows.append(row)
            memid+=1

            bookid = memid
            title = title_entry.get()
            author = Author_entry.get()
            isbn = ISBN_entry.get()
            quntity = Quantity_entry.get()
            data = (bookid,title,author,isbn,quntity)
            memdata={'Book Id':bookid,'Title':title,'Author':author,'ISBN':isbn,'Quantity':quntity}
            rows.append(memdata)

        with open(book_csv, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=field)
            writer.writeheader()
            writer.writerows(rows)
        table.insert('',END,values=(data))
        title_entry.delete(0,END)
        Author_entry.delete(0,END)
        ISBN_entry.delete(0,END)
        Quantity_entry.delete(0,END)

def edit():
    
    global id
    select = table.selection()
    selected = table.item(select,'values')

    id = selected[0]
    title_entry.insert(0,selected[1])
    Author_entry.insert(0,selected[2])
    ISBN_entry.insert(0,selected[3])
    Quantity_entry.insert(0,selected[4])

def update():
    select = table.selection()
    if not select:
        mb.showerror("Selection Error", "Please select a member to update.")
        return

    iid = select[0]
    selected = table.item(iid, 'values')

    bookid = selected[0]
    title = title_entry.get()
    author = Author_entry.get()
    isbn = ISBN_entry.get()
    quntity = Quantity_entry.get()

    if not title_entry.get() or not Author_entry.get() or not ISBN_entry.get() or not Quantity_entry.get():
        mb.showerror("Input Error","Fill the fileads")
        return

    rows = []
    updated = False

    with open(book_csv, 'r', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['Book Id'] == str(bookid):
                row['Title'] = title
                row['Author'] = author
                row['ISBN'] = isbn
                row['Quantity'] = quntity
                updated = True
            rows.append(row)

    if not updated:
        mb.showerror("Update Error", "Member ID not found in CSV.")
        return

    with open(book_csv, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=field)
        writer.writeheader()
        writer.writerows(rows)

    table.item(iid, values=(bookid, title, author, isbn,quntity))

    title_entry.delete(0,END)
    Author_entry.delete(0,END)
    ISBN_entry.delete(0,END)
    Quantity_entry.delete(0,END)
def delete():

    select = table.selection()
    selected = table.item(select,'values')

    with open(book_csv, 'r', newline='') as file:
        reader = csv.DictReader(file)

        rows = []
        for read in reader:
            
            if read['Book Id'] != selected[0]:
                rows.append(read)
    with open(book_csv, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=field)
        writer.writeheader()
        writer.writerows(rows)

window = Tk()
window.geometry("900x600")
window.title("Library Books")

style = ttk.Style()
style.theme_use("classic")


style.configure("Treeview.Heading",
                font=("Segoe UI", 10, "bold"),
                padding=8)



top_frame = Frame(window,width=900,height=200,bd=2,bg = 'green',relief='solid')
top_frame.pack(side=TOP, fill=BOTH, padx=1, pady=1)

title_lbl = Label(top_frame, text="Book Management",
                  font=("Segoe UI", 25, "bold"),
                  bg='green',fg='white')
title_lbl.grid(row=0, column=0, columnspan=6, sticky="w", padx=12, pady=(10, 6))

title_label = Label(top_frame,text="Title",width=15,
                   font = ('Arial',10,"bold"),bg="green",)
title_label.grid(row=1, column=0, sticky="w", padx=12, pady=(6, 2))

title_entry = Entry(top_frame)
title_entry.grid(row=2, column=0, sticky="w", padx=12, pady=(0, 10))

Author_label = Label(top_frame,text="Author",width=15,
                   font = ('Arial',10,"bold"),bg="green",)
Author_label.grid(row=1, column=1, sticky="w", padx=12, pady=(6, 2))

Author_entry = Entry(top_frame)
Author_entry.grid(row=2, column=1, sticky="w", padx=12, pady=(0, 10))

ISBN_label = Label(top_frame,text="ISBN",width=15,
                   font = ('Arial',10,"bold"),bg="green",)
ISBN_label.grid(row=1, column=2, sticky="w", padx=12, pady=(6, 2))

ISBN_entry = Entry(top_frame)
ISBN_entry.grid(row=2, column=2, sticky="w", padx=12, pady=(0, 10))

Quantity_label = Label(top_frame,text="Quantity",width=15,
                   font = ('Arial',10,"bold"),bg="green",)
Quantity_label.grid(row=1, column=3, sticky="w", padx=12, pady=(6, 2))

Quantity_entry = Entry(top_frame)
Quantity_entry.grid(row=2, column=3, sticky="w", padx=12, pady=(0, 10))


add_button = Button(top_frame,text="Add Book",width=10, font=('Arial',10,'bold'),command=adddata)
add_button.grid(row=2, column=5, padx=6)

exit_button = Button(top_frame,
                    text="Exit",
                    font=('Arial',10,'bold'),
                    width=10,
                    command=exit)
exit_button.grid(row=2, column=6, padx=6)






#--------------------Tabele Frame ------------------------------------------------------------
table_frame = Frame(window,
                    width=900,height=400)

table = ttk.Treeview(table_frame,
                     columns=('bookid','booktitle','bookauthor','bookisbn','bookquantity'),
                     selectmode='extended',
                     show='headings',)

table.heading('bookid',text="Book ID")
table.heading('booktitle',text="Title")
table.heading('bookauthor',text="Author")
table.heading('bookisbn',text="ISBN")
table.heading('bookquantity',text="Quantity")

table.pack(fill=BOTH,
           expand=True)
table_frame.pack(side=TOP,
                 fill=BOTH,
                 expand=True)

edit_menu = Menu(table_frame,tearoff=0)
edit_menu.add_command(label="Delete",command=delete)
edit_menu.add_separator()
edit_menu.add_command(label="Edit",command=edit)
addData(table)
def showEditMenu(event):
    edit_menu.post(event.x_root,event.y_root)

table.bind('<Button-3>',showEditMenu)




window.mainloop()