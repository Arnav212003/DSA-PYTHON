# Maximum difference of two elements in an array
def max_diff(arr,n):
    # Assume first element is both maximum and minimum
    max_ele=arr[0]
    min_ele=arr[0]
    # Traverse the array from index 1
    for i in range(1,n):
        min_ele=min(min_ele,arr[i])   # update minimum element
        max_ele=max(max_ele,arr[i])   # update maximum element
    return (max_ele-min_ele)

# Driver code
arr=[5,3,5,2,5,7,99]
n=len(arr)
print("Maximum difference is:",max_diff(arr,n)) 

# Time complexity: O(n) where n is the size of the array
# Space complexity: O(1) as we are using only constant extra space