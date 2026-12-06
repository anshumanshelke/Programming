# 1. Write a program to check whether a given year is a leap year or not.

# class Logic
# {
# void checkLeapYear(int year)
# {
# // Write logic here
# }
# }
# class Program
# {
# public static void main(String args[])
# {
# Logic obj = new Logic();
# obj.checkLeapYear(2024);
# }
# }

def ChkLeapYr(Value):

    Flag = False

    if(Value % 4 == 0):
        
        if(Value % 100 == 0):
            if(Value % 400 == 0):
                Flag = True
            else:
                Flag = False
                    
        else:
            Flag = True

    else:
        Flag = False

    return Flag

def main():
    # N = number to check
    no = int(input("Enter Number  "))

    if(no < 0):
        no = -no

    if(no == 0 or no == 1):
        print("These No.s are nor prime, nor composite")
    else:
        Result = ChkLeapYr(no)

        if(Result == True):
            print("It's Leap Year")

        else:
            print("It's NOT a leap year ")

if __name__ == "__main__":
    main()
