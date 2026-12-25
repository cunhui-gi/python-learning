import random

secret=random.randint(1,100)
count=0

while True:
    guess=int(input("我心里想了一个1到100的数字，你猜是多少？"))
    count+=1
    if guess==secret:
        print("猜对了！你一共猜了",count,"次。")
        break
    elif guess>secret:
        print("太大了，再小一点。")
    else:
        print("太小了，再大一点。")