data = [7, 1, 6, 0, 3]

# buy = data[0]
profit = 0
buy_price = data[0]


for i in range(len(data)):
    if data[i] < buy_price:
        buy_price = data[i]
        day = i

    if data[i] > buy_price and i > day:
        sell = data[i] - buy_price
        
        if sell > profit:
            profit = sell
            best_buy_price = buy_price
    

    

print("BUY PRICE: ",best_buy_price,"DAY: ",day, "profit",profit)
