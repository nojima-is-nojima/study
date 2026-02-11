# 文字を克服しよう

# word = "banana"
# list(word)  # ['b','a','n','a','n','a']
# 👉 こうやって「文字1つずつのリスト」と思えば数字と同じ感覚で扱える。

# 	2.	数えるときは len() / count() / set() をセットで覚える
# 	•	len("banana") → 6 （全体の長さ）
# 	•	"banana".count("a") → 3 （指定文字の数）
# 	•	len(set("banana")) → 3 （種類数）
# 	3.	数字の問題と同じに見立てる
# 	•	「母音を数える」＝「3の倍数を数える」と同じ
# 	•	「文字種類数」＝「ユニークな数値の個数」と同じ


words = ["apple", "banana", "grape", "melon", "kiwi"]
count = 0

for word in words:
    if "a" in word:
        count += 1

print(count)


# 🟡 問題3：1文字目が “b” で始まる単語をすべて表示しよう
for i in words:
    if i[0] == "b":
        print(i)


def square(num):
    return num * num


print(square(5))  # 直接結果を表示
# 変数を使わない場合


# ここ関数の復習する時にみること
# def f1(x):
#     print(x * 2)

# def f2(x):
#     return x * 2

# a = f1(5)
# b = f2(5)


# 8.	sum_list(numbers)
# → リストを受け取り、その合計値を返す関数を作ってください。
def sum_list(numbers):
    total = 0
    for i in numbers:
        total += i  # total = total + i
    return total


test = [2, 3, 4, 5]
print(sum_list(test))  # 14

# for文＋リストに追加する
bbb = input("好きな文字を入力してね: ")

result = []
for i in bbb:
    result.append(i)

print(result)


# 文字を逆にする　もし普通の順番にしたいならaaa + i
nnn = input("文字を入力してください: ")
aaa = ""

for i in nnn:
    aaa = i + aaa

print(aaa)

nnn = input("文字を入力してください: ")
for char in reversed(nnn):
    print(char, end="")


words = ["apple", "banana", "cherry"]
upper_words = [w.upper() for w in words]
print(upper_words)
# ここがわからないから後で詳しくGPTに聞くこと

# リストの内包表記は最初に表示させたい内容をかく

# 辞書内包表記 if文とfor文を組み合わせてる
# 先に出力結果を書かないといけないから表示させないといけないやつを書く
# dd = {i: ("偶数" if i % 2 == 0 else "奇数")for i in range(1,11)}
# print(dd)

# set(word) にすると h, e, l, o が 1回ずつだけ出てくる
# e = "hello"
# ee = {ch:e.count(ch)for ch in set(e)}
# print(ee)


yy = ["apple", "banana", "kiwi", "apple"]

# リストをそのまま
print({i: len(i) for i in yy})
# => {'apple': 5, 'banana': 6, 'kiwi': 4}
# "apple" は2回出てくるけど、辞書のキーは一意なので上書きされて最後の値が残る

# setを使った場合
print({i: len(i) for i in set(yy)})
# => {'banana': 6, 'kiwi': 4, 'apple': 5}
# 重複が消えるので "apple" は1回しか登場しない


# class Dog:
#     def __init__(self,name):
#         self.name = name

#     def bark(self):
#         return f"ワン！私は{self.name}だよ"

# pochi = Dog("ぽち")
# print(pochi.bark())
# __init__はクラスからオブジェクトを作った時に自動で呼ばれるメソッド　　オブジェクトを初期化するために使っている
# self はオブジェクト自身を表す
# もし　pochi =Dog("ぽち",3)のときはselfがpochiをしめす

# ファイルのほぞんのかた
# モード　読み書き　　　　　内容の扱い　　　　　　　　　　　使う場面
# "r"   読み書き専用　　　既存内容をそのまま読む　　　　　ファイルを読むだけ
# "w".  書き込み専用　　　既存の内容を全部消して上書き　　新しい内容だけを書きたい時
# "a"　　追記専用　　　　　既存内容の末尾に追加　　　　　　既存のデータに追加したい時
# "x"　　新規作成専用　　　新規のみ　　　　　　　　　　　　ファイルが存在しないときだけつくる
# "r+"　読み書き　　　　　上書き・追記も可　　　　　　　　読みながら書き換える時
# "w+"　読み書き　　　　　全部消えてからになる　　　　　　読み書きを両方したいけどリセットokな時
# "a+"　読み書き　　　　　追記モードで読み書き　　　　　　追加➕読み書き両方したい時


# try:
#     with open("ファイル名","r",encoding="utf-8") as f:
#         for line in f:
#             if line.startswith():
#                 print("もう保存済みです")
#                 return
# except FileNotFoundError:
#     pass
# with open("ファイル名","a",encoding="utf-8")as f:
#     f.write("内容\n")
# print("保存完了")


# 今日の日記をつくるかんすう
# import datetime
# def save_diary():
#     today = datetime.date.today().isoformat()
#     content = input("今日の日記を入力してください:")

#     try:
#         with open("diary.txt","r",encoding="utf-8")as f:
#             for line in f:
#                 if line.startswith(today):
#                     print("今日はすでに保存さてれいます")
#                     return

#     except FileNotFoundError:
#         pass

#     with open("diary.txt","a",encoding="utf-8")as f:
#         f.write(f"{today}:{content}\n")

#     print(f"{today}の日記を保存しました")

# save_diary()

#     today = datetime.date.today().isoformat()
#     content = input("今日の日記を入力してください:")


# .isoformat() → "YYYY-MM-DD" 形式に変換（例: "2025-10-08"）


# class Student:
#     def __init__(self,name,score):
#         self.name = name
#         self.score = score
#     def average(self):
#         return sum(self.score) / len(self.score)
#     def show_info(self):
#         avg = self.average() 別の関数の呼び出しをしたいときは別の変数にだいにゅうして呼び出すことが可能
#         return f"{self.name}さんの平均点は{avg}です"
# s = Student("ゆせ", [80, 100, 70])
# print(s.show_info())

print("--文字列を逆に--")
# kk = "hello"
# nn = reversed(kk) #ここで多分逆になってる？おぶじぇになっているのかな
# vv = "".join(nn) #ここで変数にオブジェを代入している？
# print(vv)

def clean_list(nums):
    cc =[]
    for i in nums:
        if i>=0:
            cc.append(i)
        else:
            cc.append(0)

            
    return cc
print(clean_list([1, -3, 4, -2, 7, -8]))
# 何に置換するのか、append(0)とかで括弧の中に代入したい文字を書く


def word_freq(text):
    words = text.split()  # 空白で単語に区切る
    result = {}
    for w in words:
        if w in result:       # すでに出た単語ならカウントを+1
            result[w] += 1
        else:                 # 初めて出る単語なら1で初期化
            result[w] = 1
    return result

print(word_freq("apple banana apple orange banana banana"))


words = ["apple", "grape", "melon", "kiwi"]
vow = "aiueoAIUEO"
bn =[]
for word in words:
    kk =""
    for i in word:
        if i in vow:
            kk += "*"
        else:
            kk+= i
    bn.append(kk)
print(bn)

def filter_vowel_words(words):
    vowels = "aiueoAIUEO"
    result = []
    for word in words:
        for char in word:
            if char in vowels:
                result.append(word)
                break   # ← この単語に母音があれば追加して次の単語へ
    return result

print(filter_vowel_words(["sky", "apple", "cry", "orange"]))
# 出力: ['apple', 'orange']たんごの



# m1 = int(input("辺1:"))
# m2 = int(input("辺2:"))
# m3 = int(input("辺3:"))

# # 三角形の成立条件チェック
# if m1 + m2 <= m3 or m1 + m3 <= m2 or m2 + m3 <= m1:
#     print("三角形ではありません")
# # 3辺が同じなら正三角形
# elif m1 == m2 == m3:
#     print("正三角形")
# # どれか2辺が同じなら二等辺
# elif m1 == m2 or m1 == m3 or m2 == m3:
#     print("二等辺三角形")
# # それ以外は不等辺
# else:
#     print("不等辺三角形")

print("文字列、数字を逆にする")
# nums = [1, 2, 3, 4, 5]
# nums.reverse()
# print(nums)

# kk = "hello"
# nn = reversed(kk)
# vv = "".join(nn)
# print(vv)


# 問題②のおさらい

# 文字列から
# 	•	英字（a〜z）だけを取り出す
# 	•	大文字は小文字にする
text = "Hello123Python!"
result = []

for ch in text.lower():
    if ch.isalpha():   # 英字かどうか判定
        result.append(ch)

print(result)