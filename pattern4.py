# def print_number_pattern(n):
#     for i in range(1, n + 1):#outer loop for rows 
#         for j in range(1, i + 1):#inner loop for columns will be incremented for each row
#             print(j, end=" ")
#         print()
# print_number_pattern(5)        

def binarysearch(arr,key):
    low=0
    high=len(arr)-1
    
    while low<=high:
        mid=(low+high)//2
        
        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1    
    return -1        ## return -1 shows it does not exits in array 
arr=[45,95,94,35]
arr.sort()
key=55
result=binarysearch(arr,key)
if result!=-1:
    print("resuly has found ",result)
else:
    print("not found ")    