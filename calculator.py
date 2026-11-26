import math
op = input("İşlemi seçin (+ - * / hyp med): ")
num1 = float(input("İlk numarayı girin: "))
num2 = float(input("İkinci numarayı girin: "))

if op == "+":
    res = num1 + num2
    print(round(res))
elif op == "-":
    res = num1 - num2
    print(round(res))
elif op == "*":
    res = num1 * num2
    print(round(res))
elif op == "/":
    res = num1 / num2
    print(round(res))
elif op == "hyp":
    res = math.sqrt(num1 ** 2 + num2 ** 2)
    print(round(res))
elif op == "med":
    res = (num1 + num2) / 2
    print(round(res))
else: 
    print("Düzgün İşlem Seçin!")