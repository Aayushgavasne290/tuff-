## bubble sort 

def bubble_sort(arr):
    n=len(arr)
    ## outer loop that passes 
    for i in range(n-1): 
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                temp=arr[j]
                arr[j]=arr[j+1]
                arr[j+1]=temp
    return arr

arr=[14,46,56,78,63]
result=bubble_sort(arr)

print("soretd array",result)
    