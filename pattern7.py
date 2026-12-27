# def pyramid(n):
#     for i in range(n):
#         print(" " * (n - i - 1) + "*" * (2 * i + 1))

# Function for Merge Sort
def merge_sort(arr):

    # Check whether array has more than one element
    if len(arr) > 1:

        # Divide array into two halves
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]

        # Sort both halves
        merge_sort(left)
        merge_sort(right)

        # Initialize three indexes
        i = j = k = 0

        # Compare and merge both halves
        while i < len(left) and j < len(right):

            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1

            k += 1

        # Copy remaining left elements
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        # Copy remaining right elements
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1


# Student examination marks
arr = [28, 17, 44, 5, 10, 81, 11]

# Call Merge Sort
merge_sort(arr)

# Display sorted marks
print("Sorted Marks:", arr)
