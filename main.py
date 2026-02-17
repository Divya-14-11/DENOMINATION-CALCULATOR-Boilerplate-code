from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk

# Setting up Main Window
window=Tk()
window.title("dinomination counter")
window.geometry("650x400")
window.configure(bg="light blue")
# Adding Image and Labels in the Main Window
upload=Image.open("app_img.jpg")
# Resize the image using resize() method
upload=upload.resize((300,300))
image=ImageTk.PhotoImage(upload)
l=Label(window,image=image,bg="light blue")
l.place(x=180,y=20)

# Function to display a messagebox and proceed if OK is clicked
l1=Label(window,text="hey user welcome to denomination application",bg="light blue")
l1.place(relx=0.5,y=340,anchor=CENTER)
# Adding Buttons to the main window
def message():
    msgbox=messagebox.showinfo("alert","do you want to calculate the dinomination count")
    if msgbox=="ok":
        topwindow()

b1=Button(window,text="let's get started",command=message,bg="brown",fg="white")
b1.place(x=260,y=360)
# Function for opening new/top window
def topwindow():
    top=Toplevel()
    top.title("dinomination calculator")
    top.configure(bg="light grey")
    top.geometry("600x450")
    lbl=Label(top,text="enter total amount",bg="light grey")
    entry=Entry(top)
    lbl.place(x=250,y=10)
    entry.place(x=200,y=80)
    l5=Label(top,text="500",bg="light grey")
    l6=Label(top,text="200",bg="light grey")
    l7=Label(top,text="100",bg="light grey")
    l8=Label(top,text="50",bg="light grey")
    l9=Label(top,text="20",bg="light grey")
    l10=Label(top,text="10",bg="light grey")
    l11=Label(top,text="1",bg="light grey")
    t1=Entry(top)
    t2=Entry(top)
    t3=Entry(top)
    t4=Entry(top)
    t5=Entry(top)
    t6=Entry(top)
    t7=Entry(top)
    def calculator():
        try:
            global amount
            amount=int(entry.get())
            note500=amount//500
            amount%=500
            note200=amount//200
            amount%=200
            note100=amount//100
            amount%=100
            note50=amount//50
            amount%=50
            note20=amount//20
            amount%=20
            note10=amount//10
            amount%=10
            note1=amount//1
            amount%=1
            t1.delete(0,END)
            t2.delete(0,END)
            t3.delete(0,END)
            t4.delete(0,END)
            t5.delete(0,END)
            t6.delete(0,END)
            t7.delete(0,END)
            t1.insert(END,str(note500))
            t2.insert(END,str(note200))
            t3.insert(END,str(note100))
            t4.insert(END,str(note50))
            t5.insert(END,str(note20))
            t6.insert(END,str(note10))
            t7.insert(END,str(note1))
            l5.place(x=160,y=200)
            l6.place(x=160,y=230)
            l7.place(x=160,y=260)
            l8.place(x=160,y=290)
            l9.place(x=160,y=320)
            l10.place(x=160,y=350)
            l11.place(x=160,y=380)
            t1.place(x=270,y=200)
            t2.place(x=270,y=230)
            t3.place(x=270,y=260)
            t4.place(x=270,y=290)
            t5.place(x=270,y=320)
            t6.place(x=270,y=350)
            t7.place(x=270,y=380)
        except ValueError:
            messagebox.showerror("error","please enter a valid number")
    btn=Button(top,text="calculate",command=calculator,bg="brown",fg="white")
    btn.place(x=240,y=120)
    lbl1=Label(top,text="here are number of notes of each dinomination",bg="light grey")
    lbl1.place(x=140,y=170)
    top.mainloop()

    # Centering Widgets in the Top Window

window.mainloop()