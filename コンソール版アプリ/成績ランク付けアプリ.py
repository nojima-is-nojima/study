score = [80, 55, 90, 100, 67, 42]


def average(num):
    return sum(num) / len(num)


def rank(test):
    res = []
    for i in test:
        if i >= 80:
            res.append("A")
        elif i >= 60:
            res.append("B")
        else:
            res.append("C")
    return res


print("平均:", average(score), "ランク:", rank(score))
