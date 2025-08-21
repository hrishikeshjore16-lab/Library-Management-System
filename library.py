from tkinter import*
from tkinter import ttk
import mysql.connector
from tkinter import messagebox
import tkinter
import datetime

class LibraryManagementSystem:
    def __init__(self,root):
        self.root = root
        self.root.title("LibraryManagementSystem")
        self.root.geometry("1550x800+2+2")

        self.member_var = StringVar()
        self.prn_num = StringVar()
        self.stu_id = StringVar()
        self.first_name = StringVar()
        self.last_name = StringVar()
        self.address_1 = StringVar()
        self.address_2 = StringVar()
        self.postal_code = StringVar()
        self.mobile_no = StringVar()
        self.book_ID = StringVar()
        self.book_title = StringVar()
        self.auther_name = StringVar()
        self.date_borrow = StringVar()
        self.date_due = StringVar()
        self.days_on_due = StringVar()
        self.late_return_fine = StringVar()
        self.date_over_due = StringVar()
        self.actual_fine = StringVar()



        lbltitle=Label(self.root,text="Library Management System",bg="powder blue",fg="green",bd=20,relief=RIDGE,font=("times new roman",50,"bold"),padx=2,pady=6)
        lbltitle.pack(side=TOP,fill=X)  

        frame=Frame(self.root,bd=12,relief=RIDGE,padx=20,bg="powder blue")
        frame.place(x=0,y=130,width=1530,height=400) 

        DataFrameLeft=LabelFrame(frame,text="Library Membership information",bg="powder blue",fg="green",bd=8,relief=RIDGE,font=("times new roman",15,"bold"))
        DataFrameLeft.place(x=0,y=5,width=900,height=360)

        lblmember=Label(DataFrameLeft,text="Member Type",bg="powder blue",font=("times new roman",15,"bold"))
        lblmember.grid(row=0,column=0,sticky=W,pady=3)
        comMember=ttk.Combobox(DataFrameLeft,textvariable=self.member_var,font=("times new roman",15,"bold"),width=27,state="readonly")
        comMember["values"]=("Admin staff","Student","Lecturer")
        comMember.grid(row=0,column=1)

        lblPRN_NO=Label(DataFrameLeft,text="PRN_NO",bg="powder blue",font=("times new roman",15,"bold"))
        lblPRN_NO.grid(row=1,column=0,sticky=W,pady=3)
        txtPRN_NO=Entry(DataFrameLeft,textvariable=self.prn_num,font=("times new roman",15,"bold"),width=29)
        txtPRN_NO.grid(row=1,column=1)

        lblstuID=Label(DataFrameLeft,text="Student ID",bg="powder blue",font=("times new roman",15,"bold"))
        lblstuID.grid(row=2,column=0,sticky=W,pady=3)
        txtstuID=Entry(DataFrameLeft,textvariable=self.stu_id,font=("times new roman",15,"bold"),width=29)
        txtstuID.grid(row=2,column=1)

        lblfirstname=Label(DataFrameLeft,text="First name",bg="powder blue",font=("times new roman",15,"bold"))
        lblfirstname.grid(row=3,column=0,sticky=W,pady=3)
        txtfirstname=Entry(DataFrameLeft,textvariable=self.first_name,font=("times new roman",15,"bold"),width=29)
        txtfirstname.grid(row=3,column=1)

        lblLastname=Label(DataFrameLeft,text="Last name",bg="powder blue",font=("times new roman",15,"bold"))
        lblLastname.grid(row=4,column=0,sticky=W,pady=3)
        txtLastname=Entry(DataFrameLeft,textvariable=self.last_name,font=("times new roman",15,"bold"),width=29)
        txtLastname.grid(row=4,column=1)

        lblAddress1=Label(DataFrameLeft,text="Address1",bg="powder blue",font=("times new roman",15,"bold"))
        lblAddress1.grid(row=5,column=0,sticky=W,pady=3)
        txtAdress1=Entry(DataFrameLeft,textvariable=self.address_1,font=("times new roman",15,"bold"),width=29)
        txtAdress1.grid(row=5,column=1)

        lblAddress2=Label(DataFrameLeft,text="Address2",bg="powder blue",font=("times new roman",15,"bold"))
        lblAddress2.grid(row=6,column=0,sticky=W,pady=3)
        txtAdress2=Entry(DataFrameLeft,textvariable=self.address_2,font=("times new roman",15,"bold"),width=29)
        txtAdress2.grid(row=6,column=1)

        lblPostalcode=Label(DataFrameLeft,text="Postal code",bg="powder blue",font=("times new roman",15,"bold"))
        lblPostalcode.grid(row=7,column=0,sticky=W,pady=3)
        txtPostalcode=Entry(DataFrameLeft,textvariable=self.postal_code,font=("times new roman",15,"bold"),width=29)
        txtPostalcode.grid(row=7,column=1)

        lblMobile_no=Label(DataFrameLeft,text="Mobile no.",bg="powder blue",font=("times new roman",15,"bold"))
        lblMobile_no.grid(row=8,column=0,sticky=W,pady=2)
        txtMobile_no=Entry(DataFrameLeft,textvariable=self.mobile_no,font=("times new roman",15,"bold"),width=29)
        txtMobile_no.grid(row=8,column=1)

        lblBookid=Label(DataFrameLeft,text="Book id",bg="powder blue",font=("times new roman",15,"bold"))
        lblBookid.grid(row=0,column=2,sticky=W,pady=2)
        txtBookid=Entry(DataFrameLeft,textvariable=self.book_ID,font=("times new roman",15,"bold"),width=29)
        txtBookid.grid(row=0,column=3)

        lblBooktitle=Label(DataFrameLeft,text="Book Title:",bg="powder blue",font=("times new roman",15,"bold"))
        lblBooktitle.grid(row=1,column=2,sticky=W,pady=2)
        txtBooktitle=Entry(DataFrameLeft,textvariable=self.book_title,font=("times new roman",15,"bold"),width=29)
        txtBooktitle.grid(row=1,column=3)

        lblAuthername=Label(DataFrameLeft,text="Auther name:",bg="powder blue",font=("times new roman",15,"bold"))
        lblAuthername.grid(row=2,column=2,sticky=W,pady=2)
        txtAuthername=Entry(DataFrameLeft,textvariable=self.auther_name,font=("times new roman",15,"bold"),width=29)
        txtAuthername.grid(row=2,column=3)

        lblDateborrow=Label(DataFrameLeft,text="Date Borrow:",bg="powder blue",font=("times new roman",15,"bold"))
        lblDateborrow.grid(row=3,column=2,sticky=W,pady=2)
        txtDateborrow=Entry(DataFrameLeft,textvariable=self.date_borrow,font=("times new roman",15,"bold"),width=29)
        txtDateborrow.grid(row=3,column=3)

        lblDatedue=Label(DataFrameLeft,text="Date Due:",bg="powder blue",font=("times new roman",15,"bold"))
        lblDatedue.grid(row=4,column=2,sticky=W,pady=2)
        txtDatedue=Entry(DataFrameLeft,textvariable=self.date_due,font=("times new roman",15,"bold"),width=29)
        txtDatedue.grid(row=4,column=3)

        lblDaysonbook=Label(DataFrameLeft,text="Days on Book:",bg="powder blue",font=("times new roman",15,"bold"))
        lblDaysonbook.grid(row=5,column=2,sticky=W,pady=2)
        txtDaysonbook=Entry(DataFrameLeft,textvariable=self.days_on_due,font=("times new roman",15,"bold"),width=29)
        txtDaysonbook.grid(row=5,column=3)

        lbllatereturnfine=Label(DataFrameLeft,text="Late return fine:",bg="powder blue",font=("times new roman",15,"bold"))
        lbllatereturnfine.grid(row=6,column=2,sticky=W,pady=2)
        txtlatereturnfine=Entry(DataFrameLeft,textvariable=self.late_return_fine,font=("times new roman",15,"bold"),width=29)
        txtlatereturnfine.grid(row=6,column=3)

        lblDateoverdue=Label(DataFrameLeft,text="Date over due:",bg="powder blue",font=("times new roman",15,"bold"))
        lblDateoverdue.grid(row=7,column=2,sticky=W,pady=2)
        txtDateoverdue=Entry(DataFrameLeft,textvariable=self.date_over_due,font=("times new roman",15,"bold"),width=29)
        txtDateoverdue.grid(row=7,column=3)

        lblactualfine=Label(DataFrameLeft,text="Actual Price:",bg="powder blue",font=("times new roman",15,"bold"))
        lblactualfine.grid(row=8,column=2,sticky=W,pady=2)
        txtactualfine=Entry(DataFrameLeft,textvariable=self.actual_fine,font=("times new roman",15,"bold"),width=29)
        txtactualfine.grid(row=8,column=3)

        DataFrameRight=LabelFrame(frame,text="Books detail",bg="powder blue",fg="green",bd=8,relief=RIDGE,font=("times new roman",15,"bold"))
        DataFrameRight.place(x=910,y=5,width=540,height=350)

        self.textbox=Text(DataFrameRight,font=("times new roman",12,"bold"),width=32,height=16,padx=6,pady=6)
        self.textbox.grid(row=0,column=2)

        listscroolbar=Scrollbar(DataFrameRight)
        listscroolbar.grid(row=0,column=1,sticky="ns")

        listbookes = ["Python Crash Course",
        "Automate the Boring Stuff with Python","Clean Code","Introduction to Algorithms","Artificial Intelligence: A Modern Approach",
        "Deep Learning with Python","Hands-On Machine Learning with Scikit-Learn and TensorFlow","Think Python","Head First Java",
        "Computer Networking: A Top-Down Approach","Operating System Concepts","Database System Concepts","You Don’t Know JS","Learning SQL",
        "Statistics for Data Science","Mathematics for Machine Learning","Design Patterns: Elements of Reusable Object-Oriented Software",
        "Structure and Interpretation of Computer Programs","Data Science from Scratch","Introduction to the Theory of Computation"]

        def selectbook(event=""):
            value=str(listbox.get(listbox.curselection()))
            x=value
            if (x=="Python Crash Course"):
                self.book_ID.set("BKID0616")
                self.book_title.set("Python Manual")
                self.auther_name.set("Guido van ruusum")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.789")

            elif (x=="Automate the Boring Stuff with Python"):
                self.book_ID.set("BKID0617")
                self.book_title.set("Python stuff automate")
                self.auther_name.set("Shreya Suryavanshi")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.1999")

            elif (x=="Clean Code"):
                self.book_ID.set("BKID0618")
                self.book_title.set("clever men do that")
                self.auther_name.set("Payal Dongre")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.2639")

            elif (x=="Introduction to Algorithms"):
                self.book_ID.set("BKID0619")
                self.book_title.set("Maths by prof tembekar")
                self.auther_name.set("Ganesh Tembhekar")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.599") 

            elif (x=="Artificial Intelligence: A Modern Approach"):
                self.book_ID.set("BKID0620")
                self.book_title.set("The 21st centure with AI")
                self.auther_name.set("Sania Korde")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.2599") 

            elif (x=="Deep Learning with Python"):
                self.book_ID.set("BKID0621")
                self.book_title.set("Python has deep thinking ability")
                self.auther_name.set("Siddhesh Kurkute")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.659") 

            elif (x=="Hands-On Machine Learning with Scikit-Learn and TensorFlow"):
                self.book_ID.set("BKID0622")
                self.book_title.set("Tenson flow the father of university")
                self.auther_name.set("Aryan Bhor")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.564")

            elif (x=="Think Python"):
                self.book_ID.set("BKID0623")
                self.book_title.set("Pthon has own brain")
                self.auther_name.set("Om Bhor")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.339")

            elif (x=="Head First Java"):
                self.book_ID.set("BKID0624")
                self.book_title.set("Java as cleaver as name")
                self.auther_name.set("Gayatri Falke")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.5312")

            elif (x=="Computer Networking: A Top-Down Approach"):
                self.book_ID.set("BKID0625")
                self.book_title.set("CN the wire knowledge")
                self.auther_name.set("Shreya sooryavanshi")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.992")

            elif (x=="Operating System Concepts"):
                self.book_ID.set("BKID0626")
                self.book_title.set("OS learning totural")
                self.auther_name.set("Hrishikesh Jore")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.99")   

            elif (x=="Database System Concepts"):
                self.book_ID.set("BKID0627")
                self.book_title.set("Rdbms vs dbms")
                self.auther_name.set("Gaurav Falke")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.4599")

            elif (x=="You Don’t Know JS"):
                self.book_ID.set("BKID0628")
                self.book_title.set("The new way to start JAVA")
                self.auther_name.set("Gaurav Tamboli")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.592")  

            elif (x=="Learning SQL"):
                self.book_ID.set("BKID0629")
                self.book_title.set("Table in python by sql")
                self.auther_name.set("Shravani Jore")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.100")

            elif (x=="Learning SQL"):
                self.book_ID.set("BKID0629")
                self.book_title.set("Table in python by sql")
                self.auther_name.set("Shravani Jore")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.100")   

            elif (x=="Statistics for Data Science"):
                self.book_ID.set("BKID0630")
                self.book_title.set("Ai ml incomplete without statistics")
                self.auther_name.set("Shruti Jore")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.644") 

            elif (x=="Mathematics for Machine Learning"):
                self.book_ID.set("BKID0631")
                self.book_title.set("Maths World")
                self.auther_name.set("Sayali Gabhale")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.5669") 

            elif (x=="Design Patterns: Elements of Reusable Object-Oriented Software"):
                self.book_ID.set("BKID0632")
                self.book_title.set("Design with beauti shreya")
                self.auther_name.set("Shreya Suryavanshi")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.7529")   

            elif (x=="Structure and Interpretation of Computer Programs"):
                self.book_ID.set("BKID0633")
                self.book_title.set("The Next Generation Of InformationTechnology")
                self.auther_name.set("Shubham Jore")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.799")   

            elif (x=="Data Science from Scratch"):
                self.book_ID.set("BKID0634")
                self.book_title.set("Data Science with Sayali Pawar")
                self.auther_name.set("Sayali Pawar")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.990")

            elif (x=="Introduction to the Theory of Computation"):
                self.book_ID.set("BKID0635")
                self.book_title.set("Maths Tia Up with IITIAN")
                self.auther_name.set("Jethalal Shinde")

                d1=datetime.datetime.today()
                d2=datetime.timedelta(days=15)
                d3=d1+d2
                self.date_borrow.set(d1)
                self.date_due.set(d3)
                self.days_on_due.set(15)
                self.late_return_fine.set("Rs. 50")
                self.date_over_due.set("No")
                self.actual_fine.set("Rs.1550")        


        listbox=Listbox(DataFrameRight,font=("times new roman",12,"bold"),width=20,height=16)
        listbox.bind("<<ListboxSelect>>",selectbook)
        listbox.grid(row=0,column=0,padx=4)
        listscroolbar.config(command=listbox.yview)
        for item in listbookes:
            listbox.insert(END,item)

        frameButton=Frame(self.root,bd=12,relief=RIDGE,padx=20,bg="powder blue")
        frameButton.place(x=0,y=530,width=1530,height=60) 

        btnadddata = Button(frameButton,command=self.adda_data,text="Add Data",font=("times new roman",12,"bold"),width=26,bg="blue",fg="white")
        btnadddata.grid(row=0,column=0)

        btnshowdata = Button(frameButton,command=self.showData,text="Show data",font=("times new roman",12,"bold"),width=26,bg="blue",fg="white")
        btnshowdata.grid(row=0,column=1)

        btnupdate = Button(frameButton,command=self.update,text="Update",font=("times new roman",12,"bold"),width=26,bg="blue",fg="white")
        btnupdate.grid(row=0,column=2)

        btndelete = Button(frameButton,command=self.delete,text="Delete",font=("times new roman",12,"bold"),width=26,bg="blue",fg="white")
        btndelete.grid(row=0,column=3)

        btnreset = Button(frameButton,command=self.reset,text="Reset",font=("times new roman",12,"bold"),width=26,bg="blue",fg="white")
        btnreset.grid(row=0,column=4)

        btnexit = Button(frameButton,command=self.iExit,text="Exit",font=("times new roman",12,"bold"),width=26,bg="blue",fg="white")
        btnexit.grid(row=0,column=5)

        frameDetails=Frame(self.root,bd=12,relief=RIDGE,padx=20,bg="powder blue")
        frameDetails.place(x=0,y=600,width=1530,height=190) 

        table_frame=Frame(frameDetails,bd=6,relief=RIDGE,bg="powder blue")
        table_frame.place(x=0,y=2,width=1460,height=163)

        xscrool=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        yscrool=ttk.Scrollbar(table_frame,orient=VERTICAL)


        self.library_table=ttk.Treeview(table_frame,columns=("membertype","prn_no","student_id","firstname",
                                                             "lastname","address1","address2","postal_code",
                                                             "mobile_no","book_id","book_title","auther_name",
                                                             "date_borrow","date_due","days_on_books","late_return_fine",
                                                             "date_over_due","actual_fine"),xscrollcommand=xscrool.set, yscrollcommand=yscrool.set)
        
        xscrool.pack(side=BOTTOM,fill=X)
        yscrool.pack(side=RIGHT,fill=Y)

        xscrool.config(command=self.library_table.xview)
        yscrool.config(command=self.library_table.yview)

        self.library_table.heading("membertype",text="Member Type")
        self.library_table.heading("prn_no",text="PRN No.")
        self.library_table.heading("student_id",text="Student ID")
        self.library_table.heading("firstname",text="First Name")
        self.library_table.heading("lastname",text="Last Name")
        self.library_table.heading("address1",text="Address 1")
        self.library_table.heading("address2",text="Address 2")
        self.library_table.heading("postal_code",text="Postal code")
        self.library_table.heading("mobile_no",text="Mobile No.")
        self.library_table.heading("book_id",text="Book ID")
        self.library_table.heading("book_title",text="Book Title")
        self.library_table.heading("auther_name",text="Auther Name")
        self.library_table.heading("date_borrow",text="Date Borrow")
        self.library_table.heading("date_due",text="Date_due")
        self.library_table.heading("days_on_books",text="Days on Books")
        self.library_table.heading("late_return_fine",text="Late Return Fine")
        self.library_table.heading("date_over_due",text="Date Over Due")
        self.library_table.heading("actual_fine",text="Actual Fine")

        self.library_table["show"]="headings"
        self.library_table.pack(fill=BOTH,expand=1)

        self.library_table.column("membertype",width=100)
        self.library_table.column("prn_no",width=100)
        self.library_table.column("student_id",width=100)
        self.library_table.column("firstname",width=100)
        self.library_table.column("lastname",width=100)
        self.library_table.column("address1",width=100)
        self.library_table.column("address2",width=100)
        self.library_table.column("postal_code",width=100)
        self.library_table.column("mobile_no",width=100)
        self.library_table.column("book_id",width=100)
        self.library_table.column("book_title",width=100)
        self.library_table.column("auther_name",width=100)
        self.library_table.column("date_borrow",width=100)
        self.library_table.column("date_due",width=100)
        self.library_table.column("days_on_books",width=100)
        self.library_table.column("late_return_fine",width=100)
        self.library_table.column("date_over_due",width=100)
        self.library_table.column("actual_fine",width=100)

        self.fatch_data()
        self.library_table.bind("<ButtonRelease-1>",self.get_cursor)
        

    def adda_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Hrishi@16",database="Miniproject")
        my_cursor = conn.cursor()
        my_cursor.execute("insert into library values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                                    self.member_var.get(),
                                                                                                                    self.prn_num.get(),
                                                                                                                    self.stu_id.get(),
                                                                                                                    self.first_name.get(),
                                                                                                                    self.last_name.get(),
                                                                                                                    self.address_1.get(),
                                                                                                                    self.address_2.get(),
                                                                                                                    self.postal_code.get(),
                                                                                                                    self.mobile_no.get(),
                                                                                                                    self.book_ID.get(),
                                                                                                                    self.book_title.get(),
                                                                                                                    self.auther_name.get(),
                                                                                                                    self.date_borrow.get(),
                                                                                                                    self.date_due.get(),
                                                                                                                    self.days_on_due.get(),
                                                                                                                    self.late_return_fine.get(),
                                                                                                                    self.date_over_due.get(),
                                                                                                                    self.actual_fine.get()
                                                                                                                ))
        conn.commit()
        self.fatch_data()
        conn.close()

        messagebox.showinfo("Success","Member has been inserted successfully")

    def update(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Hrishi@16",database="Miniproject")
        my_cursor = conn.cursor()
        my_cursor.execute("""
                            UPDATE library SET 
                            Member=%s,
                            Student_ID=%s,
                            First_Name=%s,
                            Last_Name=%s,
                            Address1=%s,
                            Address2=%s,
                            Postal_code=%s,
                            Mobile_NO=%s,
                            Book_Id=%s,
                            Book_Title=%s,
                            Auther_Name=%s,
                            Date_borrow=%s,
                            Date_due=%s,
                            Days_on_book=%s,
                            Late_return_fine=%s,
                            Date_over_due=%s,
                            Actual_fine=%s
                            WHERE PRN_NO=%s
                            """, (
                                    self.member_var.get(),
                                    self.stu_id.get(),
                                    self.first_name.get(),
                                    self.last_name.get(),
                                    self.address_1.get(),
                                    self.address_2.get(),
                                    self.postal_code.get(),
                                    self.mobile_no.get(),
                                    self.book_ID.get(),
                                    self.book_title.get(),
                                    self.auther_name.get(),
                                    self.date_borrow.get(),
                                    self.date_due.get(),
                                    self.days_on_due.get(),
                                    self.late_return_fine.get(),
                                    self.date_over_due.get(),
                                    self.actual_fine.get(),
                                    self.prn_num.get()   
                                    ))
        
        conn.commit()
        self.fatch_data()
        self.reset()
        conn.close()

        messagebox.showinfo("Success","Member has been Updated")
                            

    def fatch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Hrishi@16",database="Miniproject")
        my_cursor = conn.cursor()
        my_cursor.execute("select * from library")
        rows=my_cursor.fetchall()

        if len(rows)!=0:
            self.library_table.delete(*self.library_table.get_children())
            for i in rows:
                self.library_table.insert("",END,values=i)
            conn.commit()
        conn.close()

    def get_cursor(self,event="okdude"):
        cursor_row=self.library_table.focus()
        content=self.library_table.item(cursor_row)
        row=content['values']

        self.member_var.set(row[0]),
        self.prn_num.set(row[1]),
        self.stu_id.set(row[2]),
        self.first_name.set(row[3]),
        self.last_name.set(row[4]),
        self.address_1.set(row[5]),
        self.address_2.set(row[6]),
        self.postal_code.set(row[7]),
        self.mobile_no.set(row[8]),
        self.book_ID.set(row[9]),
        self.book_title.set(row[10]),
        self.auther_name.set(row[11]),
        self.date_borrow.set(row[12]),
        self.date_due.set(row[13]),
        self.days_on_due.set(row[14]),
        self.late_return_fine.set(row[15]),
        self.date_over_due.set(row[16]),
        self.actual_fine.set(row[17]),

    def showData(self):
        self.textbox.insert(END,"Member Type\t\t"+ self.member_var.get() + "\n")
        self.textbox.insert(END,"PRN NO.\t\t"+ self.prn_num.get() + "\n")
        self.textbox.insert(END,"Student ID\t\t"+ self.stu_id.get() + "\n")
        self.textbox.insert(END,"Frist Name\t\t"+ self.first_name.get() + "\n")
        self.textbox.insert(END,"Last Name\t\t"+ self.last_name.get() + "\n")
        self.textbox.insert(END,"Address 1\t\t"+ self.address_1.get() + "\n")
        self.textbox.insert(END,"Address 2\t\t"+ self.address_2.get() + "\n")
        self.textbox.insert(END,"Postal Code\t\t"+ self.postal_code.get() + "\n")
        self.textbox.insert(END,"Mobile No.\t\t"+ self.mobile_no.get() + "\n")
        self.textbox.insert(END,"Book Id\t\t"+ self.book_ID.get() + "\n")
        self.textbox.insert(END,"Book Title\t\t"+ self.book_title.get() + "\n")
        self.textbox.insert(END,"Auther Name\t\t"+ self.auther_name.get() + "\n")
        self.textbox.insert(END,"Date Borrow\t\t"+ self.date_borrow.get() + "\n")
        self.textbox.insert(END,"Date Due\t\t"+ self.date_due.get() + "\n")
        self.textbox.insert(END,"DaysonBook\t\t"+ self.days_on_due.get() + "\n")
        self.textbox.insert(END,"Late Fine\t\t"+ self.late_return_fine.get() + "\n")
        self.textbox.insert(END,"over due\t\t"+ self.date_over_due.get() + "\n")
        self.textbox.insert(END,"Actual fine\t\t"+ self.actual_fine.get() + "\n")

    def reset(self):
        self.member_var.set(""),
        self.prn_num.set(""),
        self.stu_id.set(""),
        self.first_name.set(""),
        self.last_name.set(""),
        self.address_1.set(""),
        self.address_2.set(""),
        self.postal_code.set(""),
        self.mobile_no.set(""),
        self.book_ID.set(""),
        self.book_title.set(""),
        self.auther_name.set(""),
        self.date_borrow.set(""),
        self.date_due.set(""),
        self.days_on_due.set(""),
        self.late_return_fine.set(""),
        self.date_over_due.set(""),
        self.actual_fine.set(""),
        self.textbox.delete("1.0",END)

    def iExit(self):
        iExit=tkinter.messagebox.askyesno("Library management system","Do you want to Exit")
        if iExit>0:
            self.root.destroy()
            return
        
    def delete(self):
        if self.prn_num.get()=="" or self.stu_id.get()=="":
            messagebox.showerror("Error","Fist select the Member")
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="Hrishi@16",database="Miniproject")
            my_cursor = conn.cursor()
            query="delete from library where PRN_NO=%s"
            Value=(self.prn_num.get(),)
            my_cursor.execute(query,Value)

            conn.commit()
            self.fatch_data()
            self.reset()
            conn.close()

            messagebox.showinfo("Success","Member has been successfully Deleted")


if __name__ == "__main__":
    root = Tk()
    obj = LibraryManagementSystem(root)
    root.mainloop()
