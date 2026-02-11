num1 = int(input("数字を入力してね: "))
num2 = int(input("数字を入力してね: "))
uu = input("演算子を入力してね(+,-,*,/):")

if uu == "+":
    print(num1 + num2)
elif uu == "-":
    print(num1 - num2)
elif uu == "*":
    print(num1 * num2)
elif uu == "/":
    print(num1 / num2)
else:
    print("+,-,*,/を選んでね")
