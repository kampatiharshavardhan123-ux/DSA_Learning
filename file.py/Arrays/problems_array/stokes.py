def find_max_profit(prices):
    """
    Find the maximum profit from stock prices and track the buy/sell points.
    Returns (min_price, max_profit_price)
    """
    if not prices:
        return None, None
    
    min_price = prices[0]      # Lowest price seen so far (buy point)
    max_profit_price = 0       # Price that gives maximum profit (sell point)
    max_profit = 0             # Maximum profit value (not printed but tracked)
    
    for price in prices:
        # Update minimum price seen so far
        if price < min_price:
            min_price = price
            continue
        
        # Check if selling at current price gives better profit
        current_profit = price - min_price
        if current_profit > max_profit:
            max_profit = current_profit
            max_profit_price = price
    
    return min_price, max_profit_price

# Test with your example
a = [7, 1, 5, 3, 6, 4]
buy_price, sell_price = find_max_profit(a)
print(f"Buy at: {buy_price}, Sell at: {sell_price}")
# Output: Buy at: 1, Sell at: 6
