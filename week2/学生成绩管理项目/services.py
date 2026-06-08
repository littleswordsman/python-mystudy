import copy

# ========== 数据操作 ==========

def add_student(students, name):
    """添加学生，返回新数据。学生已存在返回 None"""
    if name in students:
        return None
    new_students = copy.deepcopy(students)
    new_students[name] = {}
    return new_students


def add_score(students, name, subject, grade):
    """添加一门成绩，返回新数据。学生不存在返回 None"""
    # 原代码 if/else 两分支做同样的事，合并即可：
    # if name not in new_scores:
    #     new_scores[name] = {}
    #     new_scores[name][subject] = grade
    # else:
    #     new_scores[name][subject] = grade
    if name not in students:
        return None
    new_scores = copy.deepcopy(students)
    if name not in new_scores:
        new_scores[name] = {}
    new_scores[name][subject] = grade
    return new_scores


# ========== 查询 ==========

def check_score(students, name):
    """返回某学生所有成绩，学生不存在返回 None"""
    # 原代码 name 不在时 result 未定义导致 UnboundLocalError，已修正
    # if name in students:
    #     result = students[name]
    # else:
    #     print('没有该学生请先添加学生')
    # return result
    if name in students:
        return students[name]
    return None


def get_average(students, name):
    """返回某学生平均分，学生不存在返回 None"""
    if name not in students:
        return None
    subjects = students[name]
    return sum(subjects.values()) / len(subjects)


def max_subject_score(students, subject):
    """查找某学科最高分的学生姓名"""
    # 原代码缺少 if subject in students[name] 保护，
    # 如果某学生没选该科目会 KeyError，已加保护
    max_stu = None
    max_score = -1
    for name in students:
        if subject in students[name]:
            score = students[name][subject]
            if score > max_score:
                max_stu = name
                max_score = score
    return max_stu


def min_subject_score(students, subject):
    """查找某学科最低分的学生姓名"""
    # 原代码缺少 if subject in students[name] 保护，同上
    min_stu = None
    min_score = 999
    for name in students:
        if subject in students[name]:
            score = students[name][subject]
            if score < min_score:
                min_stu = name
                min_score = score
    return min_stu


def search_student(students, keyword):
    """按姓名模糊搜索，返回匹配的学生列表"""
    result = []
    for name in students:
        if keyword.lower() in name.lower():
            result.append(name)
    return result


def check_maxandmin_subject(students, name):
    """返回某学生的 (最高分科目, 最低分科目)，学生不存在返回 (None, None)"""
    # 原代码 if name not in 后又 if name in，冗余但功能正确，简化如下
    # if name not in students:
    #     return None, None
    # if name in students:
    #     ...
    if name not in students:
        return None, None
    subjects = students[name]
    max_sub = max(subjects.items(), key=lambda x: x[1])
    min_sub = min(subjects.items(), key=lambda x: x[1])
    return max_sub, min_sub


# ========== 统计 ==========

def rank_by_avg(students):
    """按平均分降序打印排名"""
    avg_list = []
    for name, subjects in students.items():
        avg = sum(subjects.values()) / len(subjects)
        avg_list.append((name, avg))
    avg_list.sort(key=lambda x: x[1], reverse=True)

    # 原代码 f"第{1}名" 写死了 1，所有排名都显示"第1名"，改为 {i}
    for i, (name, avg) in enumerate(avg_list, 1):
        print(f"第{i}名：{name}，平均分 {avg:.1f}")


def find_failing(students, subject, pass_line=60):
    """查找某学科不及格学生名单"""
    failing = []
    for name, subjects in students.items():
        score = subjects.get(subject)
        if score is not None and score < pass_line:
            failing.append(name)
    return failing


def total_avg(students):
    """计算班级总平均分"""
    # 原代码 subjects.value() 少了 s → AttributeError，改为 values()
    # 原代码: name_avg.append(sum(subjects.value())/len(subjects))
    all_avgs = []
    for name, subjects in students.items():
        avg = sum(subjects.values()) / len(subjects)
        all_avgs.append(avg)
    return sum(all_avgs) / len(all_avgs)


def report(students):
    """打印成绩报告"""
    print(students)
