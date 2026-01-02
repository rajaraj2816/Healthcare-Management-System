import os
from datetime import datetime
from tkinter import*
from tkinter import ttk 
import random  #for randowm no. generating
import time #fro time
import datetime

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from tkinter import messagebox

from tkinter import messagebox
import mysql.connector


class Hospital:
    def __init__(self,root):
        self.root=root
        self.root.title("HEALTHCARE MANAGEMENT SYSTEM")
        self.root.geometry("1540x800+0+0")# 1540 is for x axis and 0 for starting from the corner

        # after all making stuffs i made variable
        self.NameofTablets=StringVar()
        self.RefNo=StringVar()
        self.Dose=StringVar()
        self.NoOfTablets=StringVar()
        self.lot=StringVar()
        self.IssuedDate=StringVar()
        self.ExpDate=StringVar()
        self.DailyDose=StringVar()
        self.SideEffect=StringVar()
        self.FurtherInformation=StringVar()
        self.BloodPressure=StringVar()
        self.StorageAdvice=StringVar()
        self.DrivingUsingMachine=StringVar()
        self.HowToUseMedication=StringVar()
        self.PatientID=StringVar()
        self.NHSNumber=StringVar()
        self.PatientName=StringVar()
        self.DOB=StringVar()
        self.PatientAddress=StringVar()
        
        
        lbltitle=Label(self.root,bd=20,relief=RIDGE,text="HEALTHCARE MANAGEMENT SYSTEM", fg="red",bg="white",font=("times new roman",50,"bold"))
        lbltitle.pack(side=TOP,fill=X)

        # relief is 3d border and ridge is border style used on tkinter
        # ===================Dataframe===============
        Dataframe=Frame(self.root, bd=20, relief=RIDGE)
        Dataframe.place(x=0, y=130, width=1530, height=400)

        DataframeLeft=LabelFrame(Dataframe,bd=10,relief=RIDGE,padx=10, 
                                 font=("times new roman",12,"bold"), text="Patient Information")
        DataframeLeft.place(x=0,y=5,width=980,height=350)

        DataframeRight=LabelFrame(Dataframe,bd=10,relief=RIDGE,padx=10, 
                                 font=("times new roman",12,"bold"), text="Prescription")
        DataframeRight.place(x=990,y=5,width=480,height=350)



        # ============================= Button Frame====================


        Buttonframe=Frame(self.root,bd=20,relief=RIDGE)
        Buttonframe.place(x=0,y=530,width=1530,height=70)


# ============================= Details Frame====================


        Detailsframe=Frame(self.root,bd=20,relief=RIDGE)
        Detailsframe.place(x=0,y=600,width=1530,height=190)

# ============================Dataframe Left===================================

        #after writing string variable, put the each variable according to name, textvariable
        lblNameofTablets=Label(DataframeLeft,text="Name of Tablets",font=("times new roman",12,"bold"),padx=2,pady=6)
        lblNameofTablets.grid(row=0,column=0)

        comNameoftablets=ttk.Combobox(DataframeLeft,textvariable=self.NameofTablets,state="readonly",font=("times new roman",12,"bold"),
                                                                                    width=37)
        comNameoftablets["values"]=("Nise","L-Hist Mont","Azithral-500mg","Sumo-650mg","Becapsule","AtoZ Gold","Clavum-625mg")
        comNameoftablets.grid(row=0,column=1) #for the text posn.

        # Sticky tells about the widget side like w means west(left)and it comes tkinters grid layout
        lblref=Label(DataframeLeft,font=("arial",12,"bold"),text="Reference No:",padx=2)
        lblref.grid(row=1,column=0,sticky=W)
        txtref=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.RefNo,width=35)
        txtref.grid(row=1,column=1)


        lblDose=Label(DataframeLeft,font=("arial",12,"bold"),text="Dose:",padx=2,pady=4)
        lblDose.grid(row=2,column=0,sticky=W)
        txtdose=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.Dose,width=35)
        txtdose.grid(row=2,column=1)


        lblNoOfTablets=Label(DataframeLeft,font=("arial",12,"bold"),text="No. Of tablets:",padx=2,pady=6)
        lblNoOfTablets.grid(row=3,column=0,sticky=W)
        txtNoOfTablets=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.NoOfTablets,width=35)
        txtNoOfTablets.grid(row=3,column=1)


        lbllot=Label(DataframeLeft,font=("arial",12,"bold"),text="Lot:",padx=2,pady=4)
        lbllot.grid(row=4,column=0,sticky=W)
        txtlot=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.lot,width=35)
        txtlot.grid(row=4,column=1)


        lblissuedate=Label(DataframeLeft,font=("arial",12,"bold"),text="Issue Date:",padx=2,pady=4)
        lblissuedate.grid(row=5,column=0,sticky=W)
        txtissuedate=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.IssuedDate,width=35)
        txtissuedate.grid(row=5,column=1)


        lblExpDate=Label(DataframeLeft,font=("arial",12,"bold"),text="Exp. Date:",padx=2,pady=4)
        lblExpDate.grid(row=6,column=0,sticky=W)
        txtExpDate=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.ExpDate,width=35)
        txtExpDate.grid(row=6,column=1)


        lblDailyDose=Label(DataframeLeft,font=("arial",12,"bold"),text="Daily Dose:",padx=2,pady=4)
        lblDailyDose.grid(row=7,column=0,sticky=W)
        txtDailyDose=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.DailyDose,width=35)
        txtDailyDose.grid(row=7,column=1)



        lblsideEffect=Label(DataframeLeft,font=("arial",12,"bold"),text="Side Effect:",padx=2,pady=4)
        lblsideEffect.grid(row=8,column=0,sticky=W)
        txtsideEffect=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.SideEffect,width=35)
        txtsideEffect.grid(row=8,column=1)


        lblFurtherInfo=Label(DataframeLeft,font=("arial",12,"bold"),text="Further Information:",padx=2,)
        lblFurtherInfo.grid(row=0,column=2,sticky=W)
        txtFurtherInfo=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.FurtherInformation,width=35)
        txtFurtherInfo.grid(row=0,column=3)



        lblBP=Label(DataframeLeft,font=("arial",12,"bold"),text="Blood Pressure:",padx=2,pady=6)
        lblBP.grid(row=1,column=2,sticky=W)
        txtBP=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.BloodPressure,width=35)
        txtBP.grid(row=1,column=3)


        lblStorage=Label(DataframeLeft,font=("arial",12,"bold"),text="Storage Advice:",padx=2,pady=6)
        lblStorage.grid(row=2,column=2,sticky=W)
        txlStorage=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.StorageAdvice,width=35)
        txlStorage.grid(row=2,column=3)


        lblMedicine=Label(DataframeLeft,font=("arial",12,"bold"),text="Medication:",padx=2,pady=6)
        lblMedicine.grid(row=3,column=2,sticky=W)
        txtMedicine=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.HowToUseMedication,width=35)
        txtMedicine.grid(row=3,column=3)


        lblPatientID=Label(DataframeLeft,font=("arial",12,"bold"),text="Patient ID:",padx=2,pady=6)
        lblPatientID.grid(row=4,column=2,sticky=W)
        txtPatientID=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.PatientID,width=35)
        txtPatientID.grid(row=4,column=3)



        lblNhsNumber=Label(DataframeLeft,font=("arial",12,"bold"),text="NHS Number:",padx=2,pady=6)
        lblNhsNumber.grid(row=5,column=2,sticky=W)
        txtNhsNumber=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.NHSNumber,width=35)
        txtNhsNumber.grid(row=5,column=3)



        lblPatientName=Label(DataframeLeft,font=("arial",12,"bold"),text="patient Name:",padx=2,pady=6)
        lblPatientName.grid(row=6,column=2,sticky=W)
        txtPatientName=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.PatientName,width=35)
        txtPatientName.grid(row=6,column=3)



        lblDOB=Label(DataframeLeft,font=("arial",12,"bold"),text="DOB:",padx=2,pady=6)
        lblDOB.grid(row=7,column=2,sticky=W)
        txtDOB=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.DOB,width=35)
        txtDOB.grid(row=7,column=3)


        lblPatientAddress=Label(DataframeLeft,font=("arial",12,"bold"),text="Patient Address:",padx=2,pady=6)
        lblPatientAddress.grid(row=8,column=2,sticky=W)
        txtPatientAddress=Entry(DataframeLeft,font=("arial",13,"bold"),textvariable=self.PatientAddress,width=35)
        txtPatientAddress.grid(row=8,column=3)



        # =========================DataframeRight=========================
        self.txtPrescription=Text(DataframeRight,font=("arial",12,"bold"),width=47,height=16,padx=2,pady=6)
        self.txtPrescription.grid(row=0,column=0)


        # ==============================buttons=======================================
        btnPrescription=Button(Buttonframe,command=self.iPrescription,text="Prescription",bg="green",fg="White",font=("arial",12,"bold"),width=20,height=1,padx=2,pady=4)
        btnPrescription.grid(row=0,column=0)

        btnPrescriptionData=Button(Buttonframe,text="Prescription Data",command=self.iPrescriptionData,
        bg="green",fg="White",font=("arial",12,"bold"),width=20,height=1,padx=2,pady=4)
        btnPrescriptionData.grid(row=0,column=1)







        

    













        btnUpdate=Button(Buttonframe,command=self.update_data,text="Update",bg="green",fg="White",font=("arial",12,"bold"),width=20,height=1,padx=2,pady=4)
        btnUpdate.grid(row=0,column=2)

        btnDelete=Button(Buttonframe,command=self.idelete,text="Delete",bg="green",fg="White",font=("arial",12,"bold"),width=20,height=1,padx=2,pady=4)
        btnDelete.grid(row=0,column=3)

        btnClear=Button(Buttonframe,command=self.clear,text="Clear",bg="green",fg="White",font=("arial",12,"bold"),width=20,height=1,padx=2,pady=4)
        btnClear.grid(row=0,column=4)

        btnExit=Button(Buttonframe,command=self.iexit,text="Exit",bg="green",fg="White",font=("arial",12,"bold"),width=20,height=1,padx=2,pady=4)
        btnExit.grid(row=0,column=5)









        # ==================print=====================
        btnprint_pdf=Button(Buttonframe,command=self.print_pdf,text="Print",bg="green",fg="White",font=("arial",12,"bold"),width=20,height=1,padx=2,pady=4)
        btnprint_pdf.grid(row=0,column=6)
        





        # ============================Making Table====================================
        # for Scroll bar 2 horizontal and vertica (x and y)
        scroll_x=ttk.Scrollbar(Detailsframe,orient=HORIZONTAL)  # orient is used for making scroll bar hori. or verticla
        scroll_y=ttk.Scrollbar(Detailsframe,orient=VERTICAL)

        self.hospital_table=ttk.Treeview(Detailsframe,column=("Name of Tablets","RefNo","Dose","No. of Tablets",
                                                              "lot","Issue Date","Exp. Date","Daily Dose","Storage","NHS No.",
                                                              "P.Name","DOB","Address"),xscrollcommand=scroll_x,yscrollcommand=scroll_y.set)
       
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)


        scroll_x=ttk.Scrollbar(command=self.hospital_table.xview)
        scroll_y=ttk.Scrollbar(command=self.hospital_table.yview)

        self.hospital_table.heading("Name of Tablets",text="Name of Tablets")
        self.hospital_table.heading("RefNo",text="Reference Number")
        self.hospital_table.heading("Dose",text="Dose")
        self.hospital_table.heading("No. of Tablets",text="No. of Tablets")
        self.hospital_table.heading("lot",text="lot")
        self.hospital_table.heading("Issue Date",text="Issue Date")
        self.hospital_table.heading("Exp. Date",text="Expiry Date")
        self.hospital_table.heading("Daily Dose",text="Daily Dose")
        self.hospital_table.heading("Storage",text="Storage")
        self.hospital_table.heading("NHS No.",text="NHS Number")
        self.hospital_table.heading("P.Name",text="Patient Name")
        self.hospital_table.heading("DOB",text="Date of Birth")
        self.hospital_table.heading("Address",text="Address")

        self.hospital_table["show"]="headings"

        

        self.hospital_table.column("Name of Tablets",width=100)
        self.hospital_table.column("RefNo",width=100)
        self.hospital_table.column("Dose",width=100)
        self.hospital_table.column("No. of Tablets",width=100)
        self.hospital_table.column("lot",width=100)
        self.hospital_table.column("Issue Date",width=100)
        self.hospital_table.column("Exp. Date",width=100)
        self.hospital_table.column("Daily Dose",width=100)
        self.hospital_table.column("Storage",width=100)
        self.hospital_table.column("NHS No.",width=100)
        self.hospital_table.column("P.Name",width=100)
        self.hospital_table.column("DOB",width=100)
        self.hospital_table.column("Address",width=100)

        self.hospital_table.pack(fill=BOTH,expand=1)
        # ===========binding=========
        self.hospital_table.bind("<ButtonRelease-1>",self.get_cursor)

        self.fetch_data()
        

# ======================================Functionality Declaration====================================
    # def iPrescriptionData(self):
    #     if self.NameofTablets.get()=="" or self.RefNo.get()=="":
    #         messagebox.showerror("Error","All Fields are Required")
    #     else:
    #         conn=mysql.connector.connect(host="localhost",username="root",password="RajaRaj51914@",database="hospital_management",port=3306)

    #     # ============================== i am going to make Cursor==================================
    #         my_cursor=conn.cursor()
    #         my_cursor.execute("insert into hospital values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,)",(
    #                                                                 self.NameofTablets.get(),
    #                                                                 self.RefNo.get(),
    #                                                                 self.Dose.get(),
    #                                                                 self.NoOfTablets.get(),
    #                                                                 self.lot.get(),
    #                                                                 self.IssuedDate.get(),
    #                                                                 self.ExpDate.get(),
    #                                                                 self.DailyDose.get(),
    #                                                                 self.StorageAdvice.get(),
    #                                                                 self.NHSNumber.get(),
    #                                                                 self.PatientName.get(),
    #                                                                 self.DOB.get(),
    #                                                                 self.PatientAddress.get(),
                                                                
    #                                                             ))
    #         conn.commit()
    #         conn.close()



    def iPrescriptionData(self):
        if self.NameofTablets.get()=="" or self.RefNo.get()=="":
            messagebox.showerror("Error","All Fields are Required")
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="RajaRaj51914@",database="hospital_management",port=3306)

        # ============================== i am going to make Cursor==================================
            my_cursor=conn.cursor()
            my_cursor.execute("""
                    INSERT INTO hospital(
                    NameOfTablets, RefNo, Dose, NoOfTablets, Lot,
                    IssuedDate, ExpDate, DailyDose, StorageAdvice,
                    NHSNumber, PatientName, DOB, PatientAddress
    )
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
""",(
    self.NameofTablets.get(),
    self.RefNo.get(),
    self.Dose.get(),
    self.NoOfTablets.get(),
    self.lot.get(),
    self.IssuedDate.get(),
    self.ExpDate.get(),
    self.DailyDose.get(),
    self.StorageAdvice.get(),
    self.NHSNumber.get(),
    self.PatientName.get(),
    self.DOB.get(),
    self.PatientAddress.get()
))
            conn.commit()
            self.fetch_data()

            messagebox.showinfo("Success", "Record has been submitted")


            conn.close()

# ================for update button========================
    # def update(self):
    #     conn=mysql.connector.connect(host="localhost",username="root",password="RajaRaj51914@",database="hospital_management",port=3306)
    #     my_cursor=conn.cursor()
    #     my_cursor.execute("update hospital set NameofTablets=%s,RefNo%s,Dose=%s,NoOfTablets=%s,lot=%s,IssuedDate=%s,ExpDate=%s,DailyDose=%s,StorageAdvice=%s,NHSNumber=%s,PatientName=%s,DOB=%s,PatientAddress=%s",(
    #                                     self.NameofTablets.get(),
    #                                     self.RefNo.get(),
    #                                     self.Dose.get(),
    #                                     self.NoOfTablets.get(),
    #                                     self.lot.get(),
    #                                     self.IssuedDate.get(),
    #                                     self.ExpDate.get(),
    #                                     self.DailyDose.get(),
    #                                     self.StorageAdvice.get(),
    #                                     self.NHSNumber.get(),
    #                                     self.PatientName.get(),
    #                                     self.DOB.get(),
    #                                     self.PatientAddress.get()
    #     ))
    def update_data(self):
        conn = mysql.connector.connect(
            host="localhost",
            username="root",
            password="RajaRaj51914@",
            database="hospital_management",
            port=3306
        )
        my_cursor = conn.cursor()

        query = """
            UPDATE hospital
            SET 
                NameofTablets = %s,
                RefNo = %s,
                Dose = %s,
                NoOfTablets = %s,
                lot = %s,
                IssuedDate = %s,
                ExpDate = %s,
                DailyDose = %s,
                StorageAdvice = %s,
                NHSNumber = %s,
                PatientName = %s,
                DOB = %s,
                PatientAddress = %s
            WHERE RefNo = %s
        """

        values = (
            self.NameofTablets.get(),
            self.RefNo.get(),
            self.Dose.get(),
            self.NoOfTablets.get(),
            self.lot.get(),
            self.IssuedDate.get(),
            self.ExpDate.get(),
            self.DailyDose.get(),
            self.StorageAdvice.get(),
            self.NHSNumber.get(),
            self.PatientName.get(),
            self.DOB.get(),
            self.PatientAddress.get(),

        # WHERE condition value
            self.RefNo.get()
        )

        my_cursor.execute(query, values)
        conn.commit()
        self.fetch_data()
        self.hospital_table.update_idletasks()

        messagebox.showinfo("Success", "Record has been Updated Successfully")
        conn.close()

        
    

    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="RajaRaj51914@",database="hospital_management",port=3306)
        my_cursor=conn.cursor()
        my_cursor.execute("select * from hospital")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.hospital_table.delete(*self.hospital_table.get_children())
            for i in rows:
                self.hospital_table.insert("",END,values=i)
            
            conn.close()


# ===========================this function for down all data will reflect on specific field while selecting and event variable is for bind================
    def get_cursor(self,event=""):
        cursor_row=self.hospital_table.focus()
        content=self.hospital_table.item(cursor_row)
        row=content["values"]
        self.NameofTablets.set(row[0])
        
        self.RefNo.set(row[1])
        self.Dose.set(row[2])
        self.NoOfTablets.set(row[3])
        self.lot.set(row[4])
        self.IssuedDate.set(row[5])
        self.ExpDate.set(row[6])
        self.DailyDose.set(row[7])

        self.StorageAdvice.set(row[8])
        self.NHSNumber.set(row[9])
        self.PatientName.set(row[10])
        self.DOB.set(row[11])
        self.PatientAddress.set(row[12])



    #    =========================for prescription button function and \t is for the space=======================
    # def iPrescription(self):
    #     self.txtPrescription.insert(END,"Name of Tablets:\t\t\t"+self.NameofTablets.get()+"/n")

    #     self.txtPrescription.insert(END,"Reference No.:\t\t\t"+self.RefNo.get()+"/n")
    #     self.txtPrescription.insert(END,"Dose:\t\t\t"+self.Dose.get()+"/n")
    #     self.txtPrescription.insert(END,"Number of Tablets:\t\t\t"+self.NoOfTablets.get()+"/n")
    #     self.txtPrescription.insert(END,"Lot:\t\t\t"+self.lot.get()+"/n")
    #     self.txtPrescription.insert(END,"Issue Date:\t\t\t"+self.IssuedDate.get()+"/n")
    #     self.txtPrescription.insert(END,"Exp Date:\t\t\t"+self.ExpDate.get()+"/n")
    #     self.txtPrescription.insert(END,"Daily Dose:\t\t\t"+self.DailyDose.get()+"/n")
    #     self.txtPrescription.insert(END,"Side Effect:\t\t\t"+self.SideEffect.get()+"/n")
    #     self.txtPrescription.insert(END,"Further Information:\t\t\t"+self.FurtherInformation.get()+"/n")
    #     self.txtPrescription.insert(END,"Storage Advice:\t\t\t"+self.StorageAdvice.get()+"/n")
    #     self.txtPrescription.insert(END,"DrivingUsingMachince:\t\t\t"+self.DrivingUsingMachine.get()+"/n")
    #     self.txtPrescription.insert(END,"Patient ID:\t\t\t"+self.PatientID.get()+"/n")
    #     self.txtPrescription.insert(END,"NHS Number:\t\t\t"+self.NHSNumber.get()+"/n")
    #     self.txtPrescription.insert(END,"Patient Name:\t\t\t"+self.PatientName.get()+"/n")
    #     self.txtPrescription.insert(END,"Date Of Birth:\t\t\t"+self.DOB.get()+"/n")
    #     self.txtPrescription.insert(END,"Patient Address:\t\t\t"+self.PatientAddress.get()+"/n")

    def iPrescription(self):
            self.txtPrescription.delete("1.0", END)
            self.txtPrescription.insert(END, "===============================================\n")
            self.txtPrescription.insert(END, "                    HOSPITAL PRESCRIPTION\n")
            self.txtPrescription.insert(END, "===============================================\n\n")

            self.txtPrescription.insert(END, f"Name of Tablets:\t\t{self.NameofTablets.get()}\n")
            self.txtPrescription.insert(END, f"Reference No.:\t\t\t{self.RefNo.get()}\n")
            self.txtPrescription.insert(END, f"Dose:\t\t\t{self.Dose.get()}\n")
            self.txtPrescription.insert(END, f"Number of Tablets:\t\t\t{self.NoOfTablets.get()}\n")
            self.txtPrescription.insert(END, f"Lot No.:\t\t\t{self.lot.get()}\n")
            self.txtPrescription.insert(END, f"Issue Date:\t\t\t{self.IssuedDate.get()}\n")
            self.txtPrescription.insert(END, f"Expiry Date:\t\t\t{self.ExpDate.get()}\n")
            self.txtPrescription.insert(END, f"Daily Dose:\t\t\t{self.DailyDose.get()}\n")
            self.txtPrescription.insert(END, f"Side Effect:\t\t\t{self.SideEffect.get()}\n")
            self.txtPrescription.insert(END, f"Further Information:\t\t\t{self.FurtherInformation.get()}\n")
            self.txtPrescription.insert(END, f"Storage Advice:\t\t\t{self.StorageAdvice.get()}\n")
            self.txtPrescription.insert(END, f"Driving Using Machine:\t\t{self.DrivingUsingMachine.get()}\n")
            self.txtPrescription.insert(END, f"Patient ID:\t\t\t{self.PatientID.get()}\n")
            self.txtPrescription.insert(END, f"NHS Number:\t\t\t{self.NHSNumber.get()}\n")
            self.txtPrescription.insert(END, f"Patient Name:\t\t\t{self.PatientName.get()}\n")
            self.txtPrescription.insert(END, f"Date Of Birth:\t\t\t{self.DOB.get()}\n")
            self.txtPrescription.insert(END, f"Patient Address:\t\t\t{self.PatientAddress.get()}\n\n")

            self.txtPrescription.insert(END, "------------------------------------------------------------\n")
            self.txtPrescription.insert(END, "                 *** Doctor's Signature ***\n")
            self.txtPrescription.insert(END, "------------------------------------------------------------\n")
            # here i'm using pillow for intallation i used pip install pillow for signature
            from PIL import Image, ImageTk

            signature = Image.open("D:\Python Project\signature new.png")   # Your uploaded image
            signature = signature.resize((160, 80))   # adjust size
            self.signature_image = ImageTk.PhotoImage(signature)

            self.txtPrescription.image_create(END, image=self.signature_image)

            self.txtPrescription.insert(END, "\n\nDoctor Stamp:\n", "subheader")

            stamp = Image.open("D:\Python Project\stamp 2.jpg")
            stamp = stamp.resize((140, 140))
            self.doc_stamp = ImageTk.PhotoImage(stamp)
            self.txtPrescription.image_create(END, image=self.doc_stamp)


            # ====================for delete button==============
    def idelete(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="RajaRaj51914@",database="hospital_management",port=3306)
        my_cursor=conn.cursor()
        # writing query
        query="delete from hospital where RefNo=%s"
        # value=self.RefNo.get()
        # my_cursor.execute(query,value)
        # above was error due to value is not tuple/list/dict
        value = (self.RefNo.get(),)   # <-- A tuple
        my_cursor.execute(query, value)


        conn.commit()
        conn.close()
        self.fetch_data()
        messagebox.showinfo("Delete","Patient has been deleted successfully")



        # for clear button===========================================
    def clear(self):
        self.NameofTablets.set("")
        self.RefNo.set(""),
        self.Dose.set(""),
        self.NoOfTablets.set(""),
        self.lot.set(""),
        self.IssuedDate.set(""),
        self.ExpDate.set(""),
        self.DailyDose.set(""),
        self.StorageAdvice.set(""),
        self.NHSNumber.set(""),
        self.PatientName.set(""),
        self.DOB.set(""),
        self.PatientAddress.set(""),
        self.FurtherInformation.set(""),
        self.SideEffect.set(""),
        self.BloodPressure.set(""),
        self.HowToUseMedication.set(""),
        self.PatientID.set(""),
        self.txtPrescription.delete("1.0",END)



        # ===============for exit button===============
    def iexit(self):
        iexit=messagebox.askyesno("Healthcare Management System","Confirm You want to exit?")
        if iexit>0:
            root.destroy()



#             for print, i installed pip reportlab============================


    # def print_pdf(self):
    #     from reportlab.platypus import SimpleDocTemplate, Paragraph
    #     from reportlab.lib.styles import getSampleStyleSheet
    #     from reportlab.lib.pagesizes import A4
    #     from tkinter import messagebox

    #     prescription_text = self.txtPrescription.get("1.0", "end-1c")

    #     if not prescription_text.strip():
    #         messagebox.showerror("Error", "Prescription is empty")
    #         return

    # # Save to Downloads folder
    #     download_path = os.path.join(os.path.expanduser("~"), "Downloads")
    #     filename = os.path.join(download_path, "prescription.pdf")

    #     doc = SimpleDocTemplate(filename, pagesize=A4)
    #     styles = getSampleStyleSheet()
    #     flow = []

    #     for line in prescription_text.split("\n"):
    #         if line.strip():
    #             flow.append(Paragraph(line, styles["Normal"]))

    #     doc.build(flow)
    #     os.startfile(filename)   # Windows only


    #     messagebox.showinfo("Success", f"PDF saved in Downloads\n{filename}")
    def print_pdf(self):
        import os
        from datetime import datetime
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.units import inch
        from tkinter import messagebox

    # Get prescription text
        prescription_text = self.txtPrescription.get("1.0", "end-1c")

        if not prescription_text.strip():
            messagebox.showerror("Error", "Prescription is empty")
            return

    # Save to Downloads
        download_path = os.path.join(os.path.expanduser("~"), "Downloads")
        filename = os.path.join(download_path, "prescription.pdf")

        doc = SimpleDocTemplate(filename, pagesize=A4)
        styles = getSampleStyleSheet()
        flow = []

    # ---------- HEADER ----------
        title_style = ParagraphStyle("title", parent=styles["Title"], alignment=1)
        flow.append(Paragraph("HEALTHCARE MANAGEMENT SYSTEM", title_style))
        flow.append(Paragraph("Near Bus Stand, New Delhi | Ph: 9876543210", styles["Normal"]))
        flow.append(Spacer(1, 0.2 * inch))

    # ---------- DATE ----------
        today = datetime.now().strftime("%d-%m-%Y")
        flow.append(Paragraph(f"<b>Date:</b> {today}", styles["Normal"]))
        flow.append(Spacer(1, 0.2 * inch))

    # ---------- PRESCRIPTION ----------
        flow.append(Paragraph("<b>Rx</b>", styles["Heading2"]))
        flow.append(Spacer(1, 0.1 * inch))

        for line in prescription_text.split("\n"):
            if line.strip():
                flow.append(Paragraph(line, styles["Normal"]))
                flow.append(Spacer(1, 0.1 * inch))

    # ---------- SIGNATURE ----------
        flow.append(Spacer(1, 0.5 * inch))
        signature_path = "D:\Python Project\signature new.png"
        if os.path.exists(signature_path):
            flow.append(Image(signature_path, width=2 * inch, height=1 * inch))
            flow.append(Paragraph("<b>Doctor Signature</b>", styles["Normal"]))

    # ---------- STAMP ----------
        stamp_path = "D:\Python Project\stamp 2.jpg"
        if os.path.exists(stamp_path):
            flow.append(Spacer(1, 0.2 * inch))
            flow.append(Image(stamp_path, width=1.5 * inch, height=1.5 * inch))

    # Build PDF
        doc.build(flow)
        os.startfile(filename)

        messagebox.showinfo("Success", "Prescription PDF saved with signature and stamp!")







            




    














root=Tk()
ob=Hospital(root)
root.mainloop()