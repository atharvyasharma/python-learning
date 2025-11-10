'''n=int(input("Enter no"))
sum= 0
for i in range(1,n+1):
 sum+=i**2
print(sum)'''
n=3
def sumofsq(n):
    summ=0
    for i in range(1,n+1):
     summ+=i**2
    return summ

print(sumofsq(n))