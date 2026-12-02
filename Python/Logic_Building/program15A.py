# 1. Accept N numbers from user and accept one another number as NO ,
# check whether NO is present or not.

# Input : N : 6
# NO: 66
# Elements :85 66 3 66 93 88

# Output : TRUE
# Input : N : 6
# NO: 12
# Elements :85 11 3 15 11 111

# Output : FALSE

def FindNo(Value,ListOfNos):

    Flag = False

    for i in range (1, len(ListOfNos)):
        if i == Value:
            Flag = True

    return Flag

def main():
    # N = total number of elements to take as input
    N = int(input("Enter Number of elements : "))

    # No = element to find
    No = int(input("Enter element to find : "))

    Elements = []

    print("Enter the element for the list -")

    for i in range(1,(N + 1)):
        Elements.append(int(input()))

    Result = FindNo(No,Elements)

    if(Result == True):
        print("Number Found !")

    else:
        print("Number not found")

if __name__ == "__main__":
    main()
