r=int(input("Enter rows"))
print("Enter matrix")
matrix=[]
is_symmetric=True
for _ in range (r):
    row=list(map(int,input().split()))
    matrix.append(row)

transposed_matrix = [list(row) for row in zip(*matrix)]
print(transposed_matrix)
is_symmetric=matrix==transposed_matrix
print(1 if is_symmetric else 0)