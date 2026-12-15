  #linear search algorithm
def linear_search(arr, target):
    for index in range(len(arr)):
        if arr[index] == target:
            return index
    return -1
print(linear_search([1, 2, 3, 4, 5], 3))  # Output: 2        