from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import csv
from tkinter import filedialog

mydata = []

class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Attendance")
        
    #Variables
        self.var_atten_id = StringVar()
        self.var_atten_roll = StringVar()
        self.var_atten_name = StringVar()
        self.var_atten_dep = StringVar()
        self.var_atten_time = StringVar()
        self.var_atten_date = StringVar()
        self.var_atten_attendance = StringVar()
        
    #Background 
        img = Image.open(r"Image\Background.png")
        img = img.resize((1530,790),Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        bg_img = Label(self.root, image=self.photoimg)
        bg_img.place(x=0, y=0, width=1530, height=790)
        
    #Title    
        img1 = Image.open(r"D:\Application\Image\Title1.jpg")
        img1 = img1.resize((1400,170),Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        first_label = Label(bg_img, image = self.photoimg1)
        first_label.place(x=50, y=20, width = 1400, height = 170)
        
    #Main Frame
        main_frame = Frame(bg_img, bd=4, bg="white")
        main_frame.place(x=25, y=200, width=1480, height=565)
        
    #Left Label Frame
        Left_frame = LabelFrame(main_frame, bd=4, bg="white", relief=RIDGE, font=("arial rounded MT bold", 12))
        Left_frame.place(x=10, y=10, width=440, height=545)
        
    #Student Attendance Details
        stud_attendance_details = LabelFrame(Left_frame, bd=4, bg="white", relief=RIDGE, text=" Student Attendance Details ", font=("arial rounded MT bold", 13, "bold"))
        stud_attendance_details.place(x=10, y=5, width=410, height=334)
        
    #Student ID
        attendanceID_label = Label(stud_attendance_details, text="Student ID :", font=("arial rounded MT bold", 11, "bold"), bg="white")
        attendanceID_label.grid(row=0, column=0, padx=15, pady=11, sticky=W)
        
        attendanceID_entry = Entry(stud_attendance_details, bd=2, textvariable=self.var_atten_id, font=("arial rounded MT bold", 11))
        attendanceID_entry.grid(row=0, column=1, padx=1, pady=11, sticky=W)
        
    #Roll No
        roll_label = Label(stud_attendance_details, text="Roll :", font=("arial rounded MT bold", 11, "bold"), bg="white")
        roll_label.grid(row=1, column=0, padx=15, pady=10, sticky=W)
        
        roll_entry = Entry(stud_attendance_details, bd=2, textvariable=self.var_atten_roll, width=20, font=("arial rounded MT bold", 11))
        roll_entry.grid(row=1, column=1, padx=1, pady=10, sticky=W)
        
    #Student Name
        name_label = Label(stud_attendance_details, text="Name :", font=("arial rounded MT bold", 11, "bold"), bg="white")
        name_label.grid(row=2, column=0, padx=15, pady=10, sticky=W)
        
        name_entry = Entry(stud_attendance_details, bd=2, textvariable=self.var_atten_name, width=20, font=("arial rounded MT bold", 11))
        name_entry.grid(row=2, column=1, padx=1, pady=10, sticky=W)
        
    #Department
        dep_label = Label(stud_attendance_details, text="Department :", font=("arial rounded MT bold", 11, "bold"), bg="white")
        dep_label.grid(row=3, column=0, padx=15, pady=10, sticky=W)
        
        dep_entry = Entry(stud_attendance_details, bd=2, textvariable=self.var_atten_dep, width=20, font=("arial rounded MT bold", 11))
        dep_entry.grid(row=3, column=1, padx=1, pady=10, sticky=W)
        
    #Time
        time_label = Label(stud_attendance_details, text="Time :", font=("arial rounded MT bold", 11, "bold"), bg="white")
        time_label.grid(row=4, column=0, padx=15, pady=10, sticky=W)
        
        time_entry = Entry(stud_attendance_details, bd=2, textvariable=self.var_atten_time, width=20, font=("arial rounded MT bold", 11))
        time_entry.grid(row=4, column=1, padx=1, pady=10, sticky=W)
        
    #Date
        date_label = Label(stud_attendance_details, text="DOB :", font=("arial rounded MT bold", 11, "bold"), bg="white")
        date_label.grid(row=5, column=0, padx=15, pady=10, sticky=W)
        
        date_entry = Entry(stud_attendance_details, textvariable=self.var_atten_date, width=20, font=("arial rounded MT bold", 11))
        date_entry.grid(row=5, column=1, padx=1, pady=10, sticky=W)
        
    #Attendance Status
        attendance_label = Label(stud_attendance_details, text="Attendance Status :", font=("arial rounded MT bold", 11, "bold"), bg="white")
        attendance_label.grid(row=6, column=0, padx=15, pady=10, sticky=W)
        
        attendance_combo = ttk.Combobox(stud_attendance_details, textvariable=self.var_atten_attendance, font=("arial rounded MT bold", 11), state="readonly", width=18)
        attendance_combo["values"]=("Status", "Present", "Absent")
        attendance_combo.current(0)
        attendance_combo.grid(row=6, column=1, padx=1, pady=10, sticky=W)    

    #Button Frame
        btn_frame = Frame(Left_frame, bd=4, bg="white", relief=RIDGE)
        btn_frame.place(x=10, y=349, width=410, height=177)
        
    #Import CSV Button
        import_csv_button = Button(btn_frame, text="Import CSV", command=self.importCvs, width=26, font=("arial rounded MT bold", 16, "bold"), bg="green", fg="white")
        import_csv_button.grid(row=0, column=0, pady=10, padx=13)
        
    #Export CSV Button
        export_csv_button = Button(btn_frame, text="Export CSV", command=self.exportCsv, width=26, font=("arial rounded MT bold", 16, "bold"), bg="blue", fg="white")
        export_csv_button.grid(row=1, column=0, pady=1)  
        
    #Reset Button
        reset_button = Button(btn_frame, text="Reset", command=self.reset_data, width=26, font=("arial rounded MT bold", 16, "bold"), bg="red", fg="white")
        reset_button.grid(row=3, column=0, pady=10)



        
        
    #Right Label Frame
        Right_frame = LabelFrame(main_frame, bd=4, bg="white", relief=RIDGE, font=("arial rounded MT bold", 12))
        Right_frame.place(x=460, y=10, width=1000, height=545)
        
    #Attandance Details
        attendance_details_frame = LabelFrame(Right_frame, bd=4, bg="white", relief=RIDGE, text=" Attandance Details ", font=("arial rounded MT bold", 13, "bold"))
        attendance_details_frame.place(x=10, y=5, width=970, height=521)
    
    #Scroll Bar
        scroll_x = ttk.Scrollbar(attendance_details_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(attendance_details_frame, orient=VERTICAL)
    
    #Attendance Report Table
        self.AttendanceReportTable = ttk.Treeview(attendance_details_frame, column=("ID", "Roll", "Name", "Department", "Time", "Date", "Attendance"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        
        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)
        
        self.AttendanceReportTable.heading("ID", text="Student ID")
        self.AttendanceReportTable.heading("Roll", text="Roll No.")
        self.AttendanceReportTable.heading("Name", text="Name")
        self.AttendanceReportTable.heading("Department", text="Department")
        self.AttendanceReportTable.heading("Time", text="Time")
        self.AttendanceReportTable.heading("Date", text="Date")
        self.AttendanceReportTable.heading("Attendance", text="Attendance")
        
        self.AttendanceReportTable["show"] = "headings"
        
        self.AttendanceReportTable.column("ID", width=100)
        self.AttendanceReportTable.column("Roll", width=100)
        self.AttendanceReportTable.column("Name", width=100)
        self.AttendanceReportTable.column("Department", width=100)
        self.AttendanceReportTable.column("Time", width=100)
        self.AttendanceReportTable.column("Date", width=100)
        self.AttendanceReportTable.column("Attendance", width=100)
        
        self.AttendanceReportTable.pack(fill=BOTH, expand=1)
        
        self.AttendanceReportTable.bind("<ButtonRelease>", self.get_cursor)
        
#Fetch Data
    def fetchData(self, rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("", END, values=i)
           
#Import CSV 
    def importCvs(self):
        global mydata
        mydata.clear()
        file_name = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"), ("*All File", "*.*")), parent=self.root)
        with open(file_name) as myfile:
            csvread = csv.reader(myfile, delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetchData(mydata)
            
#Export CSV
    def exportCsv(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data", "No Data Found to Export", parent=self.root)
                return False
            file_name = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Save CSV", filetypes=(("CSV File", "*.csv"), ("*All File", "*.*")), parent=self.root)
            with open(file_name, mode="w", newline="") as myfile:
                exp_write = csv.writer(myfile, delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export", "Your Data Exported to "+os.path.basename(file_name)+" Successfully")
        except Exception as es:
                messagebox.showerror("Error", f"Due To : {str(es)}", parent=self.root) 
                
#Cursor
    def get_cursor(self, event=""):
        cursor_row = self.AttendanceReportTable.focus()
        content = self.AttendanceReportTable.item(cursor_row)
        
        rows = content['values']
        self.var_atten_id.set(rows[0])
        self.var_atten_roll.set(rows[1])
        self.var_atten_name.set(rows[2])
        self.var_atten_dep.set(rows[3])
        self.var_atten_time.set(rows[4])
        self.var_atten_date.set(rows[5])
        self.var_atten_attendance.set(rows[6])
            
#Reset 
    def reset_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendance.set("")

if __name__ == "__main__":
    root=Tk()
    obj = Attendance(root)
    root.mainloop 
