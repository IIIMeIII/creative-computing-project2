# def notbutton(input1):
#     output = 0

#     if input1 == 1:
#         output = 0
#     else:
#         output = 1

#     print(output)

# userInput = input("enter input for not test")
# notbutton(userInput)

def andbutton(input1, input2):
    output = 0

    if input1 == 1 and input2 == 1:
        output = 1
    else:
        output = 0

    print(output)

userInput1 = input("enter input for and test")
userInput2 = input("enter input for and test")
andbutton(userInput1, userInput2)