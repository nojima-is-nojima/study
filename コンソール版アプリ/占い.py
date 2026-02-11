import random
import datetime
import os

fortunes = ["大吉", "中吉", "小吉", "吉", "末吉", "凶", "大凶"]
items = ["スマホ", "ハンカチ", "鉛筆", "イヤホン", "時計", "ノート", "パソコン"]
color = ["赤", "青", "緑", "黄色", "紫", "オレンジ", "水色"]

today = datetime.date.today()
random.seed(today.toordinal())
result = random.choice(fortunes)
lucky_item = random.choice(items)
lucky_color = random.choice(color)
message = f"今日は{today}:運勢は{result},ラッキーアイテムは{lucky_item},ラッキーカラーは{lucky_color}"
print(message)

filename = "/Users/nojimayuusei/Desktop/名称未設定フォルダ/fortune_log.txt"
lines = []
if os.path.exists(filename):
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

lines = [line for line in lines if not line.startswith(f"今日は{today}:")]
lines.append(message + "\n")

with open(filename, "w", encoding="utf-8") as f:
    f.writelines(lines)
