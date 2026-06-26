def calculate_bonus(sum_sells,bonus_rate,bonus_min=1500):
    bonus_calculated=sum_sells*bonus_rate
    if bonus_calculated<bonus_min:
        return bonus_min
    return bonus_calculated

manager_1=calculate_bonus(50000,0.05)
print(manager_1)
manager_2=calculate_bonus(10000,0.05,3000)
print(manager_2)