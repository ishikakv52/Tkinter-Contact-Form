from tkinter import *
root=Tk()
root.geometry("500x400+200+200")
root.title("Records")
l1=Label(root,text="Enter Name : ",background="Gray",bd=10,relief=RIDGE)
l1.pack()
e1=Entry(root)
e1.pack()
l2=Label(root,text="Enter phone : ",background="Gray",bd=10,relief=RIDGE)
l2.pack()
e2=Entry(root)
e2.pack()
l3=Label(root,text="Enter email : ",background="Gray",bd=10,relief=RIDGE)
l3.pack()
e3=Entry(root)
e3.pack()

def get_data():
    a=e1.get()
    b=e2.get()
    c=e3.get()
    print("Name : ",a)
    print("Phone number : ",b)
    print("Email : ",c)

def save_file():
    a=e1.get()
    b=e2.get()
    c=e3.get()
    file=a
    f=open(file+".txt","w")
    f.write("           DETAILS            "+"\n-----------------------"+"\nName : "+a+"\nPhone number : "+b+"\nEmail : "+c)
    print("File generated successfully")
    f.close()

gbt=Button(root,text="Submit",command=get_data)
gbt.pack()

sbt=Button(root,text="Save as a file",command=save_file)
sbt.pack()

root.mainloop()
