import tkinter as tk
from tkinter import ttk
from tkinter import filedialog as fd
import xml.etree.ElementTree as ET
import final

root = tk.Tk()
root.title("大论文（亚历山大）")
root.geometry('290x750')

def print_body_sensor():
    body_info = root.winfo_children()
    sensorArr = []
    bodyArr = []
    for elem_info in body_info:
        if elem_info.winfo_class() == 'Entry':
            sensorArr.append(elem_info.get())
        elif elem_info.winfo_class() == 'Label':
            bodyArr.append(elem_info.cget("text"))

    print(sensorArr)
    print(bodyArr)

    body_dict = {}
    for i in range(len(sensorArr)):
        if sensorArr[i] != "":
            body_dict[sensorArr[i]] = bodyArr[i] + '_imu'

    print(body_dict)
    final.read_arduino_date(body_dict)



def select_file():
    filetypes = (
        ('OpenSim Models', '*.osim'),
        ('All files', '*.*')
    )

    filename = fd.askopenfilename(
        title='Open a file',
        initialdir='/',
        filetypes=filetypes)


    tree = ET.parse(filename)
    xml_root = tree.getroot()

    body_list = []

    for elem in xml_root:
        for subelem in elem:
            if subelem.tag == 'BodySet':
                for subsub in subelem:
                    if subsub.tag == 'objects':
                        for sss in subsub:
                            print(sss.attrib["name"])
                            body_list.append(sss.attrib["name"])

    for r in range(len(body_list)):
        lbl = tk.Label(root, text=body_list[r])
        lbl.grid(row=r, column=1)
        ent = tk.Entry(root)  # создаем кнопку из пакета ttk
        ent.grid(row=r, column=2)


        btn = tk.Button(text="选择", command=print_body_sensor)  # создаем кнопку из пакета ttk
        btn.grid(row=len(body_list) + 1, column=1)


# open button
open_button = ttk.Button(
    root,
    text='Open a File',
    command=select_file
)

open_button.grid(row=20, column=20)


# run the application
root.mainloop()