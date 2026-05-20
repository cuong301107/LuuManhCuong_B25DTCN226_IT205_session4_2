total_revenue = int(0) 
count = int(0)
target = int(0)
for i in range (1, 8):
    revenue = int(input(f'nhập doanh thu ngày {i}: '))
    count += 1
    total_revenue += revenue
    if revenue > 5000000:
        target +=1
print("------- BÁO CÁO DOANH THU TUẦN --------")
print(f"tổng doanh thu cả tuần: {total_revenue}")
print(f"doanh thu trung bình mỗi ngày : {total_revenue /7}")
print(f"số ngày đạt chỉ tiêu ( > 5.000.000 VNĐ): {target} ngày ")
    