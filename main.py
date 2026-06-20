score=[12,21,34,56,52,60,71,90]
n=len(score)
target=90
print(f"score={score}|Target={target}")

step=0
for i in range(n):
    step+=1
    if score[i]==target:
        print(f"Linear Search: Target found at index {i} in {step} steps")
        break
print()

#Binary search algorithm O(log n)
lo=0
hi=n-1
step=0
while lo<=hi:
    mid=(lo+hi)//2
    step+=1
    if score[mid]==target:
        print(f"Binary Search: target found at index {mid} in {step} steps")
        break
    elif score[mid]<target:
        lo=mid+1
    else:
        hi=mid-1
print()