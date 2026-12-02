# 2. Accept N numbers from user and accept one 
# another number as NO ,
# return index of first occurrence of that NO.

# Input : N : 6
# NO: 66
# Elements :85 66 3 66 93 88

# Output : 1

# Input : N : 6
# NO: 12
# Elements :85 11 3 15 11 111

# Output : -1

def FirstOcc(Value,ListOfNos):
    FOcc = -1
    for i in range (0, (len(ListOfNos))):
        if ListOfNos[i] == Value:
            FOcc = i
            break

    return FOcc

def main():
    # N = total number of elements to take as input
    N = int(input("Enter Number of elements : "))

    # No = element to find
    No = int(input("Enter element to find : "))

    Elements = []

    print("Enter the element for the list -")

    for i in range(1,(N + 1)):
        Elements.append(int(input()))

    Result = FirstOcc(No,Elements)

    print("First occurence of the number is - ",Result)

if __name__ == "__main__":
    main()
