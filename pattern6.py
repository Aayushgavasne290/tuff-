# def right_aligned_triangle(n):
#     for i in range(1, n + 1):  # outer loop for rows
#         for j in range(5, 5 - i, -1):  # inner loop for columns
#             print(j, end=" ")
#         print()  # move to the next line after each row     
        
# print(right_aligned_triangle(5))   
# # n = 5
# # for i in range(1, n + 1):
# #     print(" " * (n - i) + "*" * i)
def quicksoryz(arr):
    if len(arr)<=1:
        return arr
    pivot=arr[0]
    left=[]
    right=[]
    for i in range[1:]:
        if i <pivot:
            left.append(i)
        else:
            right.append(i)
    return quicksoryz(left)+[pivot]+quicksoryz(right)
arr=[51,58,45,895]
result=quicksoryz(arr)
print(quicksoryz)
            