# # Custom module

# def get_discount(price):
#     if price >= 500:
#         return price * 0.10
#     else:
#         return 0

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
    return -1
arr=[12,23,34,56]
key=23
reuslt=binarysearch(arr,key)
if reuslt!=-1:
    print("result of ans and the index id:",reuslt)
else:
    print("not found")    
            