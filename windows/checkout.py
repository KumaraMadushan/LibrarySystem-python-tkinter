from tkinter import*
from tkinter import ttk
import csv
from tkinter import messagebox as mb
from datetime import date, timedelta
import subprocess

checout_csv ='DB\\chekout.csv'
member_csv = 'DB\\member.csv'
book_csv = 'DB\\books.csv'

field = ['Member','Book','Issu Date',"Due Date"]

def exit():
    window.destroy()
    subprocess.Popen(["python", "windows\\Main.py"])

def addData(table):
    
    with open(checout_csv,'r',newline='') as readData:

        memread = csv.DictReader(readData)

        for last_memid in memread:
            last = last_memid
            member = last['Member']
            book = last['Book']
            issudate = last['Issu Date']
            duedate = last['Due Date']
            data = (member,book,issudate,duedate)
            table.insert('',END,value = (data))

def member():

    
    with open(member_csv,'r',newline='') as file:
        read = csv.DictReader(file)

        members = []
        for data in read:
            members.append(data['Member'])

        mylist.delete(0,END)
        for add in members:
            mylist.insert(0,add)

def book():

    with open(book_csv,'r',newline='') as file:
        read = csv.DictReader(file)

        books = []
        for data in read:
            books.append(data['Title'])

        booklist.delete(0,END)
        for add in books:
            booklist.insert(0,add)

def hide_listbox(event=None):
    booklist.place_forget()
    
def hide_listbox1(event=None):
    mylist.place_forget()

def fill(event=None):

    memsearch.delete(0,END)
    memsearch.insert(0,mylist.get(ACTIVE))
    hide_listbox1()

def fillbook(event=None):
    booksearch.delete(0,END)
    booksearch.insert(0,booklist.get(ACTIVE))
    hide_listbox()

def show_listbox(event=None):
    x = memsearch.winfo_rootx() - window.winfo_rootx()
    y = memsearch.winfo_rooty() - window.winfo_rooty() + memsearch.winfo_height() + 2

    mylist.place(x=x, y=y)
    mylist.lift()
    member()
    
def show_listbox1(event=None):

    x = booksearch.winfo_rootx() - window.winfo_rootx()
    y = booksearch.winfo_rooty() - window.winfo_rooty() + booksearch.winfo_height() + 2

    booklist.place(x=x, y=y)
    booklist.lift()
    book()

def search(event):
    search_text = memsearch.get().lower()

    with open(member_csv,'r',newline='') as file:
        read = csv.DictReader(file)

        members = []
        for data in read:
            members.append(data['Member'])
    
    if not search_text:
        matches = members
        
    else:
        matches = [m for m in members if search_text in m.lower()]
    

    mylist.delete(0,END)
    for m in matches:
        mylist.insert(END, m)
    if matches:
        mylist.place(x=memsearch.winfo_x(), y=memsearch.winfo_y() + memsearch.winfo_height() + 2)
    else:
        mylist.place_forget()


def searchbook(event):
    search_text = booksearch.get().lower()

    with open(book_csv,'r',newline='') as file:
        read = csv.DictReader(file)

        books = []
        for data in read:
            books.append(data['Title'])
    
    if not search_text:
        matches = books
        
    else:
        matches = [m for m in books if search_text in m.lower()]

    booklist.delete(0,END)
    for m in matches:
        booklist.insert(END, m)
    if matches:
        booklist.place(x=booksearch.winfo_x(), y=booksearch.winfo_y() + booksearch.winfo_height() + 2)
    else:
        booklist.place_forget()



def adddata():
    global table


    if not memsearch.get() or not booksearch.get():
        mb.showerror("Input Error","Fill the fileads")
    else:

        with open(checout_csv, 'r', newline='') as file:
            reader = csv.DictReader(file)

            
            rows = []
            for row in reader:
                rows.append(row)
             #field = ['Member','Title','Issu Date',"Due Date"]

            Member = memsearch.get()
            Title = booksearch.get()
            IssuDate = date.today()
            dueDate = IssuDate + timedelta(days=14)
            data = (Member,Title,IssuDate,dueDate)
            memdata={'Member':Member,'Book':Title,'Issu Date':IssuDate,'Due Date':dueDate}
            rows.append(memdata)

        with open(checout_csv, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=field)
            writer.writeheader()
            writer.writerows(rows)
        table.insert('',END,values=(data))
        memsearch.delete(0,END)
        booksearch.delete(0,END)






window = Tk()
window.geometry('900x600')

style = ttk.Style()
style.theme_use("classic")


style.configure("Treeview.Heading",
                font=("Segoe UI", 10, "bold"),
                padding=8)

top_frame = Frame(window,width=900,height=200,bd=2,bg = 'green',relief='solid')
top_frame.pack(side=TOP, fill=BOTH, padx=1, pady=1)

title_lbl = Label(top_frame, text="Check out Management",
                  font=("Segoe UI", 25, "bold"),
                  bg='green',fg='white')
title_lbl.grid(row=0, column=0, columnspan=6, sticky="w", padx=12, pady=(10, 6))

memlabel = Label(top_frame,text="Search Member",font=("Arial",15,'bold'),bg='green')
memlabel.grid(row=1, column=0, columnspan=6, sticky="w", padx=12, pady=(10, 6))

memsearch = Entry(top_frame,font=("Arial",10))
memsearch.grid(row=2, column=0, sticky="w", padx=12, pady=(0, 10))

booklabel = Label(top_frame,text="Search Books",font=("Arial",15,'bold'),bg='green')
booklabel.grid(row=1, column=1, columnspan=6, sticky="w", padx=12, pady=(10, 6))

booksearch = Entry(top_frame,font=("Arial",10))
booksearch.grid(row=2, column=1, sticky="w", padx=12, pady=(0, 10))

addbutton = Button(top_frame,text='Add',width=10,font=('Arail',10,'bold'),command=adddata)
addbutton.grid(row=2, column=4, padx=6)

exit_button = Button(top_frame,
                    text="Exit",
                    width=10,
                    font=('Arial',10,'bold'),
                    command=exit)
exit_button.grid(row=2, column=6, padx=6)

mylist = Listbox(window,width=50)
mylist.place_forget()

booklist = Listbox(window,width=50)
booklist.place_forget()

mylist.bind('<<ListboxSelect>>',fill)
booklist.bind('<<ListboxSelect>>',fillbook)
memsearch.bind("<FocusIn>", show_listbox)
booksearch.bind("<FocusIn>", show_listbox1)
memsearch.bind('<KeyRelease>',search)
booksearch.bind('<KeyRelease>',searchbook)



tableframe = Frame(window,width=900,height=400)

table = ttk.Treeview(tableframe,columns=('member','book','issue','deadline'),
                     selectmode='extended',
                     show='headings',)

table.heading('member',text="Member")
table.heading('book',text="Book")
table.heading('issue',text="Issue Date")
table.heading('deadline',text="Due Date")

table.pack(fill=BOTH,
           expand=True)

tableframe.pack(side=BOTTOM,fill=BOTH,expand=True)
addData(table)




window.mainloop()