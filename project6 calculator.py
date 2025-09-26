#calculator

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mult(a, b):
    return a * b

def div(a, b):
    return a / b

ope = {
    '+': add,  \
    '-': sub,
    '*': mult,
    '/': div
}

num1 = int(input("enter first number : "))
for i in ope:
    print(i)
op_sym = input("pick an operator : ")
num2 = int(input("enter second number : "))

if op_sym in ope:
    cal_func = ope[op_sym]
    output = cal_func(num1, num2)
    print(f"{num1} {op_sym} {num2} = {output}")
else:
    print("Invalid operator")