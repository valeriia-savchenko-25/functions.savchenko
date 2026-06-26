def evaluate_credit(income,debt):
    if income<=0:
        return "Відмовлено: некоректний дохід"
    debt_ratio = (debt / income) * 100
    if debt_ratio>40:
        return "Відмовлено: високе кредитне навантаження"
    return "Схвалено"

result_1=evaluate_credit(40000,18000)
print(result_1)
result_2=evaluate_credit(0,18000)
print(result_2)