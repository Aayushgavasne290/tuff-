# ## bubble sort 

# def bubble_sort(arr):
#     n=len(arr)
#     ## outer loop that passes 
#     for i in range(n-1): 
#         for j in range(n-i-1):
#             if arr[j]>arr[j+1]:
#                 temp=arr[j]
#                 arr[j]=arr[j+1]
#                 arr[j+1]=temp
#     return arr

# arr=[14,46,56,78,63]
# result=bubble_sort(arr)

# print("soretd array",result)
    
    ### quick sort alogorithm
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]
    left = []
    right = []
    for i in arr[1:]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left) + [pivot] + quick_sort(right)


arr = [14, 45, 87, 65, 89, 12]

print("sorted array is", quick_sort(arr))