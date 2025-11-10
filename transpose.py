r=int(input("Enter rows"))
c=int(input("Enter columns"))
print("Enter matrix")
matrix=[]
for _ in range (r):
    row=list(map(int,input().split()))
    matrix.append(row)

transposed_matrix = [list(row) for row in zip(*matrix)]
scalar=int(input("Enter scaler"))
for row in transposed_matrix:
    new_row = [x + scalar for x in row]
    print(*new_row)

