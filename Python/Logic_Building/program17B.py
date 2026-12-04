# 2. Write a program to check whether a number 
# is a palindrome or not.

# class Logic
# {
# void checkPalindrome(int num)
# {
# // Write logic here
# }
# }
# class Program
# {
# public static void main(String args[])
# {
# Logic obj = new Logic();
# obj.checkPalindrome(121);
# }
# }

def RevNo(No):
    RevDig = 0
    temp = No

    while (temp != 0):
        Dig = temp % 10
        RevDig = (RevDig *10 ) + Dig
        temp = temp // 10

    return RevDig

def ChkPallindrome(Value):

    Flag = False

    RevValue = RevNo(Value)

    if (RevValue == Value):
        Flag = True

    return Flag

def main():
    # N = number to check
    BaseNo = int(input("Enter Base Number  "))

    if(BaseNo < 0):
        BaseNo = -BaseNo

    Result = ChkPallindrome(BaseNo)

    if(Result == True):
        print("Number is pallindrome")
    else:
        print("Number is NOT Pallindrome")

if __name__ == "__main__":
    main()
