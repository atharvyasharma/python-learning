numbers= list(map(int,input().split()))
revno = numbers[::-1]
new_list=[]
for i in range(len(numbers)):
    if i%2==0:
        new_list.append(revno[i]+numbers[i])
    else:
        new_list.append(numbers[i])

print(' '.join(map(str, new_list)))

