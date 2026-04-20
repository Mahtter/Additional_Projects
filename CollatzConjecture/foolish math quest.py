print("Collatz Conjecture")
x = int(input("Input an integer: "))
c = int
s = 0


while x != 1:
    print(x)
    c = x % 2
    if c == 0:
        x = x / 2
    elif c == 1:
        x = 3 * x + 1
    s += 1
print(x)
print("steps: " + str(s))