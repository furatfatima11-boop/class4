print("enter marks obtained in 4 subjects:")
math = int(input("maths:"))
english = int(input("english:"))
history = int(input("history:"))
science = int(input("science:"))
sum = math + english + history + science
print("the sum of all subjects is:",sum)
percentage = (sum / 400) * 100
print("the percentage of all subjects is:",percentage)