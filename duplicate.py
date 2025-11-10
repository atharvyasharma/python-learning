#Create a Python program that removes even duplicate positive integer numbers(includes zero) from a list and prints the unique numbers in the order they first appeared.
#The program should prompt the user to input a list of numbers, then process the list to remove duplicates and print the resulting list of unique numbers.

numbers=list(map(int,input().split()))
even_seen=set()#making set coz set automatically avoids duplicates
result=[]
for num in numbers:
    if num>=0 and num%2==0:
        if num not in even_seen:
            even_seen.add(num)
            result.append(num)
    else:
            result.append(num)
        
print(' '.join(map(str,result)))