def merge_sort(arr, count):
    if len(arr) > 1:
        count["partitions"] += 1
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]
        merge_sort(left, count)
        merge_sort(right, count)
        i = j = k = 0
        while i < len(left) and j < len(right):
            count["comparisons"] += 1
            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1
arr = [28, 17, 44, 5, 10, 81, 11]
count = {
    "partitions": 0,
    "comparisons": 0
}
print("Original Array:", arr)
merge_sort(arr, count)
print("Sorted Array:", arr)
print("Total Partitions:", count["partitions"])
print("Total Comparisons:", count["comparisons"])
