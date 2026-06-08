# The cost of a stock on each day is given in an array. Find the maximum profit that you can make by buying and selling on those days. If the given array of prices is sorted in decreasing order, then profit cannot be earned at all.
# multiple transactions are allowed
def max_profit(prices,days):
    max_profit=0  # intially profit is zero
    # Traverse the array of prices
    for i in range(1,days):
        if prices[i]>prices[i-1]: # If the price on the current day is greater than the price on the previous day
            max_profit+=prices[i]-prices[i-1] # Add the difference to the max_profit
    return max_profit

# Driver code
prices=[10,30,300,500,400,900,200]
days=len(prices)
print("Maximum profit is:",max_profit(prices,days))


# Time complexity: O(n) where n is the number of days (size of the prices array)
# Space complexity: O(1) as we are using only constant extra space to store the max_profit
