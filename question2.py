def quick_sort(arr, low, high, count):
    if low < high:
        count["partitions"] += 1
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] < pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                count["swaps"] += 1
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        count["swaps"] += 1
        p = i + 1
        quick_sort(arr, low, p - 1, count)
        quick_sort(arr, p + 1, high, count)
arr = [28, 17, 44, 5, 10, 81, 11]
count = {
    "partitions": 0,
    "swaps": 0
}
print("Original Array:", arr)
quick_sort(arr, 0, len(arr) - 1, count)
print("Sorted Array:", arr)
print("Total Partitions:", count["partitions"])
print("Total Swaps:", count["swaps"])