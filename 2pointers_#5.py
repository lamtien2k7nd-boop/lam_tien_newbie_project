spells=list(map(int,input().split()))
potions=list(map(int,input().split()))
success=int(input())
pairs=[]
i=j=0
n=len(spells)
m=len(potions)
while i<n and j<m:
    if spells[i]*potions[j]>=success:
        for k in range(j,m):
            pairs.append([spells[i],potions[k]])
        i+=1
    else:
        j+=1
print(pairs)
