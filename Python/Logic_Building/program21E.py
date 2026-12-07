# 5. Write a program to print all numbers from 
# 1 to N that are divisible by both 2 and 3.


# a = 4
# b = 6

# num = max(a, b)

# while True:
#     if num % a == 0 and num % b == 0:
#         print("LCM =", num)
#         break

#     num += 1


def Display(Value):
    a = 2
    b = 3

    num = max(a,b)

    while(i <= Value):
        if num % a == 0 and num % b == 0:
            print(num)
            

        num = num + 1
        i += 1


def main():
    # N = number to check
    no = int(input("Enter Number  "))

    if(no < 0):
        no = -no

    result = Display(no)

    print(result)

if __name__ == "__main__":
    main()
