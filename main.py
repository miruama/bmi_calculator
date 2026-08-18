height = float(input("身長(cm)を入力してください:"))
weight = float(input("体重(kg)を入力してください:"))

height_m = height / 100
bmi = weight / (height_m ** 2)

print("BMIは",round(bmi,2),"です")