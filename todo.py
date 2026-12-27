tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("清单是空的，还没有待办事项。")
    else:
        print("你的待办清单：")
        for i, task in enumerate(tasks, 1):
            print(i, ".", task)

while True:
    print("1. 添加事项 2. 查看清单 3. 退出")
    choice = input("请选择（输入数字）：")

    if choice == "1":
        task = input("要做什么事？")
        tasks.append(task)
        print("已添加。")
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        print("再见！")
        break
    else:
        print("请输入 1、2 或 3。")