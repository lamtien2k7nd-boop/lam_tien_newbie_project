n=int(input())
arr=list(map(int,input().split()))
i=0
index=1
if len(arr) == 0:
    print("0")
else:
    for i in range(1,len(arr)):
        if arr[i] != arr[i-1]:
            arr[index]=arr[i]
            index+=1
    print(arr[:index])
'''def remove_duplicates(nums):
    if not nums:
        return 0
    
    write_index = 1  # Vị trí để ghi phần tử duy nhất tiếp theo
    
    for i in range(1, len(nums)):
        if nums[i] != nums[i-1]:  # Tìm phần tử duy nhất mới
            nums[write_index] = nums[i]
            write_index += 1
    
    return nums[:write_index]  
n=int(input())
arr=list(map(int,input().split()))
result = remove_duplicates(arr)
print(result)'''