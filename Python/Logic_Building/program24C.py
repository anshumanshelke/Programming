# 1. Accept number from user and display below pattern. 
# Input :  
# Row = 4
# Col = 4 
# A   B   C   D   E
# A   B   C   D   E
# A   B   C   D   E

def display(i,j):
    for x in range(0,i):
        for y in range(0,j):
                print(chr(65+x),end="   ")
            
        print("")

    print("")

def main():
    Col = 0
    Row = 0

    Row = int(input("Enter required row : "))
    Col = int(input("Enter required column : "))

    display(Row,Col)


if __name__ == "__main__":
    main()
