def calculate_progress(*deals):
    total=0
    for deal in deals:
        if deal<10000:
            total=total
        elif 10000<=deal<=50000:
            total+=deal*0.05
        else:
            total+=deal*0.1
    return(total)
result_1=calculate_progress(5000, 12000, 60000, 8000)
print(result_1)

