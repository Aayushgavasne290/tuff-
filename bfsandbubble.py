# ##3. Write a program to accept array elements from user and perform following operations 
#           a. Create Bubble_Sort Function to sort given array 
# #           b. Create Binary_Search  Function to search any elements in the data set

# def bubble_sort(arr):
#     n=len(arr)
    
#     for i in range(n):
#         for j in range(0,n-i-1):
#             if arr[j]>arr[j+1]:
#                 temp=arr[j]
#                 arr[j]=arr[j+1]
#                 arr[j+1]=temp
#     return arr

# n=int(input("enter number ofelements"))
# data=[]
# for i in range(n):
#     num=int(input("enter the element::"))
#     data.append(num)
    
# print("original:",data)
# sorted_data=bubble_sort(data)
# print("sorted",sorted_data)    


# ####  b. Create Binary_Search  Function to search any elements in the data set
def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return -1


n = int(input("enter number of elements: "))
sorted_data = []

for i in range(n):
    num = int(input("enter element in sorted order: "))
    sorted_data.append(num)

key = int(input("enter a element to search: "))
pos = binary_search(sorted_data, key)

if pos != -1:
    print("element found at index: ", pos)
else:
    print("element not found")