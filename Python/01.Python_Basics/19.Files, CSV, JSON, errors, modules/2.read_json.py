import json
# with open("2.1 orders.json", 'r') as json_data:
#     order = json.load(json_data)
#     print(order)
total = 0
with open("2.3 multiple_orders.json", 'r') as multi_json:
    order = json.load(multi_json)
    for i in order:
        print(i["customer"])
        total = total + i["amount"]
print(total)
    
    # with open('2.2 copy_orders.json', 'w') as file:
    #     d = json.dump(order,file)