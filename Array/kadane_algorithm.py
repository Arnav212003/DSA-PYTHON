# kadane algorithm
def max_sub_array_sum(arr):
    # Initialize current sum and maximum sum to the first element of the array
    curr_sum=arr[0]
    max_sum=arr[0]
    n=len(arr)
    for i in range(1,n):
        curr_sum=max(arr[i],curr_sum+arr[i]) # Update current sum to be the maximum of the current element and the sum of current sum and current element
        max_sum=max(max_sum,curr_sum)        # Update maximum sum to be the maximum of the current maximum sum and the current sum
    return max_sum

# Driver code
arr=[-2,1,-3,4,-1,2,1,-5,4]
print("Maximum sub array sum is:",max_sub_array_sum(arr))
    

