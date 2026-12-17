# # hello
# def printrevpattern(n):
#     for i in range(1,n):
#         for j in range(i):
#             print(j, end=" ")
#         print()
# printrevpattern(5)        

def square(n):
    for i in range(n):    #outer loop here will print the rows
        for j in range(n):  #inner loop here will print the columns
            print("*", end=" ") # here the star is present that will be printed in over square figure
        print()
print(square(4))        





### merge sort algorithm implementation in Python
def merge_sort(arr):
    if len(arr)>1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        merge_sort(left_half)
        merge_sort(right_half)

        i = j = k = 0

        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1