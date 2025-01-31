# 1 1 = 1                1 1 = 1
# 1 0 = 1    or & and    1 0 = 0
# 0 1 = 1                0 1 = 0  
# 0 0 = 0                0 0 = 0

# 1 1 = 0                1 1 = 0
# 1 0 = 0   nor & nand   1 0 = 1
# 0 1 = 0                0 1 = 1  
# 0 0 = 1                0 0 = 1

print("------------------------------------ NOT ------------------------------------")

def notbutton(input1):
    output = 0

    if input1 == 1:
        output = 0
    else:
        output = 1

    print("1: ", input1)
    print("output: ", output)

userInput = 0
notbutton(userInput)

print("------------------------------------ AND ------------------------------------")

def andbutton(input1, input2):
    output = 0

    if input1 == 1 and input2 == 1:
        output = 1
    else:
        output = 0

    print("1: ", input1)
    print("2: ", input2)
    print("output: ", output)

userInput1 = 0
userInput2 = 0
andbutton(userInput1, userInput2)

print("------------------------------------ OR ------------------------------------")

def orbutton(input1, input2):
    output = 0

    if input1 or input2:
        output = 1
    else:
        output = 0

    print("1: ", input1)
    print("2: ", input2)
    print("output: ", output)

userInput1 = 0
userInput2 = 1
orbutton(userInput1, userInput2)

print("------------------------------------ NAND ------------------------------------")

def nandbutton(input1, input2):
    output = 0

    if input1 == 1 and input2 == 1:
        output = 0
    else:
        output = 1

    print("1: ", input1)
    print("2: ", input2)
    print("output: ", output)

userInput1 = 0
userInput2 = 1
nandbutton(userInput1, userInput2)

print("------------------------------------ NOR ------------------------------------")

def norbutton(input1, input2):
    output = 0

    if input1 == 1 and input2 == 1:
        output = 0
    elif input1 == 1 and input2 == 0:
        output = 0
    elif input1 == 0 and input2 == 1:
        output = 0
    else:
        output = 1

    print("1: ", input1)
    print("2: ", input2)
    print("output: ", output)

userInput1 = 0
userInput2 = 0
norbutton(userInput1, userInput2)