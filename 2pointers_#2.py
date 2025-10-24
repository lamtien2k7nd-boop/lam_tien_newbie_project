arr=list(map(int,input().split()))
val=int(input())
tro=0
for i in range(len(arr)):
    if arr[i]!=val:
        arr[tro]=arr[i]
        tro+=1
print(tro)