# 3. Accept N numbers from user and accept one 
# another number as NO ,
# return index of last occurrence of that NO.

# Input : N : 6
# NO: 66
# Elements :85 66 3 66 93 88

# Output : 3
# Input : N : 6
# NO: 93
# Elements :85 66 3 66 93 88

# Output : 4
# Input : N : 6
# NO: 12
# Elements :85 11 3 15 11 111

# Output : -1

def LastOcc(Value,ListOfNos):
    LOcc = -1
    for i in range (0, (len(ListOfNos))):
        if ( ListOfNos[i] == Value):
            LOcc = i

    return LOcc

def main():
    # N = total number of elements to take as input
    N = int(input("Enter Number of elements : "))

    # No = element to find
    No = int(input("Enter element to find : "))

    Elements = []

    print("Enter the element for the list -")

    for i in range(1,(N + 1)):
        Elements.append(int(input()))

    Result = LastOcc(No,Elements)

    print("Last occurence of the number is - ",Result)

if __name__ == "__main__":
    main()
