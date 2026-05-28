import grade_core

STUDENTS = {
    "张三": {"数学": 90, "英语": 85, "编程": 92},
    "李四": {"数学": 78, "英语": 88, "编程": 76},
    "王五": {"数学": 95, "英语": 91, "编程": 89},
}

def show_menu():
    print('1.查看排名')
    print('2.搜索学生')
    print('3.不及格名单')
    print('4.退出')

def show_ranking(scores):
    ranked = []
    for name,subjects in scores.items():
        avg = sum(subjects.values())/len(subjects)
        ranked.append((name,avg))
    ranked.sort(key=lambda x :  x[1],reverse=True)
    for i,(name,avg) in enumerate(ranked,1):
        print(f"  第{i}名：{name}，平均分 {avg:.1f}")

def main():
    scores = grade_core.add_score(STUDENTS,'','',0)

    while True:
        show_menu()
        choice = input('please give me your choose')

        if choice == '1':
            show_ranking(scores)

        elif choice == '2':
            keyword = input('please give keyword')
            result = grade_core.search_student(scores,keyword)
            if result:
                for name in result:
                    avg = grade_core.get_average(scores,name)
                    print(f"  {name}，平均分 {avg:.1f}")
            else:
                print('未匹配到学生')

        elif choice == '3':
            failing = grade_core.find_failing(scores)
            if failing:
                print("  不及格学生：", ", ".join(failing))
            else:
                print("  全部及格！")

        elif choice == '4':
            print('bye')
            break
        else:
            print('选择错误请重新选择')

if __name__ == '__main__':
    main()