def effectiveness_analysis(target_sales,*revenues):
    total_revenue=sum(revenues)
    completed_plan=0
    for revenue in revenues:
        if revenue>target_sales:
            completed_plan+=1
    print(total_revenue,completed_plan)
effectiveness_analysis(50000, 45000, 52000, 60000, 30000)
