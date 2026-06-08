import copy
from models import STUDENTS
import services

# 原代码在此重复定义了 STUDENTS，已删除（统一从 models 导入）
# 原代码有 import grade_core，已删除（项目外依赖）


def show_menu():
    print('1.添加学生')
    print('2.添加成绩')
    print('3.查看某学生所有成绩')
    print('4.计算某学生平均分')
    print('5.找最高分学生')
    print('6.找最低分学生')
    print('7.按平均分排序展示（排名）')
    print('8.查询不及格学生')
    print('9.查询某学生最高分和最低分')
    print('10.计算班级总平均分')
    print('11.按姓名搜索学生')
    print('12.导出成绩报告')
    print('13.退出')


def main():
    # 原代码: students = grade_core.add_score(STUDENTS,'','',0)
    # 问题：依赖外部 grade_core 模块，且用空参数初始化无意义
    # 修正：直接深拷贝 STUDENTS 作为运行时数据
    students = copy.deepcopy(STUDENTS)

    while True:
        show_menu()
        choice = input('请输入选项: ')

        if choice == '1':
            name = input('请输入学生姓名: ')
            result = services.add_student(students, name)
            if result is None:
                print('该学生已存在')
            else:
                students = result
                print(f'学生 {name} 添加成功')

        elif choice == '2':
            name = input('请输入学生姓名: ')
            subject = input('请输入科目: ')
            # 原代码 score = input(...) 未转 int，后面计算会出错
            score = int(input('请输入成绩: '))
            result = services.add_score(students, name, subject, score)
            if result is None:
                print('学生不存在，请先添加学生')
            else:
                students = result
                print(f'{name} 的 {subject} 成绩 {score} 已添加')

        elif choice == '3':
            name = input('请输入学生姓名: ')
            result = services.check_score(students, name)
            # 原代码未 print 返回值，用户看不到结果
            if result is not None:
                print(f'{name} 的成绩：{result}')
            else:
                print('学生不存在')

        elif choice == '4':
            name = input('请输入学生姓名: ')
            result = services.get_average(students, name)
            if result is not None:
                print(f'{name} 的平均分：{result:.1f}')
            else:
                print('学生不存在')

        elif choice == '5':
            subject = input('请输入科目: ')
            result = services.max_subject_score(students, subject)
            if result is not None:
                print(f'{subject} 最高分学生：{result}')
            else:
                print(f'没有 {subject} 的成绩记录')

        elif choice == '6':
            subject = input('请输入科目: ')
            result = services.min_subject_score(students, subject)
            if result is not None:
                print(f'{subject} 最低分学生：{result}')
            else:
                print(f'没有 {subject} 的成绩记录')

        elif choice == '7':
            services.rank_by_avg(students)

        elif choice == '8':
            subject = input('请输入科目: ')
            result = services.find_failing(students, subject, pass_line=60)
            if result:
                print(f'{subject} 不及格学生：{", ".join(result)}')
            else:
                print(f'{subject} 全部及格！')

        elif choice == '9':
            name = input('请输入学生姓名: ')
            max_sub, min_sub = services.check_maxandmin_subject(students, name)
            if max_sub is not None:
                print(f'{name} 最高分：{max_sub[0]} {max_sub[1]}分')
                print(f'{name} 最低分：{min_sub[0]} {min_sub[1]}分')
            else:
                print('学生不存在')

        elif choice == '10':
            result = services.total_avg(students)
            print(f'班级总平均分：{result:.1f}')

        elif choice == '11':
            keyword = input('请输入搜索关键词: ')
            result = services.search_student(students, keyword)
            if result:
                print(f'匹配的学生：{", ".join(result)}')
            else:
                print('未找到匹配的学生')

        elif choice == '12':
            services.report(students)

        elif choice == '13':
            print('退出')
            break

        else:
            print('输入错误，请重新选择')


if __name__ == '__main__':
    main()
