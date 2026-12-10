# 2. Accept number from user and display
# below pattern.
# Input :  5
# Output :  5   #   4   #   3   #   2   #   1   

def display(N):
    for i in range(N,0,-1):
        print(i,"   #   ",end = "")


def main():
    N = 0

    N = int(input("Enter frequency : "))

    display(N)


if __name__ == "__main__":
    main()
