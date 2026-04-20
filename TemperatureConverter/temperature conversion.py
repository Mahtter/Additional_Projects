
u = str
def inTemp(): 
    global u  
    u = input("What is the temperature? Please Use either 'F' or 'C'. ")

what = str(u[-1])
number = int(u[: -1])
f = int((number * (9/5)) + 32)
c = int((number - 32) * (5/9))

def calculate():
    global f
    global c
    global what
    if what == "f" or what == "F":
        print(str(c) + "C")
    elif what == "c" or what == "C":
        print(str(f) + "F")

while True:
    inTemp()
    calculate()
    Again = input("Do you want to convert another number? y/n ")
    if Again == 'y':
        pass
    else:
        break