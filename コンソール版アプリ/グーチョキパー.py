import random


hand = ["グー", "チョキ", "パー"]


pr_score = 0
cp_score = 0

for i in range(3):
    pr = input("グーチョキパーで答えてね: ")
    cp = random.choice(hand)
    print("あなた:", pr)
    print("コンピュータ:", cp)

    if cp == pr:
        print("あいこだね")
    elif (
        (pr == "グー" and cp == "チョキ")
        or (pr == "チョキ" and cp == "パー")
        or (pr == "パー" and cp == "グー")
    ):
        print("あなたのかち")
        pr_score += 1
    else:
        print("あなたの負け")
        cp_score += 1


if pr_score > cp_score:
    print("あなたの価値")
elif cp_score > pr_score:
    print("あなたの負け")
else:
    print("引き分け")
