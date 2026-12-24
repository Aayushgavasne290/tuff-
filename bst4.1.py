#linar search  here both searching technquies linear and binary will do 

# def linear_search(arr,key):
#     for i in range(len(arr)):
#         if arr[i]==key:
#             return i
#     return -1

# arr=[10,20,30,40,50]
# key=40

# result=linear_search(arr,key)
# if result!=-1:
#     print("element found",result)
# else:
#     print("not found")        
        
        
### binary search element        
def binry_search(arr,key):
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
    return -1

arr=[45,17,38,72,55]
arr.sort()
key=55

result=binry_search(arr,key)

if result!=-1:
    print("result found",result)
else:
    print("not found")                
        
        