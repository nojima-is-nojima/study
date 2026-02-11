import random

answer = random.randint(1, 100)
print("1~100までの数羽を当ててね")
print(answer)


for i in range(5):
    print("辞めたいときは0と入力してね")
    hh = int(input("何の数字だと思う？:"))

    print(f"{i+1}回目の挑戦です")
    if hh == 0:
        print("ドンマイ")
        break
    elif hh < answer:
        print("それより大きいよ")
    elif hh > answer:
        print("それより小さいよ")
    elif hh == answer:
        print(f"正解!{i+1}回目で当たった")
        break

else:
    print("5回当てれなかったからおしまい")
