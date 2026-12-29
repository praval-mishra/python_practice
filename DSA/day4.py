#121. Best Time to Buy and Sell Stock
# prices=[3, 2, 6, 5, 0, 3]
# buy=prices[0]
# max_profit=0
# for price in prices:
#     if price <buy:
#         buy=price
#     profit=price-buy
#     if profit>max_profit:
#         max_profit=profit
# print(max_profit)

########################################################################
#
#122. Best Time to Buy and Sell Stock II
#   https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/description/?utm_source=chatgpt.com
# prices = [3, 5, 1, 4, 7, 2]
# max_profit=0
# for i in range(len(prices)-1):
#     if prices[i+1]>prices[i]:
#         profit=prices[i+1]-prices[i]
#         max_profit+=profit
# print(max_profit)
######################################################################

#Best Time to Buy and Sell Stock — Maximum Profit with Minimum Transactions
#1. Maximize the total profit.
# 2. Among all strategies that achieve maximum profit, use the minimum number of transactions.
# 3. A transaction consists of one purchase followed by one sale.
# 4. You cannot hold multiple stocks simultaneously.

# prices = [3, 5, 1, 4, 7, 2]

# buy = prices[0]
# sell = 0
# max_profit = 0

# for i in range(len(prices)-1):

#     if prices[i] < prices[i+1]:
#         if buy > prices[i]:
#             buy = prices[i]

#     if prices[i] > prices[i+1]:
#         sell = prices[i]
#         profit = sell - buy
#         max_profit += profit
#         buy = prices[i+1]

# # Handle the final day
# if prices[-1] > buy:
#     profit = prices[-1] - buy
#     max_profit += profit

# print(max_profit)
#############################################################################
