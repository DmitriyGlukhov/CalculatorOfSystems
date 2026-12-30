from tkinter import *
import sys
import os
from tkinter import ttk
import math

def get_resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

root = Tk()
root.title("Калькулятор систем счисления")
icon_path = get_resource_path("icon.ico")
root.iconbitmap(icon_path)
root.geometry("500x400")
spis = ["1", "4", "7", ".", "2", "5", "8", "0", "3", "6", "9", "CE", "X2", "X6", "X10", "X14", "X3", "X7", "X11", "X15", "X4", "X8", "X12", "X16", "X5", "X9", "X13", "X17"]

let = {"a": 10,
       "b": 11,
       "c": 12,
       "d": 13,
       "e": 14,
       "f": 15,
       "g": 16}

nums = {10: "A",
        11: "B",
        12: "C",
        13: "D",
        14: "E",
        15: "F",
        16: "G"}

for i in range(7): root.columnconfigure(index=i, weight=1)
for j in range(5): root.rowconfigure(index=j, weight=3)

num = ttk.Entry(font=("Arial", 30), width=10)
system = ttk.Entry(font=("Arial", 30), width=3)
# num.insert(0, "0")
system.insert(0, "10")
num.grid(row=0, column=0, columnspan=5, rowspan=1, sticky=NSEW)
system.grid(column=5, row=0, columnspan=2, rowspan=1, padx=1, pady=1, sticky=NSEW)

def command0():
    index = len(num.get())
    num.insert(index, "0")

def command1():
    index = len(num.get())
    num.insert(index, "1")

def command2():
    index = len(num.get())
    num.insert(index, "2")

def command3():
    index = len(num.get())
    num.insert(index, "3")

def command4():
    index = len(num.get())
    num.insert(index, "4")

def command5():
    index = len(num.get())
    num.insert(index, "5")

def command6():
    index = len(num.get())
    num.insert(index, "6")

def command7():
    index = len(num.get())
    num.insert(index, "7")

def command8():
    index = len(num.get())
    num.insert(index, "8")

def command9():
    index = len(num.get())
    num.insert(index, "9")

def command_point():
    index = len(num.get())
    num.insert(index, ".")

def commandCE():
    index = len(num.get())
    num.delete(0, index)
    num.insert(0, "0")

def commandX10():
    index = len(num.get())
    result = to_10()
    if result is None:
        num.delete(0, index)
        num.insert(0, "Ошибка")
    else:
        num.delete(0, index)
        num.insert(0, str(result))
        system.delete(0, 2)
        system.insert(0, "10")

def commandX2():
    index = len(num.get())
    if to_10() is not None:
        result = to_other_system(to_10(), 2)
    else:
        result = None

    if result is None:
        num.delete(0, index)
        num.insert(0, "Ошибка")
    else:
        num.delete(0, index)
        num.insert(0, str(result))
        system.delete(0, 2)
        system.insert(0, "2")

def commandX3():
    index = len(num.get())
    if to_10() is not None:
        result = to_other_system(to_10(), 3)
    else:
        result = None

    if result is None:
        num.delete(0, index)
        num.insert(0, "Ошибка")
    else:
        num.delete(0, index)
        num.insert(0, str(result))
        system.delete(0, 2)
        system.insert(0, "3")

def commandX4():
    index = len(num.get())
    if to_10() is not None:
        result = to_other_system(to_10(), 4)
    else:
        result = None

    if result is None:
        num.delete(0, index)
        num.insert(0, "Ошибка")
    else:
        num.delete(0, index)
        num.insert(0, str(result))
        system.delete(0, 2)
        system.insert(0, "4")

def commandX5():
    index = len(num.get())
    if to_10() is not None:
        result = to_other_system(to_10(), 5)
    else:
        result = None

    if result is None:
        num.delete(0, index)
        num.insert(0, "Ошибка")
    else:
        num.delete(0, index)
        num.insert(0, str(result))
        system.delete(0, 2)
        system.insert(0, "5")

def commandX6():
    index = len(num.get())
    if to_10() is not None:
        result = to_other_system(to_10(), 6)
    else:
        result = None

    if result is None:
        num.delete(0, index)
        num.insert(0, "Ошибка")
    else:
        num.delete(0, index)
        num.insert(0, str(result))
        system.delete(0, 2)
        system.insert(0, "6")

def commandX7():
    index = len(num.get())
    if to_10() is not None:
        result = to_other_system(to_10(), 7)
    else:
        result = None

    if result is None:
        num.delete(0, index)
        num.insert(0, "Ошибка")
    else:
        num.delete(0, index)
        num.insert(0, str(result))
        system.delete(0, 2)
        system.insert(0, "7")

def commandX8():
    index = len(num.get())
    if to_10() is not None:
        result = to_other_system(to_10(), 8)
    else:
        result = None

    if result is None:
        num.delete(0, index)
        num.insert(0, "Ошибка")
    else:
        num.delete(0, index)
        num.insert(0, str(result))
        system.delete(0, 2)
        system.insert(0, "8")

def commandX9():
    index = len(num.get())
    if to_10() is not None:
        result = to_other_system(to_10(), 9)
    else:
        result = None

    if result is None:
        num.delete(0, index)
        num.insert(0, "Ошибка")
    else:
        num.delete(0, index)
        num.insert(0, str(result))
        system.delete(0, 2)
        system.insert(0, "9")

def commandX11():
    index = len(num.get())
    if to_10() is not None:
        result = to_other_system(to_10(), 11)
    else:
        result = None

    if result is None:
        num.delete(0, index)
        num.insert(0, "Ошибка")
    else:
        num.delete(0, index)
        num.insert(0, str(result))
        system.delete(0, 2)
        system.insert(0, "11")

# def to_10():
#     flag = True
#     index = len(num.get())
#     prim = num.get().lower()
#     sys = int(system.get())
#     for i in range(len(prim)):
#         try:
#             if int(prim[i]) >= sys:
#                 num.delete(0, index)
#                 num.insert(0, "Ошибка")
#                 flag = False
#         except:
#             if prim[i] in let.keys():
#                 if let[prim[i]] >= sys:
#                     num.delete(0, index)
#                     num.insert(0, "Ошибка")
#                     flag = False
#     sum = 0
#     j = 0
#     if flag:
#         if prim.find(".") == -1:
#             for i in range(len(prim) - 1, -1, -1):
#                 try:
#                     sum += int(prim[j]) * (sys**i)
#                     j+=1
#                 except:
#                     try:
#                         sum += let[prim[j]] * (sys**i)
#                         j+=1
#                     except:
#                         num.delete(0, 40)
#                         num.insert(0, "Ошибка")

#             if sum != 0:
#                 num.delete(0, index)
#                 num.insert(0, str(sum))
#                 system.delete(0, 2)
#                 system.insert(0, "10")

def to_10():
    flag = True
    index = len(num.get())
    prim = num.get().lower()
    sys = int(system.get())
    for i in range(len(prim)):
        try:
            if int(prim[i]) >= sys:
                flag = False
                return None
        except:
            if prim[i] != ".":
                if prim[i] in let.keys():
                    if let[prim[i]] >= sys:
                        flag = False
                        return None
    sum = 0
    j = 0
    if flag:
        if prim.find(".") == -1:
            for i in range(len(prim) - 1, -1, -1):
                try:
                    sum += int(prim[j]) * (sys**i)
                    j+=1
                except:
                    if prim[j] in let.keys():
                        sum += let[prim[j]] * (sys**i)
                        j+=1
                    else:
                        return None
        else:
            spis1 = prim.split(".")
            frac = spis1[1]
            prim = spis1[0]
            for i in range(len(prim) - 1, -1, -1):
                try:
                    sum += int(prim[j]) * (sys**i)
                    j+=1
                except:
                    if prim[j] in let.keys():
                        sum += let[prim[j]] * (sys**i)
                        j+=1
                    else:
                        return None
            j = 0
            for i in range(-1, (len(frac)+1)*-1, -1):
                try:
                    sum += int(frac[j]) * (sys**i)
                    j+=1
                except:
                    if frac[j] in let.keys():
                        sum += let[frac[j]] * (sys**i)
                        j+=1
                    else:
                        return None
        if sum != 0:
            return sum
            
def to_other_system(num, sys):
    result = ""
    result_frac = ""
    result_print = ""
    flag = False
    if str(num).find(".") == -1:
        while num > sys:
            result += str(num%sys)
            num = num // sys
        result += str(num)
        for i in range(len(result)-1, -1, -1):
            result_print += result[i]
        return result_print
    elif str(num).find(".") != -1 and str(num).split(".")[1] != 0:
        spis1 = str(num).split(".")
        intanger = spis1[0]
        frac = spis1[1]
        while int(intanger) >= sys:
            if int(intanger) % sys < 10:
                result += str(int(intanger) % sys)
            else:
                result += nums[int(intanger) % sys]
            intanger = int(intanger) // sys
        result += str(intanger)
        for i in range(len(result)-1, -1, -1):
            result_print += result[i]
        frac = float("0."+ frac)
        i = 0
        while True:
            i += 1
            frac *= sys
            result_frac += str(math.trunc(frac))
            if (math.trunc(frac) != 0 and frac % math.trunc(frac) == 0) or i > 7:
                if i > 10:
                    flag = True
                break
            if math.trunc(frac) != 0:
                if math.trunc(frac) >= 10:
                    result += nums[math.trunc(frac)]
                frac = frac % math.trunc(frac)
        if result_frac != "":
            if flag:
                return f"{result_print}.{result_frac}"
            else:
                return f"{result_print}.{result_frac}"
        else:
            return result_print



b1 = ttk.Button(text=spis[0], command=command1)
b4 = ttk.Button(text=spis[1], command=command4)
b7 = ttk.Button(text=spis[2], command=command7)
b_point = ttk.Button(text=spis[3], command=command_point)
b2 = ttk.Button(text=spis[4], command=command2)
b5 = ttk.Button(text=spis[5], command=command5)
b8 = ttk.Button(text=spis[6], command=command8)
b0 = ttk.Button(text=spis[7], command=command0)
b3 = ttk.Button(text=spis[8], command=command3)
b6 = ttk.Button(text=spis[9], command=command6)
b9 = ttk.Button(text=spis[10], command=command9)
bCE = ttk.Button(text=spis[11], command=commandCE)
bX2 = ttk.Button(text=spis[12], command=commandX2)
bX6 = ttk.Button(text=spis[13])
bX10 = ttk.Button(text=spis[14], command=commandX10)
bX14 = ttk.Button(text=spis[15])
bX3 = ttk.Button(text=spis[16])
bX7 = ttk.Button(text=spis[17])
bX11 = ttk.Button(text=spis[18], command=commandX11)
bX15 = ttk.Button(text=spis[19])
bX4 = ttk.Button(text=spis[20])
bX8 = ttk.Button(text=spis[21])
bX12 = ttk.Button(text=spis[22])
bX16 = ttk.Button(text=spis[23])
bX5 = ttk.Button(text=spis[24])
bX9 = ttk.Button(text=spis[25])
bX13 = ttk.Button(text=spis[26])
bX17 = ttk.Button(text=spis[27])

b1.grid(row=0+1, column=0, padx=1, pady=1, sticky=NSEW)
b2.grid(row=0+1, column=1, padx=1, pady=1, sticky=NSEW)
b3.grid(row=0+1, column=2, padx=1, pady=1, sticky=NSEW)
b4.grid(row=1+1, column=0, padx=1, pady=1, sticky=NSEW)
b5.grid(row=1+1, column=1, padx=1, pady=1, sticky=NSEW)
b6.grid(row=1+1, column=2, padx=1, pady=1, sticky=NSEW)
b7.grid(row=2+1, column=0, padx=1, pady=1, sticky=NSEW)
b8.grid(row=2+1, column=1, padx=1, pady=1, sticky=NSEW)
b9.grid(row=2+1, column=2, padx=1, pady=1, sticky=NSEW)
b0.grid(row=3+1, column=1, padx=1, pady=1, sticky=NSEW)
b_point.grid(row=3+1, column=0, padx=1, pady=1, sticky=NSEW)
bCE.grid(row=3+1, column=2, padx=1, pady=1, sticky=NSEW)
bX2.grid(row=1, column=3, padx=1, pady=1, sticky=NSEW)
bX3.grid(row=1, column=4, padx=1, pady=1, sticky=NSEW)
bX4.grid(row=1, column=5, padx=1, pady=1, sticky=NSEW)
bX5.grid(row=1, column=6, padx=1, pady=1, sticky=NSEW)
bX6.grid(row=2, column=3, padx=1, pady=1, sticky=NSEW)
bX7.grid(row=2, column=4, padx=1, pady=1, sticky=NSEW)
bX8.grid(row=2, column=5, padx=1, pady=1, sticky=NSEW)
bX9.grid(row=2, column=6, padx=1, pady=1, sticky=NSEW)
bX10.grid(row=3, column=3, padx=1, pady=1, sticky=NSEW)
bX11.grid(row=3, column=4, padx=1, pady=1, sticky=NSEW)
bX12.grid(row=3, column=5, padx=1, pady=1, sticky=NSEW)
bX13.grid(row=3, column=6, padx=1, pady=1, sticky=NSEW)
bX14.grid(row=4, column=3, padx=1, pady=1, sticky=NSEW)
bX15.grid(row=4, column=4, padx=1, pady=1, sticky=NSEW)
bX16.grid(row=4, column=5, padx=1, pady=1, sticky=NSEW)
bX17.grid(row=4, column=6, padx=1, pady=1, sticky=NSEW)

root.mainloop()