numbers=list(map(int, input().split()))
uniqueno=sorted(set(numbers))
if len(uniqueno)<2:
    print("2nd small not found");
else:
    print(uniqueno[1])
