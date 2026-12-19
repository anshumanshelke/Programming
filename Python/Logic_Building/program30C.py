# 3. Accept character from user. If it is capital then display all the
# characters from the input characters till Z. If input character is small
# then print all the characters in reverse order till a. In other cases
# return directly.
# Input : Q
# Output : Q R S T U V W X Y Z
# Input : m
# Output : m l k j i h g f e d c b a
# Input : 8
# Output :

"""
using {:d} is known as using format specifier in python
 chr() func converts number to character
 ord() func convrts chr to no
"""

def DisplayToa(no):
    for i in range(no,96,-1):
        print(chr(i), end = " ")

def DisplayToZ(no):
    for i in range(no,(ord('Z')+1),+1):
        print(chr(i), end = " ")

def Convert(RawVal):
    val = ord(RawVal) 
    if (val >= 97 and val <= (97+26)):  #Checking for Lower Case letter
        DisplayToa(val)
    elif(val >= 65 and val <= (65+26)): #Checking for Upper Case
        DisplayToZ(val)

def main():
    InputVal = input("Enter character : ")

    if(len(InputVal) != 1):
        print("Incorrect Input, please enter only one character")

    else:
        Convert(InputVal)
    
if __name__ == "__main__":
    main()