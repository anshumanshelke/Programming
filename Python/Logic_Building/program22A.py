# 1. Accept number from user and display below pattern. 
# Input :  5
# Output :  A   B   C   D   E

def display(N):
    for i in range(N):
        print(chr(65 + i),end="    ")


def main():
    N = 0

    N = int(input("Enter frequency : "))

    display(N)


if __name__ == "__main__":
    main()
