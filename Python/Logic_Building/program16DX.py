# 4. Accept N numbers from user and display all
# such numbers which contains
# 3 digits in it.
# Input : N : 6

# Elements :8225 665 3 76 953 858
# Output : 665 953 858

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

def DisplayRange(ListOfNos):

    print("Output is : ")

    for i in range (0, (len(ListOfNos))):
            if(ChkThreeDig(ListOfNos[i]) == True):
                print(ListOfNos[i])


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