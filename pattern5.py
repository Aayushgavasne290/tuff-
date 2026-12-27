# def repeated_pattern(n):
#     for i in range(1, n + 1):  # outer loop for rows
#         for j in range(n, 0, -1):  # inner loop for columns
#             print(j, end=" ")
#         print()  # move to the next line after each row
# repeated_pattern(5)     

def bubblesort(arr):
    n=len(arr)
    for i in range(n-1):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                temp=arr[j]
                arr[j]=arr[j+1]
                arr[j+1]=temp
    return arr
arr=[45,65,78,94]
result=bubblesort(arr)
print(result)
           