def quick_sort(arr):
    if len (arr)<=1:
        return arr
    
    pivot=arr[len(arr) //2]
    left=[x for x in arr if x<pivot]
    mid=[x for x in arr if x==pivot]
    right=[x for x in arr if x>pivot]
    
    return quick_sort(left)+mid+quick_sort(right)


nums=[14,5,7,86,46,64]
print("quicke sort alogrith,",quick_sort(nums))