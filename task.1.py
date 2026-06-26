def calculate_net_profit(revenue,fixed_costs):
    profit = revenue-fixed_costs
    if profit<0:
        return 0
    tax=profit*0.18
    net_profit=profit-tax
result_1=calculate_net_profit(500000,35000)
print(result_1)
result_2=calculate_net_profit(200000,300000)
print(result_2)