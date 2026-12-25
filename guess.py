secret=7
guess=int(input("我心里想了一个1到10之间的数字，你猜猜看是多少？"))
if guess==secret:
    print("猜对了！你真厉害。")
elif guess>secret:
    print("太大了，再小一点。")
else:
    print("太小了，再大一点。")