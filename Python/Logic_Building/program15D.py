# 4. Accept N numbers from user and accept Range, Display all elements from
# that range

# Input : N : 6
# Start: 60
# End : 90
# Elements :85 66 3 76 93 88
# Output : 66 76 88

# Input : N : 6
# Start: 30
# End : 50
# Elements :85 66 3 76 93 88
# Output : 

# def swap(one,two):
#     temp = one
#     one = two
#     two = temp

# def Sort(RawList):

#     tempPos = 0
#     for i in range (0, (len(RawList))):

#         tempVar = RawList[tempPos]

#         if(tempVar > RawList[tempPos + 1]):

#             tempX = tempVar
#             tempVar = RawList[tempPos + 1]
#             RawList[tempPos + 1] = tempX

#             # swap(tempVar,RawList[tempPos + 1])
#         else:
#             tempPos = tempPos + 1 

#     print(RawList)

def DisplayRange(FirstE,LastE,ListOfNos):

    print("Output is : ")

    for i in range (0, (len(ListOfNos))):
        if(ListOfNos[i] >= FirstE and ListOfNos[i] <= LastE):
            print(ListOfNos[i])


def main():
    # N = total number of elements to take as input
    N = int(input("Enter Number of elements : "))

    # Start = Initial point
    Start = int(input("Enter first element of desired range : "))

    # Last = Last point
    End = int(input("Enter Last element of desired range :"))

    Elements = []

    print("Enter the element for the list -")

    for i in range(1,(N + 1)):
        Elements.append(int(input()))

    DisplayRange(Start,End,Elements)

if __name__ == "__main__":
    main()
