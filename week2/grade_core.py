import copy

def add_score(scores,name,subject,grade):
    #  添加一门成绩
    new_scores = copy.deepcopy(scores)
    # new_scores[name][subject].append(grade) # 此处错误，字典不能添加
    if name not in new_scores:
        new_scores[name] = {}
    new_scores[name][subject] = grade
    return new_scores

def get_average(scores, name):
    # if name in scores:
    #     for name,subject in scores:
    #         avg = sum(subject.values())/len(subject)
    #         print(f'{name}的平均分是{avg}')
    # else:
    #     return None
    """返回某学生平均分，学生不存在返回 None"""
    if name not in scores:
        return None
    subjects = scores[name]
    return sum(subjects.values())/len(subjects)

def find_failing(scores,pass_line=60):
    failing = []
    for name,subject in scores.items():   # 注意在字典中去键值对要加items
        avg = sum(subject.values())/len(subject)
        if avg < pass_line:
            failing.append(name)
    return failing

def search_student(scores,keyword):
    result = []
    # keyword = input('please give key') # 参数直接在函数中传递了，怎么还在犯这个错误
    for name in scores:
        if keyword.lower() in name.lower():
            result.append(name)
    return result


if __name__ == '__main__':
    data = {"张三": {"数学": 90}, "李四": {"数学": 45}}
    new_data = add_score(data, "张三", "英语", 85)
    print(data)          # 没变！{"张三": {"数学": 90}, "李四": {"数学": 45}}
    print(new_data)      # {"张三": {"数学": 90, "英语": 85}, "李四": {"数学": 45}}
    print(get_average(data, "张三"))   # 90.0
    print(find_failing(data))          # ["李四"]
    print(search_student(data, "张"))   # ["张三"]