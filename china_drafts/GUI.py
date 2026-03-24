from tkinter import *

def finish():
    root.destroy()  # ручное закрытие окна и всего приложения
    print("Закрытие приложения")

def show_message():
    children_widgets = root.winfo_children()
    for child_widget in children_widgets:
        if child_widget.winfo_class() == 'Entry':
            print(child_widget.get())


body_list = [
    "a1",
    "a2",
    "a3"

]

body_imu = [None] * len(body_list)

root = Tk()
root.title("大论文（亚历山大）")
root.geometry("300x250")

for r in range(len(body_list)):
    lbl = Label(root, text=body_list[r])
    lbl.grid(row=r, column=1)
    ent = Entry(root, textvariable=IntVar())  # создаем кнопку из пакета ttk
    ent.grid(row=r, column=2)


btn = Button(text="Button", command=show_message) # создаем кнопку из пакета ttk
btn.grid(row=len(body_list)+1, column=1)

root.mainloop()
