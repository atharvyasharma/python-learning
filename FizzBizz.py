number=int(input("Enter number:"))
if(number%3==0 and number%5==0):
    print("FizzBizz")
else:
 if(number%5==0):
    print("Bizz")
 else:
    if(number%3==0):
     print("Fizz")

