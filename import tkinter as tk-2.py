import tkinter as tk



root= tk.Tk()
root.geometry("400x400+400+400")
root.title("cores ")

def funcionbt1() :
    global label1
    root.configure(background="blue")
    label1= tk.Label(text="cor atual:azul",fg="Blue", background="white").place(x=300,y=50)
def funcionbt2() :
    global label1
    root.configure(background="green")
    label1= tk.Label(text="cor atual:verde",fg="green", background="white").place(x=300,y=50)
def funcionbt3() :
    global label1
    root.configure(background="yellow")
    label1= tk.Label(text="cor atual:amarelo",fg="Yellow", background="white").place(x=300,y=50)

def funcionbt4() :
    global label1
    root.configure(background="red")
    label1= tk.Label(text="cor atual:red",fg="red", background="white").place(x=300,y=50)






bt1 =tk.Button(root, text="azul" ,command=funcionbt1,font="Time 20 bold",fg="blue").grid( row=0, column=4)

bt2 =tk.Button(root, text="verde" ,command=funcionbt2,font="Time 20 bold",fg="green").grid(row=1, column=4)

bt3 =tk.Button(root, text="amarelo" ,command=funcionbt3,font="Time 20 bold",fg="yellow").grid( row=0, column=3)

bt4 =tk.Button(root, text="vermelho" ,command=funcionbt4,font="Time 20 bold", fg="red").grid( row=1, column=3)

label1= tk.Label(text="Seleciona a tua cor").place(x=300,y=50)

root.mainloop()