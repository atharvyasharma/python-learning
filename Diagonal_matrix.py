r=int(input("Enter size:"))
print("Enter Matrix")
matrix=[]
for _ in range(r):
    row=list(map(int,input().split()))

    matrix.append(row)

is_diagonal=True

for i in range(r):
    for j in range(r):
        if i!=j and matrix[i][j]!=0:
            is_diagonal=False
            break
        if not is_diagonal:
            break
print(1 if is_diagonal else 0)


