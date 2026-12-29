# # #Write a program to accept array elements from user and write a quick sort function to sort the array elements
# # def quick_sort(arr):
# #     if len(arr) <= 1:
# #         return arr

# #     pivot = arr[0]

# #     left = []
# #     right = []

# #     for i in arr[1:]:
# #         if i < pivot:
# #             left.append(i)
# #         else:
# #             right.append(i)

# #     return quick_sort(left) + [pivot] + quick_sort(right)


# # arr = [40, 10, 30, 90, 50]

# # arr = quick_sort(arr)

# # print("Sorted Array:", arr)


# def quick_sort(arr):
#     if len(arr) <= 1:
#         return arr

#     pivot = arr[0]

#     left = []
#     right = []

#     for i in arr[1:]:
#         if i < pivot:
#             left.append(i)
#         else:
#             right.append(i)

#     return quick_sort(left) + [pivot] + quick_sort(right)


# arr = []

# n = int(input("Enter number of elements: "))

# for i in range(n):
#     num = int(input("Enter element: "))
#     arr.append(num)

# arr = quick_sort(arr)

# print("Sorted Array:", arr)

def linear_search(arr,key):
    for i in range(len(arr)):
        if arr[i]==key:
            return i
    return -1

arr=[1,2,33,44,55]
key=55
result=linear_search(arr,key)
if result!=-1:
    print("result found in index:",result)
else:
    print("not found")    
    