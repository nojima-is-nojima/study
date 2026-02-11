import random, datetime
from django.http import HttpResponse
from django.shortcuts import render


def today_fortune(request):
    fortunes = ["大吉", "中吉", "小吉", "吉", "末吉", "凶", "大凶"]
    items = ["スマホ", "ハンカチ", "鉛筆", "イヤホン", "時計", "ノート", "パソコン"]
    colors = ["赤", "青", "緑", "黄色", "紫", "オレンジ", "水色"]
    today = datetime.date.today()
    random.seed(today.toordinal())
    ctx = {
        "today": today,
        "result": random.choice(fortunes),
        "item": random.choice(items),
        "color": random.choice(colors),
    }
    return render(request, "fortune/today.html", ctx)
