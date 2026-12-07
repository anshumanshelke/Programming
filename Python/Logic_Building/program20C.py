# 3. Write a program to check whether a 
# number is a perfect number or not.

# e.g. 6,28, 496

def ChkPerfectNo(Value):

    Flag = False
    Sum = 0

    for i in range (1,((Value//2) +1)):
        
        if(Value% i == 0):
            Sum = Sum + i

    if(Sum == Value):
        Flag = True

    return Flag

def main():
    # N = number to check
    no = int(input("Enter Number  "))

    if(no < 0):
        no = -no

    Result = ChkPerfectNo(no)

    if(Result == True):
        print("It's Perfect number")

    else:
        print("It's NOT a Perfect number ")

if __name__ == "__main__":
    main()
