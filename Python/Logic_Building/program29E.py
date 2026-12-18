# 5. Accept division of student from user and depends on the division 
# display exam timing. There are 4 divisions in school as A,B,C,D. Exam 
# of division A at 7 AM, B at 8.30 AM, C at 9.20 AM and D at 10.30 AM. 
# (Application should be case insensitive) 
# Input :  C 
# Output :  Your exam at 9.20 AM 
# Input :  d 
# Output :  Your exam at 10.30 AM 

"""
 chr() func converts number to character
 () func convrts chr to no
"""

def DisplaySchedule(ch):

    msg = str()

    if(len(ch) != 1):
        msg = ("Please enter valid input")

    if((ch) == 'A' or (ch) == 'a'):
        msg = ("Your exam at 7 AM")
    elif((ch) == 'B' or (ch) == 'b'):
        msg = ("Your exam at 8.30 AM")
    elif((ch) == 'C' or (ch) == 'c'):
        msg = ("Your exam at 9.20 AM")
    elif((ch) == 'D' or (ch) == 'd'):
        msg = ("Your exam at 10.30 AM")
    else:
        msg = ("Please enter valid Division")

    return msg


def main():
    Value = input("Enter Alphabet :")
    Ret = DisplaySchedule(Value)
    print(Ret)

if __name__ == "__main__":
    main()
