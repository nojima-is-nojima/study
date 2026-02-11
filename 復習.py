import random
import datetime
import math

# 9/6復習
# ggg = [i for i in range(1,11)]
# print(ggg)

# ddd = {i: "banana".count(i)for i in "banana"}

# print(ddd)


# def list_sum(suu):
#     sum = 0
#     for i in suu:
#         sum += i
#     return sum

# print(list_sum(ggg))

# class Animal():
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age


# class Cat(Animal):
#     def cry(self):
#         return f"{self.name}はにゃーと鳴いた"


# tama = Cat("tama",11)

# print(tama.cry())

# 9/7

# hhh = [i for i in range(1,21)if i % 3 == 0]
# print(hhh)

# FFF = {i: "progrmming".count(i) for i in "progrmming" }
# print(FFF)

# def min_max(uuu):
#     return min(uuu),max(uuu)

# hhf =[2,6,9,7]
# print(min_max(list([2,6,9,7])))


# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def cry(self):
#         return f"{self.name}がないた"

#     def introduce(self):
#         return f"{self.name}は{self.age}歳です"


# class Dog(Animal):
#     def cry(self):
#         return f"{self.name}がワンとないた"

# poti = Dog("ポチ",4)

# print(poti.cry())

# uuu = [i for i in range(1,31) if i % 5 == 0]
# print(uuu)

# ttt = {i: "hello world".count(i)for i in "hello world"}

# print(ttt)

# def count_vowels(aaa):
#     vowels = "aiueo"
#     ooo = ""
#     for i in aaa:
#         if i in vowels:
#             ooo += i
#     return ooo

# print(count_vowels("hello"))

# class Cat(Animal):
#     def cry(self):
#         return f"{self.name}がにゃーとないた"

# tama = Cat("たま",4)
# print(tama.cry(),tama.introduce())


# def count_chars(word):
#     return len(word)
# print(count_chars("hello"))


# def count_a(word):
#     eee = 0
#     for i in word:
#         if i in "a":
#             eee += 1
#     return eee
# print(count_a("banana"))  # → 3

# def reverse_str(word):
#     reve = "".join(reversed(word))
#     return reve

# print(reverse_str("hello"))
# def sum_even():
#     sum = 0
#     for i in range(1,51):
#         sum+=i
#     print(sum)
# sum_even()

# def square(num):
#     return num * num
# print(square(4))

# def check_even(num):
#     if num % 2 == 0:
#         return "偶数"
#     else:
#         return "奇数"
# print(check_even(7))
# def list_num(nums):
#     sum = 0
#     for i in nums:
#         sum += i
#     return sum
# print(list_num([1,2,3]))

# def list_avg(nums):
#     to = sum(nums)
#     co = len(nums)
#     return to /co
# print(list_avg([1,7,5,3]))


# def list_sum(nums):
#     sum = 0
#     for i in nums:
#         sum += i
#     return sum

# print(list_sum([1,2,3]))

# ooo = {i:"mississippi".count(i) for i in "mississippi"}
# print(ooo)

# iii = [i for i in range(1,31) if i % 3 == 0 and i % 5 == 0]
# print(iii)

# class Animal():
#     def __init__(self,name,age):
#         self.name= name
#         self.age = age
#     def introduce(self):
#         return f"{self.name}は{self.age}歳です"

# class Dog(Animal):
#     def cry(self):
#         return "ワン"

# poti = Dog("ぽち",5)

# print(poti.introduce(),poti.cry())

# def count_vowels(s):
#     vow ="aiueo"
#     sum = 0
#     s = s.lower()
#     for i in s:
#         if i in vow:
#             sum += 1
#     return sum

# print(count_vowels("bananaA"))


# tt = [i for i in range(1,21) if i % 2 == 0]
# print(tt)

# kk ={i:"banana".count(i) for i in "banana"}
# print(kk)

# def bun(nnn):
#     return sum(nnn) / len(nnn)
# print(bun([2,5,8,10]))

# class Dog():
#     def __init__(self,name):
#         self.name = name

#     def cry(self):
#         return "ワン"

# pochi = Dog("ぽち")
# print(pochi.cry())

# iii = [i for i in range(1,11) if i % 2 == 0]

# def str_len(nnn):
#     return len(nnn)

# gg =[i for i in range(1,21) if i % 3 == 0]

# def list_sum(num):
#     return sum(num)
# ooo = [i for i in range(1,31) if i % 5 == 0]
# print(ooo)

# def count_vowels(num):
#     vow ="aiueo"
#     cou = 0
#     for i in num:
#         if i in vow:
#             cou += 1
#     return cou

# print(count_vowels("zozo"))

# class Cat():
#     def __init__(self,name):
#         self.name=name

#     def cry(self):
#         return "にゃー"

# tama = Cat("たま")

# print(tama.cry())

# nums = [3, 7, 2, 8, 5]
# print(max(nums))

# iii = [i for i in range(1,21) if i % 2 == 0]
# def list_sum(num):
#     return sum(num)
# class Dog():
#     def __init__(self):
#         pass
#     def cry(self):
#         return "ワン"

# po= Dog()
# print(po.cry())


# i = [i for i in range(1,31) if i % 3 == 0 and  i % 5 == 0]
# print(i)
# def min_max(num):
#     return min(num),max(num)
# print(min_max([2,4,8,10]))
# pp ={i: "programming".count(m) for i in "programming"}

# print(pp)
# bbb = int(input("数字を入力してね: "))
# if bbb % 2 == 0:
#     print("偶数です")
# else:
#     print("奇数です")

# for i in range(1,21):
#     if i % 3 == 0 and i % 5 == 0:
#         print("FizzBuzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")
#     else:
#           print(i)
#

# yy = [i for i in range(1,31) if i % 2 == 0]
# print(yy)


# ii = {i: "mississippi".count(i) for i in "mississippi"}
# print(ii)
# def list_sum(num):
#     return sum(num)

# print(list_sum([2,9]))
# def abc(nam):
#     if nam % 2 == 0:
#         return "偶数"
#     else:
#         return "奇数"
# print(abc(2))

# for i in range(1,21):
#     if i % 3 == 0 and i % 5 ==0:
#         print("FizzBuzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")
#     else:
#         print(i)


# def reve_mo(moji):
#     reve = "".join(reversed(moji))
#     return reve
# print(reve_mo("python"))

# def min_max(num):
#     rr= max(num) - min(num)
#     return rr

# print(min_max([3,6,9]))

# def turu(mj):
#     pp = "aiueo"
#     cou = 0
#     for i in mj:
#         if i in pp:
#             cou += 1
#     return cou

# print(turu("bananaa"))
# i = 1
# while i < 6:
#     print(i)
#     i += 1


# cou = 0
# while True:
#     i = int(input("数字を入力してね,辞めたい場合は0: "))
#     if i == 0:
#         break
#     cou+= i
# print(cou)

# while True:
#     hhh = random.randint(1,10)
#     jjj = int(input("数字を当ててね: "))
#     if hhh == jjj:
#         print(f"あなたの数字は{jjj}:答えは{hhh}")
#         break
#     elif hhh > jjj:
#         print("上の数字だよ")
#     else:
#         print("下の数字だよ")
# hhh = random.randint(1,10)
# iii = 1
# while True:
#     jjj = int(input("数字を当ててね: "))
#     if hhh == jjj:
#         print(f"あなたの数字は{jjj}:答えは{hhh}",f"{iii}回目で当てられたよ君は")
#         break
#     elif hhh > jjj:
#         print("上の数字だよ")
#         iii+=1
#     else:
#         print("下の数字だよ")
#         iii+=1
# uuu = 1
# while uuu < 11:
#     print(uuu)
#     uuu += 1
# jiji = ""
# while True:
#     huhu = input("文字を好きなだけ入力してね!,終わりたい時はend!!: ")
#     if huhu == "end":
#         break
#     else:
#         jiji +=huhu
#     print(jiji)

# jaken = ["チョキ","グー","パー"]
# py_win= 0
# cp_win = 0
# drow = 0
# while True:
#     py = input("じゃんけんで何出す？: ")
#     cp = random.choice(jaken)
#     print(f"相手は{cp}、あなたは{py}")
#     if py == "n":
#         print(f"結果発表！！！！  あなたの勝ちは{py_win}回、cpの勝ちは{cp_win}回、あいこは{drow}回でした")
#         break
#     elif (py == "グー" and cp == "チョキ")\
#         or(py == "チョキ" and cp == "パー")\
#         or(py == "パー" and cp == "グー"):
#         print("あなたの勝ち")
#         py_win += 1
#     elif py == cp:
#         print("あいこだね")
#         drow += 1
#     else:
#         print("あなたの負け")
#         cp_win += 1

# password = "oreda"
# no= 3

# while True:
#     ii = input("パスワードを入力してね: ")
#     if password == ii:
#         print("ログイン成功")
#         break
#     else:
#         no -= 1
#         if no == 0:
#             print("三回間違えたので1分待ってください")
#             break
#         print(f"パスワードが違います,あと{no}回")
# cou = 0
# while True:
#     rr = int(input("数字を合計100を超えるまで打ってね: "))
#     cou += rr
#     if cou >=100:
#         print(f"合計が100を超えたので終りました。合計は{cou}")
#         break
#     else:
#         print(f"まだ余裕あるよ。現在の合計は{cou}")

# cpu = random.randint(1,10)
# while True:
#     yyy = int(input("数字を入力してね: "))
#     if yyy == cpu:
#         print("正解")
#         break
#     elif yyy > cpu:
#         print(f"{yyy}より小さいよ")
#     else:
#         print(f"{yyy}より大きいよ")


# yy =[i for i in range(1,31) if i % 5== 0]

# jj = {i: "hello world".count(i) for i in "hello world"}

# def min_max(num):
#     return min(num),max(num)
# uu = int(input("数字入力:"))
# if uu % 2 == 0:
#     print("偶数")
# else:
#     print("奇数")

# for i in range(1,21):
#     if i % 3 == 0 and i % 5 ==0:
#         print("FizzBuzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")
#     else:
#         print(i)
# cou =0
# while True:
#     uu = int(input("数字入力:"))
#     cou+= uu
#     if cou >= 50:
#         break


# passw = "python"
# ff = 0
# while True:
#     yy = input("パスわ答えろ:")
#     if yy == passw:
#         break
#     else:
#         ff += 1
#         if ff >= 3:
#             break

# for i in range(1,31):
#     if i % 3 == 0:

#         print(i)

# gg = {i: "mississippi".count(i) for i in "mississippi"}

# def ave(num):
#     return len(num) % sum(num)
# print(ave([1,6,7,2]))
# mmm = ["apple","banana","kiwi"]
# ff ={i: len(i) for i in mmm }
# print(ff)
# sum = 0
# while True:
#     uu = int(input("数字:"))
#     sum+= uu
#     if sum >= 100:
#         print("終わり")
#         break
#     else:
#         pass
# kk = [i for i in range(1,51) if i % 2 == 0]
# print(kk)
# uu ={i: "banana".count(i) for i in "banana"}
# print(uu)

# cou =0
# while True:
#     oo = int(input("数字を入力してね: "))
#     cou += oo
#     if cou >= 30:
#         print("３０を超えたので終ります")
#         break
#     else:
#         print(f"今の合計は{cou}だよ")

# def range_diff(num):
#     return max(num)-min(num)
# print(range_diff([3,5,7,0,1]))

# try:
#     yyy = int(input("数字を入力してね:"))
#     po = 10 / yyy
# except ZeroDivisionError:
#     print("０で割ることはできません")
# else:
#     print(f"成功しました,10/{yyy}は{po}")
# try:
#     ggg = int(input("数字を入力してね: "))
#     uu = 100 / ggg
# except ZeroDivisionError:
#     print("0では割れません")
# except ValueError:
#     print("数字を入力してください。")
# iii = ["apple","banana","kiwi"]
# try:
#     print("以下の中から呼び出したい要素を番号で教えてください")
#     print(iii)
#     fff= int(input("どの要素を引き出しますか: "))
#     if fff ==0:
#         print(iii[0])
#     elif fff == 1:
#         print(iii[1])
#     else:
#         print(iii[2])

# except ValueError:
#     print("数字を入力してください")
# except IndexError:
#     print("その番号はそんざいしません")
# iii = ["apple","banana","kiwi"]
# try:
#     print("以下の中から呼び出したい要素を番号で教えてください")
#     print(iii)
#     fff= int(input("どの要素を引き出しますか: "))
#     print(iii[fff])


# except ValueError:
#     print("数字を入力してください")
# except IndexError:
#     print("その番号はそんざいしません")


# try:
#     uu = int(input("1つ目の数字を入力してください:"))
#     nn = int(input("2つ目の数字を入力してください"))
#     bb = uu / nn
#     print(bb)

# except ValueError:
#     print("数字を入力してください")
# except ZeroDivisionError:
#     print("0では割れません")

# ii = [i for i in range(1,51) if i % 3 == 0]
# print(ii)
# nn = {i:"banana".count(i) for i in "banana"}
# print(nn)
# cou = 0
# while True:
#     yy = int(input("すうじをにゅうりょくしてください:"))
#     cou += yy
#     if cou >= 100:
#         print("100を超えたので終ります")
#         break
#     else:
#         print(f"現在の合計{cou}")
# def min_max(num):
#     return max(num) - min(num)
# print(min_max([1,2,3,4,5]))
# nn = ["apple","banana","kiwi"]
# try:
#     ff = int(input("数字を入力してね:"))
#     print(nn[ff])
# except ValueError:
#     print("数字を入力してください")
# except IndexError:
#     print("その番号の果物はありません")

# try:
#     tt = int(input("1つ目の数字を入力してください:"))
#     oo = int(input("2つ目の数字を入力してください:"))
#     pp = tt / oo
#     print(pp)
# except ZeroDivisionError:
#     print("0では割れません")
# except ValueError:
#     print("すうじをにゅうりょくしてください")

# hh = [i*i for i in range(1,31) if i % 2 == 0 ]
# print(hh)

# jj ={i: "success".count(i) for i in "success"}
# print(jj)

# sums = 0
# while True:
#     tt = int(input("すうじをにゅうりょくしてください:"))
#     sums += tt
#     if sums >= 50:
#         print("50を超えました")
#         break
#     else:
#         print("まだ続きます")

# try:
#     uu = int(input("数字を１"))
#     nn = int(input("数字を２"))
#     mm = uu /nn
# except ZeroDivisionError:
#     print("0は辞めてね")
# except ValueError:
#     print("数字を入力してね")
# else:
#     print(mm)

# def even_squares(nums):
#     return [i*i for i in nums if i % 2 == 0]
# print(even_squares([1,2,3,4,5,6,7,8,9,10]))

# def count_chars(s):
#     nn = {i:s.count(i) for i in s}
#     return nn
# print(count_chars("mississipi"))

# def extract_vowels(s):
#     vow ="aiueoAIUEO"
#     oo =""
#     for i in s:
#         if i in vow:
#             oo += i
#     return oo
# print(extract_vowels("Hello, WORLD!"))

# def accumulate_until_200():
#         cou = 0
#         while True:
#             try:
#                 tt =int(input("数字を入力してください:"))
#                 cou += tt
#                 if cou >=200:
#                     print(f"合計は{cou}でした")
#                     break
#             except ValueError:
#                 print("数字を入力してね")

# accumulate_until_200()

# def save_fortune():
#     date_str = datetime.date.today().isoformat()
#     fortune_list =["大吉","中吉","吉","凶"]
#     fortune = random.choice(fortune_list)

#     try:
#         with open("fortunes.txt","r",encoding="utf-8")as f:
#             lines = f.readlines()
#             for line in lines:
#                 if line.startswith(date_str):
#                     print("今日はすでに保存済みです")
#                     return
#     except FileNotFoundError:
#         pass

#     with open("fortunes.txt","a",encoding="utf-8")as f:
#         f.write(f"{date_str}:{fortune}\n")
#     print(f"{date_str}の運勢({fortune})を保存しました")

# save_fortune()

# def filter_squeare_evens(nums):
#     for i in nums:
#         if  i % 2 == 0:
#             return i
# print(filter_squeare_evens([1,2,3,4,5,6]))

# bb = [i for i in range(1,51) if i % 3 == 0 or i % 5 == 0]
# print(bb)

# hh = {i:"programming".count(i) for i in "programming"}
# print(hh)

# sumss = 0
# while True:
#     kk = int(input("数字を合計２００になるまで入力してください"))

#     try:
#         sumss+= kk
#         if sumss >= 200:
#             print(f"合計は{sumss}")
#             break
#         else:
#             print(f"まだ{sumss}")
#     except ValueError:
#         print("数字を入力してください")


# def extract_vowelos(s):
#     vow ="aiueo"
#     vv = ""
#     for i in s:
#         if i in vow:
#             vv += i
#     return vv

# print(extract_vowelos("Hello World"))


# def save_message():
#     today = datetime.date.today().isoformat()
#     msg = input("今日のメッセージを書いてね")
#     try:
#         with open("message.txt","r",encoding="utf-8")as f:
#             for line in f:
#                 if line.startswith(today):
#                     print("今日はすでに保存されています")
#                     return

#     except FileNotFoundError:
#         pass

#     with open("message.txt", "a",encoding="utf-8" )as f:
#         f.write(f"{today}:{msg}\n")

#     print(f"{today}のメッセージを保存しました")

# print(save_message())


# hh = [i for i in range(1,51) if i % 3 == 0 or i % 7 == 0]
# print(hh)

# ll = {i:"success".count(i)for i in "success"}
# print(ll)

# def extract_vowels(s):
#     vow = "aiueoAIUEO"
#     bo = ""
#     for i in s:
#         if i in vow:
#             bo+=i
#     return bo
# print(extract_vowels("Hello PytOn"))

# sums =0
# while True:

#     try:
#         bb = int(input("合計100になるまで数字を入力してね: "))
#         sums += bb
#         if sums >= 100:
#             print(f"合計が100を超えました!({sums})")
#             break
#         else:
#             pass
#     except ValueError:
#         print("数字を入力してください")


# def nikida():
#     today = datetime.date.today().isoformat()
#     niki = input("今日の日記を書いてください:")

#     try:
#         with open("diary.txt","r",encoding="utf-8")as f:
#             for line in f:
#                 if line.startswith(today):
#                     print("今日はすでに保存されています")
#                     return
#     except FileNotFoundError:
#         pass

#     with open("diary.txt","a",encoding="utf-8")as f:
#         f.write(f"{today}:{niki}\n")
#     print(f"{today}の日記はほぞんされました")
# nikida()


# bbn= [i for i in range(1,101)if i % 3==0 or i % 7== 0 ]
# print(bbn)

# def sum_even(fff):
#     sums =0
#     for i in fff:
#         if i % 2 == 0:
#             sums+=i
#     return sums

# print(sum_even([1,2,3,4,5,6]))

# while True:

#     try:
#         uu =int(input("数字を入力してください:"))
#         nn = 100 / uu
#         print(nn)
#         break
#     except ZeroDivisionError:
#         print("0では割れません")
#         continue
#     except ValueError:
#         print("数字を入力してください")
#         continue

# def range_diff(nums):
#     return max(nums)-min(nums)
# print(range_diff([3, 10, 6, 1, 9]))
# # 出力例: 9

# def even_squares(nums):
#     sums = []
#     for i in nums:
#         if i % 2 ==0:
#             sums.append(i*i)
#     return sums


# print(even_squares([1, 2, 3, 4, 5, 6]))
# # 出力例: [4, 16, 36]

# bb = {i:"".count(i) for i in ""}

# def count_chars(s):
#     ee = {i:s.count(i)for i in s}
#     return ee
# print(count_chars("banana"))
# # 出力例: {'b': 1, 'a': 3, 'n': 2}


# oo = [i for i in range(1,101) if i % 3 == 0 or i % 7 == 0]
# print(oo)

# def sum_even(nums):
#     sums = 0
#     for i in nums:
#         if i % 2 == 0:
#             sums+=i
#     return sums
# print(sum_even([1,2,3,4,5,6]))

# def count_chars(s):
#     return {i:s.count(i)for i in s}

# print(count_chars("success"))
# # 出力例: {'s': 3, 'u': 1, 'c': 2, 'e': 1}

# def average(nums):
#     return sum(nums)/ len(nums)


# print(average([10,20,30]))
# # 出力例: 20.0

# try:
#     nn = int(input("数字を入力してください:"))
#     bb = 100/nn
#     print(bb)

# except ZeroDivisionError:
#     print("0で割ることはできません")

# def multi_list():
#     return [i for i in range(1,101) if i % 3==0 and i% 5 == 0]

# print(multi_list())

# def range_diff(nums):
#     return max(nums) - min(nums)
# print(range_diff([5, 1, 8, 3, 10]))

# def even_squares(nums):
#     ff = []
#     for i in nums:
#         if i % 2 == 0:
#             ff.append(i*i)
#     return ff
# print(even_squares([1,2,3,4,5,6]))
# # 出力例: [4, 16, 36]

# def extract_vowels(s):
#     vow = "aiueo"
#     ooo = ""
#     for i in s:
#         if i in vow:
#             ooo += i
#     return ooo
# print(extract_vowels("Hello Python"))
# # 出力例: "eoo"

# smss = 0
# while True:
#     try:
#         bb = int(input("数字を入力してください:"))
#         smss += bb
#         if smss>=100:
#             print("合計が100を超えたので終わります")
#             break
#         else:
#            pass
#     except ValueError:
#         print("数字をにゅうりょくしてください")


# def split_even_odd(nums):
#     gg=[]
#     nn =[]
#     for i in nums:
#         if i % 2 == 0:
#             gg.append(i)
#         else:
#             nn.append(i)
#     return gg , nn

# print(split_even_odd([1,2,3,4,5,6,7,8,9]))
# # 出力例: ([2,4,6,8], [1,3,5,7,9])

# def sum_and_average(nums):
#     return sum(nums), sum(nums)/ len(nums)
# print(sum_and_average([10, 20, 30]))
# # 出力例: (60, 20.0)
# def long_words(words):
#     bb =[]
#     for i in words:
#         if len(i) >= 5:
#             bb.append(i)
#     return bb
# print(long_words(["apple", "hi", "banana", "pen", "orange"]))
# # 出力例: ['apple', 'banana', 'orange']

# def safe_divide(a,b):
#     try:
#         vv = a / b
#     except ZeroDivisionError:
#         return "ゼロで割ることはできません"
#     except TypeError:
#         return "数字を入力してください"
#     else:
#         return vv
# print(safe_divide(10, 2))   # 出力: 5.0
# print(safe_divide(10, 0))   # 出力: 0では割れません
# print(safe_divide("a", 5))  # 出力: 数字を入力してください

# def countdown(n):

#     for i in range(n,0,-1):
#         print(i)
#     return "発射"

# print(countdown(5))
# 出力例:
# 5
# 4
# 3
# 2
# 1
# 発射！
# class Person:
#     def __init__(self,name,age):
#         self.name= name
#         self.age= age
#     def introduce(self):
#         print(f"こんにちは、私は{self.name}です。{self.age}さいです")
# yuse = Person("ゆせ",19)
# yuse.introduce()
# 出力: こんにちは、私はゆせです。19歳です。

# class Rectangle:
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b

#     def area(self):
#         return self.a * self.b
#     def perimeter(self):
#         return self.a *2 + self.b *2


# r = Rectangle(5, 8)
# print(r.area())       # 40
# print(r.perimeter())  # 26

# class BankAccount:
#     def __init__(self,name,amount):
#         self.name= name
#         self.amount= 0
#     def deposit(self,niki):
#         self.amount += niki
#         return self.amount
#     def withdraw(self,mina):
#         self.amount-=mina
#         return self.amount
#     def check_balance(self):
#         return self.amount
# acc = BankAccount("Yuse", 1000)
# # acc.deposit(500)
# # acc.withdraw(200)
# # acc.check_balance()
# # 出力例:
# # 残高は1300円です
# print(acc.deposit(500))   # 1500
# print(acc.withdraw(200))  # 1300

# class ShoppingCart:
#     def __init__(self):
#         self.cart = []

#     def add_item(self,item):
#         self.cart.append(item)
#         return f"{item}をカートに追加しました"
#     def remove_item(self,item):
#         try:
#             self.cart.remove(item)
#             return f"{item}をかーとから削除しました"
#         except ValueError:
#             return "そんなアイテムはカートに入っていません"
#     def show_items(self):
#         if not self.cart:
#             return "カートはからです"
#         return f"現在のカート:{','.join(self.cart)}"
# cart = ShoppingCart()
# print(cart.add_item("りんご"))
# print(cart.add_item("バナナ"))
# print(cart.show_items())
# print(cart.remove_item("りんご"))
# print(cart.show_items())
# 出力:
# カートの中身: ['りんご', 'バナナ']
# カートの中身: ['バナナ']


# class Student:
#     def __init__(self,name,score):
#         self.name = name
#         self.score= score
#     def average(self):
#        tt = sum(self.score.values())
#        cou = len(self.score)
#        return tt / cou

# s = Student("ゆせ", {"Python": 85, "Math": 90, "English": 78})
# print(s.average())
# # 出力: 84.3333...


# jj = [i for i in range(1,51)if i % 3 == 0 or i % 5 == 0]
# print(jj)

# kk = {i:"success".count(i) for i in "success"}
# print(kk)

# try:
#     ll = int(input("数字を入力してください:"))
#     nn = 100/ ll
# except ZeroDivisionError:
#     print("0で割ることはできません")
# except ValueError:
#     print("数字を入力してください")
# else:
#     print(nn)

# def average(nums):
#     return sum(nums) / len(nums)
# print(average([10, 20, 30]))
# # 出力: 20.0

# def even_squares(s):
#     ii = []
#     for i in s:
#         if i % 2 == 0:
#             ii.append(i*i)
#     return ii
# print(even_squares([1,2,3,4,5,6]))
# # 出力: [4, 16, 36]

# class Dog:
#     def __init__(self,name,age):
#         self.name= name
#         self.age= age
#     def bark(self):
#         print( f"ワン！{self.name}が吠えた")
#     def get_info(self):
#         return f"{self.name}は{self.age}さいです"
# dog1 = Dog("ポチ", 3)
# dog1.bark()
# print(dog1.get_info())
# # 出力例:
# # ワン！ポチが吠えた！
# # ポチは3歳です

# class ShoppingCart:
#     def __init__(self):
#         self.cart= []
#     def add_item(self,item):
#         self.cart.append(item)
#         print(f"カートに{item}が追加されたよ")
#     def remove_item(self,item):
#         self.cart.remove(item)
#         print(f"カートから{item}が削除されたよ")
#     def show_items(self):
#         print(self.cart)
# cart = ShoppingCart()
# cart.add_item("りんご")
# cart.add_item("バナナ")
# cart.show_items()
# cart.remove_item("りんご")
# cart.show_items()

# ll = [i for i in range(1,51)if i % 3 == 0 or i % 7 == 0 ]
# print(ll)

# kk = {"banana".count(i)for i in "banana"}
# print(kk)

# def average(num):
#     return sum(num) / len(num)

# print(average([1,3,4,8]))

# try:
#     mm = int(input("数字を入力を入力してください:"))
#     nn = 100 / mm

# except ZeroDivisionError:
#     print("0ではわれません")
# except ValueError:
#     print("数字を入力してください")
# else:
#     print(nn)

# def extract_vowels(s):
#     voe = []
#     ii = "aiueo"
#     for i in s:
#         if i in ii:
#             voe.append(i)
#     return voe

# print(extract_vowels("banana"))


# def double_evens(nums):
#     nn =[]
#     for i in nums:
#         if i % 2 == 0:
#             nn.append(i*2) 
#         else:
#             nn.append(i)
#     return nn
# print(double_evens([1,2,3,4,5]))  
# # 出力: [1, 4, 3, 8, 5]

# class Student:
#     def __init__(self,name,score):
#         self.name = name
#         self.score = score
#     def average(self):
#         return sum(self.score) / len(self.score)
#     def show_info(self):
#         avg = self.average()
#         return f"{self.name}さんの平均点は{avg}です"
# s = Student("ゆせ", [80, 100, 70])
# print(s.show_info())

# def safe_divide(a,b):
#     try:
#         gg = a/b
#     except ZeroDivisionError:
#         return "0で割ることはできません"
#     except TypeError:
#         return "数字を入力してください"
#     else:
#         return gg

# print(safe_divide(6,'a'))

# def extract_vowels(s):
#     bb=[]
#     vow = "aiueo"
#     for i in s:
#         if i in vow:
#             bb.append(i)
#     return bb
# print(extract_vowels("Hello world"))

# text = "Python"
# text1 = reversed(text)
# text2 = "".join(text1)
# print(text2)

# def reverse_string(s):
#     ss = reversed(s)
#     sss = "".join(ss)
#     return sss

# print(reverse_string("Hello"))


# hh = [i for i in range(1,100)if i % 3== 0 and i% 5  == 0]
# print(hh)

# def double_even(nums):
#     ik =[]
#     for i in nums:
#         if i %2 == 0:
#             ik.append(i*2)
#         else:
#             ik.append(i)
#     return ik
# print(double_even([1,2,3,4,5]) )

# try:
#     ll = int(input("数字を入力してください:"))
#     lo = int(input("数字を入力してください:"))
#     nn = ll / lo
# except ZeroDivisionError:
#     print("０でわることはできません")
# except ValueError:
#     print("数字を入力してください")
# else:
#     print(nn)

# def extract_vowels(text):
#     vow = "aiueo"
#     kk=[]
#     for i in text:
#         if i in vow:
#             kk.append(i)
#     return kk
# print(extract_vowels("Hello Python") )

# class Rectangle:
#     def __init__(self,tate,yoko):
#         self.tate=tate
#         self.yoko= yoko
#     def area(self):
#         mm = self.tate * self.yoko
#         return f"面積は{mm}"
#     def perimeter(self):
#         bb = self.tate * 2 + self.yoko*2
#         return f"周囲の長さは{bb}"
# r = Rectangle(5, 8)
# print(r.area())      # 40
# print(r.perimeter()) # 26

# bnn = [i for i in range(1,51)if i % 3 == 0 and i % 5 == 0]
# print(bnn)
# def double_even(nums):
#     kkk =[]
#     for i in nums:
#         if i % 2 == 0:
#             kkk.append(i*2)
#     return kkk
# print(double_even([1,3,5,7,8]))
# try:
#     nnn = int(input("数字を入力してね:"))
#     nnk = int(input("数字を入力してね:"))
#     mmm = nnn / nnk
# except ZeroDivisionError:
#     print("0で割ることはできません")
# except ValueError:
#     print("数字を入力してください")
# else:
#     print(mmm)
# def extract_vowels(text):
#     vow ="aiueo"
#     bbb =[]
#     for i in text:
#         if i in vow:
#             bbb.append(i)
#     return bbb
# print(extract_vowels("Hello World"))

# class Rectangle:
#     def __init__(self,tati,yoti):
#         self.tati=tati
#         self.yoti=yoti
#     def area(self):
#         return self.tati * self.yoti
#     def perimeter(self):
#         return self.tati*2 + self.yoti*2

# ooo= Rectangle(4,6)
# print(ooo.area())
# print(ooo.perimeter())

# def score_summary(d):
#     nn =sum(d.values())
#     nnn =nn/len(d.values())
#     return f"合計は{nn}:平均は{nnn}"
# print(score_summary ( {"math": 80, "english": 75, "science": 90}))

# def flatten(nums):
#     result = []
#     for i in nums:
#         result.extend(i)
#     return result
# print(flatten([[1, 2], [3, 4, 5], [6]]))





# def safe_square_root(v):
#     try:
#         if v <= -1:
#             return "負の数の平方根は取れません"
#         else:
#             return v ** 0.5
#     except ValueError:
#         print("数字を入力してください")
# print(safe_square_root(-2))
# lll = [i for i in range(1,101)if i % 2 == 0 and i % 3 == 0]
# print(lll)
# def triple_even(nums):
#     kk = []
#     for i in nums:
#         if i % 2 == 0:
#             kk.append(i*3)
#     return kk
# print(triple_even([1, 2, 3, 4, 5, 6] ))

# mmm = {i:"programming".count(i)for i in "programming"}
# print(mmm)
# def extract_vowels(s):
#     ooo = "aiueo"
#     bbb = ""
#     for i in s:
#         if i in ooo:
#             bbb += i
#     return bbb
# print(extract_vowels("Hello Python"))

# try:
#     ggg = int(input("数字を入力してください:"))
#     ccc = 100/ggg
# except ZeroDivisionError:
#     print("0で割ることはできません")
# except ValueError:
#     print("数字を入力してください")
# else:
#     print(ccc)


# hh = [i for i in range(1,101)if i % 2 == 0 and i % 7 == 0]
# print(hh)
# hj = {i:"succes".count(i) for i in set("success")}
# print(hj)

# def transform_list(nums):
#     lll = [ ]

#     for i in nums:
#         if i % 2 == 0:
#             lll.append(i*i)
#         else:
#             lll.append(i)
#     return lll
# print(transform_list([1,2,3,4]))

# try:
#     jj = int(input("数字を入力してください"))
#     jl = int(input("数字を入力してください"))
#     mm = jj / jl
# except ZeroDivisionError:
#     print("0で割ることはできません")
# except ValueError:
#     print("数字を入力してください")
# else:
#     print(mm)
# class Counter:
#     def __init__(self):
#         self.value=0
#     def increment(self):
#         self.value +=1
        
    
# c = Counter()
# c.increment()
# c.increment()
# print(c.value)  # 2 が出ること

# hh =[i for i in range(1,101)if i%3 ==0 and i % 5 == 0]
# print(hh)

# ll ={i:"mississippi".count(i)for i in "misisippi"}
# print(ll)
# try:
#     oo = int(input("数字を入力してください:"))
#     oa = int(input("数字を入力してください:"))
#     lm = oo / oa

# # except ZeroDivisionError:
# #     print("0で割ることはできません")
# # except ValueError:
# #     print("数字を入力してください")
# # else:
# #     print(lm)
# # def extract_vowels(s):
# #     vor = "aiueo"
# #     vv = []
# #     for i in s:
# #         if i in vor:
# #             vv.append(i)
# #     return vv
# # print(extract_vowels("Hello Python"))
# # class Counter:
# #     def __init__(self):
# #         self.count=0
# #     def increment(self):
# #         self.count+=1
# #     def get_value(self):
# #         return self.count
# # c = Counter()
# # c.increment()
# # c.increment()
# # print(c.get_value())  # 2

# # def even_square_list(nums):
# #     kk =[]
# #     for i in nums:
# #         if i % 2==0:
# #             kk.append(i*i)
# #     return kk
# # print(even_square_list([1, 2, 3, 4, 5, 6]))
# # # 期待 => [4, 16, 36]

# # # try:
# # #     jj = int(input("数字を入力してください:"))
# # #     ja = int(input("数字を入力してください:"))
# # #     nk = jj / ja
# # # except ZeroDivisionError:
# # #     print("0で割ることはできません")
# # # except ValueError:
# # #     print("数字を入力してください")
# # # else:
# # #     print(nk)

# # def count_chars(s):
# #     return {i: s.count(i)for i in set(s)}

# # print(count_chars("banana"))
# # 期待 => {"b": 1, "a": 3, "n": 2}


# # gg = [i for i in range(1,101) if i % 7 ==0]
# # print(gg)

# # hh = {i:"enginnering".count(i) for i in set("enginnering")}
# # print(hh)

# # try:
# #     kk =int(input("数字を入力してね:"))
# #     ak =int(input("数字を入力してね:"))
# #     ll = kk /ak
# # except ZeroDivisionError:
# #     print("0で割ることはできません")
# # except ValueError:
# #     print("数字を入力してください")
# # else:
# #     print(ll)

# # # def extract_vowels(s):
# # #     vow ="AIUEOaiueo"
# # #     bb = []
# # #     for i in s:
# # #         if i in vow:
# # #             bb.append(i)
# # #     return bb
# # # print(extract_vowels("HEllo Python"))

# # # class Counter:
# # #     def __init__(self):
# # #         self.count=0
# # #     def increment(self):
# # #         self.count +=1
# # #     def get_value(self):
# # #         return self.count
# # # C=Counter()
# # # C.increment()
# # # C.increment()
# # # print(C.get_value())

# # # def clean_list(nums):
# # #     cc =[]
# # #     for i in nums:
# # #         if i>=0:
# # #             cc.append(i)
# # #         else:
# # #             cc.append(0)

            
# # #     return cc
# # # print(clean_list([1, -3, 4, -2, 7, -8]))

# # def count_vowels(s):
# #     vow = "aiueo"
# #     bl= []
# #     for i in s:
# #         if i in vow:
# #             bl.append(i)
# #     return len(bl)
# # print(count_vowels("hello python programming"))

# # def safe_int(value):
# #     try:
# #         n= float(value)
# #         return n

# #     except ValueError:
# #         return "数字ではありません"
# # print(safe_int("123") )
# # print(safe_int("abc"))

def total_matrix(matrix):
    result =[]
    count=0
    for i in matrix:
        result.extend(i)
        
    return sum(result)
print(total_matrix([[1,2,3],[4,5],[6]]))


# def multi_filter():
#     return [i for i in range(1,101)if i % 3 == 0 or i % 7==0]
# print(multi_filter())

# def count_chars(text):
#     return {i: text.count(i)for i in set(text)}
# print(count_chars("Hello"))
# def safe_divide():
#     try:
#         vv = int(input("数字を入力してください:"))
#         mm = 100/vv
#     except ZeroDivisionError:
#         return ("0で割ることはできません")
#     except ValueError:
#         return ("数字を入力してね")
#     else:
#         return mm
# print(safe_divide())
# def extract_vowels(text):
#     vow="aiueoAIUEO"
#     oo = []
#     for i in text:
#         if i in vow:
#             oo.append(i)
#     return oo
# print(extract_vowels("HEllo Python"))

# class Counter:
#     def __init__(self):
#         self.count=0
#     def increment(self):
#         self.count+=1
#     def get_value(self):
#         return self.count
# c = Counter()
# c.increment()
# c.increment()
# print(c.get_value())  # 2

# def normalize(nums):
#     kk =[]
#     for i in nums:
#         if i >=0:
#             kk.append(i*2)
#         else:
#             kk.append(0)
#     return kk
# print(normalize([1,-3,4,-2,6,0,5]))

# def count_letters(s):
#     vowels =[]
#     consonants = []
#     ll = "aiueo"
#     for i in s:
#         if i in ll:
#             vowels.append(i)
#         else:
#             consonants.append(i)
#     return f"vowels:{len(vowels)},consonants{len(consonants)}"
# print(count_letters("Hello"))

# def safe_inout_int():
#     try:
#         jj = int(input("正しい数次を入力してね:"))
    
#     except ValueError:
#         print("整数を入力してください（全角・小数・文字は不可）")
#     else:
#         print(jj)
# safe_inout_int()
# def multi_filter():
#     return [i for i in range(1,101)if i % 3 == 0 or i % 7== 0]
# print(multi_filter())
# def count_chars(s):
#     return {i:s.count(i)for i in s}
# print(count_chars("banana"))
# def save_divide():
#     try:
#         hh = int(input("数次を入力してください:"))
#         ha = int(input("数次を入力してください:"))
#         jj = hh/ha
#     except ZeroDivisionError:
#         print("0で割ることはできません") 
#     except ValueError:
#         print("数次を入力してください")
#     else:
#         print(jj)
# # save_divide()

# def extract_vowels(s):
#     vow ="aiueo"
#     mm = []
#     for i in s:
#         if i in vow:
#             mm.append(i)
#     return mm
# print(extract_vowels("Hello Python"))
# def normalize(nums):
#     bb =[]
#     for i in nums:
#         if i >= 0:
#             bb.append(i*2)
#         else:
#             bb.append(0)
#     return bb
# print(normalize([1,-3,4,-2,6,0]))
# def count_letters(s):
#     vow ="aiueoAIUEO"
#     nn =[]
#     vj =[]
#     uu =s.replace(" ","")
#     for i in uu:
#         if i in vow:
#             nn.append(i)
#         else:
#             vj.append(i)
#     return f"母音:{len(nn)},子音:{len(vj)}"
# print(count_letters("Hello Python"))


# def score_summary(dict):
#     bb = sum(dict.values())
#     bbb= len(dict.values())
#     bbbb = bb/ bbb
#     return f"合計は{bb}、平均は{bbbb}、科目数は{bbb}"
# print(score_summary({"math": 80, "english": 75, "science": 90}))


# def diff_list(a,b):
#     vv =[]
#     bb = []
#     for i in a:
#         if i in b:
#             vv.append(i)
#         else:
#             bb.append(i)
#     return bb
# print(diff_list([1,2,3,4], [3,4,5]))
# def max_matrix(matrix):
#     result =[]
#     for i in matrix:
#         result.extend(i)
#     return max(result)
# print(max_matrix([[1,5,2],[9,0,-1],[4,3]]))

# def safe_positive_int():
#     try:
#         hh = int(input("数字を入力してください:"))
#         if hh >= 0:
#             print(f"{hh}は正の数なのでおk")
#         else:
#             print("正の整数を入力してください")
#     except ValueError:
#         print("数字を入力してください")
# safe_positive_int()

# jj = [i for i in range(1,101) if i % 3 ==0 and i % 5 == 0]
# print(jj)
# gg = {i:"mississippi".count(i)for i in set("mississippi")}
# print(gg)
# def safe_divide(a,b):
#     try:
#         mm = a / b
#     except ZeroDivisionError:
#         return "0でわれない"
#     except ValueError:
#         return "数字を入力してください"
#     else:
#         return mm
# print(safe_divide(6,2))

# vvv = "Hello Python Programming" 
# vow = "aiueoAIUEO"
# bb =[]
# for i in vvv:
#     if i in vow:
#         bb.append(i)
# print(bb)
    
# class Counter:
#     def __init__(self):
#         self.count = 0
#     def increment(self):
#         self.count+=1

#     def get_value(self):
#         print(self.count)
# c = Counter()
# c.increment()
# c.increment()
# c.get_value()
# 
# def transform_list(nums):
#     gg =[]
#     for i in nums:
#         if i % 2 ==0:
#             gg.append(i*2)
#         else:
#             gg.append(i)
#     print(gg)

# transform_list([1,2,3,4]) 

# def unique_only(num):
#     uu =[]
#     for i in num:
#         if num.count(i)==1:
#             uu.append(i)
#     print(uu)
# unique_only([1,2,2,3,4,4,5])

# def filter_triple_even(nums):
#     kk =[]
#     for i in nums:
#         if i % 2 == 0:
#             kk.append(i*3)

#     return kk
# print(filter_triple_even([1,2,3,4,5,6]))

# def extract_digits(s):
#     jj ="1234567890"
#     pp = ""
#     for i in s:
#         if i in jj:
#             pp+= i
#     return pp
# print(extract_digits("abc123xyz45") )

# hj = [ i for i in range(1,101) if (i % 3 == 0 or i % 7 == 0) and i % 2 == 0 ]
# print(hj)


# jj = [i for i in range(1,51) if i % 2 == 0 and i % 7 == 0]
# print(jj)
# def count_chars(s):
#     gg = {i:s.count(i) for i in set(s)}
#     return gg
# print(count_chars("bananaapple"))

# def safe_divide(a,b):
#     try:
#         ss = a / b
#     except ZeroDivisionError:
#         print("0で割ることはできません")
#     except ValueError:
#         print("数字を入力してください")
#     else:
#         print(ss)
# safe_divide(6,2)
# def normalize(nums):
#     ff =[]
#     for i in nums:
#         if i >= 1:
#             ff.append(i*2)
#         else:
#             ff.append(0)
#     return ff
# print(normalize([1, -3, 4, -2, 6, 0]))
# def extract_vowels(s):
#     kk = "aiueoAIUEO"
#     hh = []
#     for i in s:
#         if i in kk:
#             hh.append(i)
#     return hh
# print(extract_vowels("Hello Python"))
# numbers = [1, 2, 3, 4, 5]
# mm =[]
# for i in numbers:
#     if i % 2 == 0:
#         mm+=i
# print(mm)

# def triple_double(nums):
#     mm = []
#     for i in nums:
#         if i % 3 == 0:
#             mm.append(i*2)
#         else:
#             mm.append(i)
#     return mm
# # 実行例
# print(triple_double([1, 3, 4, 6, 9]))
# # 出力例: [1, 6, 4, 12, 18]

# def filter_vowel_words(words):
#     vowels = "aiueoAIUEO"
#     result = []
#     for word in words:
#         for char in word:
#             if char in vowels:
#                 result.append(word)
#                 break   # ← この単語に母音があれば追加して次の単語へ
#     return result

# print(filter_vowel_words(["sky", "apple", "cry", "orange"]))
# # 出力: ['apple', 'orange']

# try:
#     mmm = int(input("数字を入力してください:"))
#     mmmm = int(input("数字を入力してください:"))
#     nn = mmm / mmmm
# except ZeroDivisionError:
#     print("0で割ることはできません")
# except ValueError:
#     print("数字を入力してください")
# else:
#     print(nn)



# nn = 0
# if nn == 0:
#     print("ゼロです")
# elif nn <= -1:
#     print("マイナスの数です")
# elif nn <= 10:
#     print("小さい数です")
# elif nn <=100:
#     print("中くらいの数です")
# else:
#     print("大きい数です")



# bb = (input("数字を入力してください:"))
# if len(bb) == 0:
#     print("空白です")
# elif bb.isdigit():
#     print("数字が入力されました")
# elif bb.isalpha():
#     print("英字が入力されました")
# else:
#     print("英数字が混ざっています")

# m1 = int(input("辺の長さplase:"))
# m2 = int(input("辺の長さplase:"))
# m3 = int(input("辺の長さplase:"))
# if m1 == m2 and m1 == m3:
#     print("三角形です")
# elif m1 == m2 or m1 ==m3:
#     print("二等辺三角形")
# elif m2 == m3:
#     print("二等辺三角形")
# else:
#     print("不等辺三角形")


# timea = input("今の時間帯を教えてね:")
# if timea == "朝":
#     print("おはよ")
# elif timea == "昼":
#     print("こんちは")
# elif timea == "夜":
#     print("こばは")
# else:
#     print("わかりません")

# age = int(input("年齢を教えてね:"))

# if age <=-1:
#     print("-は対応していません")
# elif age <18:
#     print("未成年です")
# elif age <65:
#     print("成人です")
# else:
#     print("シニアです")

# user = input("ユーザー名を入力してください:")
# passw = input("パスワードを入力してください:")
# if (user == passw) and  user=="admin":
#     print("ログイン成功")
# else:
#     print("ログイン失敗")

# weser = ["晴れ","雨","曇り"]
# use = input("今日の天気を入力してね:")
# if use == weser[0]:
#     print("今日はいい天気だね")
# elif use == weser[1]:
#     print("傘を忘れずに")
# elif use == weser[2]:
#     print("ちょっとどんよりしてる")
# else:
#     print("判定できません")


# items = int(input("商品の値段を入力してね:"))
# if items >= 1000:
#     print("10%割引")
# elif items >=500:
#     print("5%割引")
# else:
#     print("割引なし")
# mm = []
# for i in range(1,101):
#     if i % 3 == 0 and i % 5== 0:
#         mm.append(i)
# print(mm)

# hh = input("文字を入力してください:")
# bb = hh.count("the")
# print(bb)


# def vvv(text):
#     jn = "aiueo"
#     ll = []
#     vv = []
#     for i in text:
#         if i in jn:
#             ll.append(i)
#         else:
#             vv.append(i)
#     return len(ll), len(vv)

# print(vvv("Hello"))

# uu = int(input("数字を入力してください:"))
# if uu % 2 == 0:
#     print("偶数")
# elif uu % 2 == 1:
#     print("奇数")
# else:
#     print("測定できません")


# nums = [10, 20, 30, 40, 50]
# ll = sum(nums)
# bb = ll / len(nums)

# print(f"合計は{ll}平均は{bb}")

# nn = 0
# for i in range(1,11):
#     nn += i
# print(nn)

# voww = "aiueo"
# kkk = "Hello Python"
# bnb = []
# for i in kkk:
#     if i in voww:
#         bnb.append(i)
# print(bnb)
# numbers = [5, 12, 8, 3, 20, 15]
# print(max(numbers))

# def transform_even(nums):
#     ll = []
#     for i in nums:
#         if i % 2 == 0:
#             ll.append(i*2)
#         else:
#             ll.append(i)
#     return ll
# print(transform_even([1,2,3,4,5]))

# for i in range(1,11):
#     print(i)
# hh = int(input("数字を入力してください:"))
# if hh == 0:
#     print("0")
# elif hh >= 1:
#     print("正の数")
# else:
#     print("負の数")
# nums = [3, 5, 7]
# print(sum(nums))
# def a_count(text):
#     kk = []
#     kp = "a"
#     for i in text:
#         if i in kp:
#             kk.append(i)
#     return len(kk)
# print(a_count("banana"))
# lll = [1,2,3,4,5,6] 
# ppp =[]
# for i in lll:
#     if i% 2 == 0:
#         ppp.append(i)
# print(ppp)

# def transform(nums):
#     ii = []
#     for i in nums:
#         if i % 2 == 0:
#             ii.append(i*2)
#         else:
#             ii.append(i)
#     return ii
# print(transform([1,2,3,4,5]))

# def e_count(text):
#     ll = []
#     jj = "e"
#     for i in text:
#         if i in jj:
#             ll.append(i)
#     return len(ll)
# print(e_count("hello"))
# print(e_count("hello english"))
# def safe_divide(a,b):
#     try:
#         hh = a /b
    
#     except ZeroDivisionError:
#         return "0で割ることはできません"
#     except ValueError:
#         return "数字を入力してください"
#     else:
#         return hh
# print(safe_divide(4,2))

# def boin(tex):
#     vow ="aiueoAIUEO"
#     la = []
#     for i in tex:
#         if i in vow:
#             la.append(i)
#     return la
# print(boin("Hello Python"))

# def diff(nums):
#     gg = max(nums) - min(nums)
#     return gg
# print(diff([3, 10, 6, 1]))


# def count_boin_con(text):
#     vow ="aiueoAIUEO"
#     ll = []
#     oo =[]
#     for i in text:
#         if i ==" ":
#             continue
#         if i in vow:
#             ll.append(i)
#         else:
#             oo.append(i)
#     return f"母音は{len(ll)} ,子音{len(oo)}"
# print(count_boin_con("Hello Python"))


# jj = []
# for i in range(1,51):
#     if i % 3 == 0:
#         jj.append(i*2)
#     else:
#         jj.append(i)
# print(jj)
# def count_chars(s):
#     hh = {i: s.count(i) for i in s}
#     return hh
# print(count_chars("heloo"))

# try:
#     ll = int(input("数字を入力してください:"))
#     ee = 100/ ll
# except ZeroDivisionError:
#     print("0で割れません")
# except ValueError:
#     print("数字を入力してね")
# else:
#     print(ee)
# def extract_vowels(s):
#     vow = "aiueo"
#     kk = []
#     for i in s:
#         if i in vow:
#             kk.append(i)
#     return kk
# print(extract_vowels("Hello python"))

# class Counter:
#     def __init__(self):
#         self.count =0
#     def increment(self):
#         self.count +=1
#     def get_value(self):
#         return self.count
# c = Counter()
# c.increment()
# c.increment()
# print(c.get_value())  # ここで 2 になるのを目指す

# jj = []
# for i in range(1,31):
#     if i % 2 == 0:
#         jj.append(i)
# print(jj)
# mm = {i:"banana".count(i) for i in "banana"}
# print(mm)
# hh = int(input("数字をにゅうりょくしてください:"))
# if hh % 2 == 0:
#     print("正数です")
# else:
#     print("負の数です")
# jjj=[1,2,3,4,5] 
# ggg =0
# for i in jjj:
#     ggg+=i
# print(ggg)
# vow = "aiueo"
# kk =[]
# for i in "hello python":
#     if i in vow:
#         kk.append(i)
# print(kk)

# for i in range(1,11):
#     print(i)

# jj = 9
# if jj % 2  == 0:
#     print("偶数")
# else:
#     print("奇数")

# nums = [1, 2, 3, 4, 5, 6]
# hh = []
# for i in nums:
#     if i % 2 == 0:
#         hh.append(i)
# print(hh)

# def count_a(text):
#     kkk = "a"
#     pp = 0
#     for i in text:
#         if i in kkk:
#             pp+=1
#     return pp

# print(count_a("banana"))

# class count:
#     def __init__(self):
#         self.gg = 0
#     def increment(self):
#         self.gg+=1
#     def get_value(self):
#         print(self.gg)

# mmm= count()
# mmm.increment()
# mmm.increment()
# mmm.get_value()

# jj = []
# for i in range(1,21):
#     if i % 3 == 0:
#         jj.append("A")
#     else:
#         jj.append(i)
# print(jj)

# text = "Hello123Python!"
# aaa = []
# bbb = []
# iii = "1234567890!"
# text1 = text.lower()
# for i in text1:
    
#     if i in iii:
#         aaa.append(i)
#     else:
#         bbb.append(i)
# print(bbb)

# mm = [12,45,34,90]
# print()
# print()

# def min_max(mm):
#     aa = max(mm)
#     bb = min(mm)
#     cc =aa-bb
#     return aa,bb,cc
# print(min_max([12,45,34,90]))

