import random

Rnum = random.randint(1,100)


attempts = 3 
print(Rnum)
for i in range(attempts): 
    answer = int(input("guess the number "))
    if answer < Rnum:
        print("number too low ")
    elif answer > Rnum:
        print ("number too high ")
    elif answer ==  Rnum:
        print("correct guess ")
        break

