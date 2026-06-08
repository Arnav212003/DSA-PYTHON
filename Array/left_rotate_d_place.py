# Left rotate by d places
def reverse(arr,start,end): 
    # Reverse the array from start index to end index    
    while start<end:
        arr[start],arr[end]=arr[end],arr[start]
        start+=1
        end-=1

def left_rotate(arr,d):
    n=len(arr)
    if n==0:     # if the array is empty return directly
        return arr
    d=d%n       # Handle the case when d is greater than n
    reverse(arr,0,d-1)   # Reverse the first d elements
    reverse(arr,d,n-1)   # Reverse the remaining n-d elements
    reverse(arr,0,n-1)   # Reverse the whole array
    return arr

# Driver code
arr=[5,3,5,2,5,7,99]
d=3
left_rotate(arr,d)
print("left rotated array is:",arr)