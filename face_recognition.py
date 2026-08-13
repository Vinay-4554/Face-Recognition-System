from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np
from time import strftime
from datetime import datetime

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
    #Background    
        img = Image.open(r"Image\Face_Recognition.jpg")
        img = img.resize((1530,790),Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        bg_img = Label(self.root, image=self.photoimg)
        bg_img.place(x=0, y=0, width=1530, height=790)
        
    #Button
        b = Button(bg_img, text="Recognize Face", cursor="hand2", command=self.face_recognition, font=("arial rounded MT bold", 16, "bold"),bg="#ff0800", fg="white")
        b.place(x=290, y=330, width=199, height=50)
        
        
#Mark Attendance Function
    def mark_attendance(self, i, r, n, d):
        with open("Attendance.csv", "r+", newline="\n") as f:
            myDataList = f.readlines()
            name_list = []
            for line in myDataList:
                entry = line.split((","))
                name_list.append(entry[0])
            if((i not in name_list)) and (r not in name_list) and (n not in name_list) and (d not in name_list):
                now = datetime.now()
                d1 = now.strftime("%d/%m/%Y")
                dtString = now.strftime("%H:%M:%S")
                f.writelines(f"\n{i}, {r}, {n}, {d}, {dtString}, {d1}, Present")      
        
#Face Recognition
    def face_recognition(self):
        def draw_boundry(img, classifier, scalefactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scalefactor, minNeighbors)
            
            coord = []
            
            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x+w, y+h), (0,255,0), 3)
                id, predict = clf.predict(gray_image[y:y+h, x:x+w])
                confidence = int((100*(1-predict/300)))
                
                
            #Connect MySQL    
                conn = mysql.connector.connect(host="localhost", username="root", password="Arjun@2004", database="face_recognizer")
                my_cursor = conn.cursor()
                
                my_cursor.execute("select Name from student where Student_id = " + str(id))
                n = my_cursor.fetchone()
                n = "".join(n)
                
                my_cursor.execute("select Roll from student where Student_id = " + str(id))
                r = my_cursor.fetchone()
                r = "".join(r)
                
                my_cursor.execute("select Dep from student where Student_id = " + str(id))
                d = my_cursor.fetchone()
                d = "".join(d)
                
                my_cursor.execute("select Student_id from student where Student_id = " + str(id))
                i = my_cursor.fetchone()
                i = "".join(i)
                
                if confidence > 77:
                    cv2.putText(img, f"ID : {i}", (x, y-75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 3)
                    cv2.putText(img, f"Roll No : {r}", (x, y-55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 3)
                    cv2.putText(img, f"Name : {n}", (x, y-30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 3)
                    cv2.putText(img, f"Department : {d}", (x, y-5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 3)
                    self.mark_attendance(i, r, n, d)
                
                else:
                    cv2.rectangle(img, (x, y), (x+w, y+h), (0,0,255), 3)
                    cv2.putText(img, f"Unknown Face", (x, y-5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 3)
                    
                coord = [x, y, w, h]
                
            return coord
        
    #Face Recognition Function
        def recognize(img, clf, faceCascade):
            coord = draw_boundry(img, faceCascade, 1.1, 10, (255,25,255), "Face", clf)
            return img
        
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")
        
        video_cap = cv2.VideoCapture(0)
        
        while True:
            ret, img=video_cap.read()
            img = recognize(img, clf, faceCascade)
            cv2.imshow("Welcome to Face Recognizer", img)
            
            if cv2.waitKey(1) == 13:
                break
        video_cap.release()
        cv2.destroyAllWindows()
                       
        
if __name__ == "__main__":
    root=Tk()
    obj = Face_Recognition(root)
    root.mainloop 
