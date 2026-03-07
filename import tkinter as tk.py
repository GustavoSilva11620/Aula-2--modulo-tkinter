import tkinter as tk

pontos = 0

root = tk.Tk()
root.title("pontos")
root.geometry("300x300+200+200")

def pontos1():
    global pontos
    pontos += 1
    label1.configure(text=pontos)

def pontos2():
    global pontos
    if pontos > 0:
        pontos -= 1
    label1.configure(text=pontos)

bt1 = tk.Button(root, text="+1 ponto", command=pontos1)
bt1.place(width=100, height=100, x=20, y=20)

bt2 = tk.Button(root, text="-1 ponto", command=pontos2)
bt2.place(width=100, height=100, x=20, y=120)

label1 = tk.Label(root, text=pontos)
label1.place(x=150, y=100)

root.mainloop()
