#121. Best Time to Buy and Sell Stock
prices=[3, 2, 6, 5, 0, 3]
buy=prices[0]
max_profit=0
for price in prices:
    if price <buy:
        buy=price
    profit=price-buy
    if profit>max_profit:
        max_profit=profit
print(max_profit)
