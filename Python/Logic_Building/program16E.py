# 5. Accept N numbers from user and display
# summation of digits of each number.
# Input : N : 6

# Elements :8225 665 3 76 953 858

# Output : 17 17 3 13 17 21

def ChkThreeDig(no):
    NoOfDig = 0
    Flag = False

    while(no != 0):
        Dig = no % 10
        NoOfDig = NoOfDig + 1
        no = no // 10

    if(NoOfDig == 3):
        Flag = True

    return Flag

def SumOfDig(No,ListOfSum):
    Sum = 0
    while(No != 0):
        Dig = No % 10
        Sum = Dig + Sum
        No = No // 10

    ListOfSum.append(Sum)

def DisplayRange(ListOfNos):
    FinalList = []
    print("Output is : ")

    for i in range (0, (len(ListOfNos))):
            SumOfDig(ListOfNos[i],FinalList)

    print(FinalList)

def main():
    # N = total number of elements to take as input
    N = int(input("Enter Number of elements : "))

    Elements = []

    print("Enter the element for the list -")

    for i in range(1,(N + 1)):
        Elements.append(int(input()))

    DisplayRange(Elements)

if __name__ == "__main__":
    main()