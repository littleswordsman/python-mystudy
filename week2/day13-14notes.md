# Day 13-14：学生成绩管理系统 v2 + 第 2 周复盘

> 日期：2026-05-28 ~ 2026-05-29
> 状态：✅ 完成（题4 完整系统整合完成，cli.py 的 print/交互细节明天精修）

---

## Day 13：综合练习回顾

Day 13 原计划是写 ≥300 行的多文件项目，实际通过 3 道综合练习来覆盖薄弱点。

### 练习覆盖的知识点

| 知识点 | 题1 | 题2 | 题3 |
|--------|:--:|:--:|:--:|
| 字符串 split/join | ✅ | | |
| 字典嵌套构建 | ✅ | ✅ | |
| 字典遍历 .items() | ✅ | ✅ | ✅ |
| sorted(key=lambda) | ✅ | | ✅ |
| copy.deepcopy（副作用） | | ✅ | |
| return vs print | | ✅ | |
| import 自定义模块 | | | ✅ |
| __name__ == '__main__' | | | ✅ |
| 函数分层拆分 | | | ✅ |
| while 菜单循环 | | | ✅ |

---

## ⚠️ 本次新暴露的问题

### 1. 混淆数据类型（最严重的新问题）

```python
# ❌ 成绩是数字 90，不是列表，不能 append
new_scores[name][subject].append(grade)

# ✅ 直接赋值
new_scores[name][subject] = grade
```

**教训**：动手前先问自己——这个变量的值是什么类型？数字还是列表？字典还是字符串？

### 2. `sum()` 不能对单个数字使用

```python
for subject, score in score_list.items():   # score 是 90（数字）
    avg = sum(score) / len(score)           # ❌ sum(90) 报错
```

正确做法：用 `.values()` 直接拿所有分数。

### 3. `input()` 覆盖函数参数（老问题复发）

```python
def search_student(scores, keyword):
    keyword = input('please give key')   # ❌ 覆盖了调用者传入的参数
```

函数参数是调用者给你的，不要在函数里再用 `input()` 覆盖它。

### 4. 函数调用缺参数

```python
def main(scores):        # 需要一个参数
    ...

main()                   # ❌ 没传参数 → TypeError
```

---

## 🔁 持续出现的顽固问题

| 问题 | 出现次数 | 当前状态 |
|------|:------:|------|
| 字典遍历忘记 `.items()` | 第 3+ 次 | 🔴 顽固，需形成肌肉记忆 |
| `print()` 代替 `return` | 第 3+ 次 | 🔴 顽固 |
| `sorted(key=...)` 写字符串 | 第 3 次 | 🟡 需巩固 |
| 字典用数字索引 | 第 3 次 | 🟡 需巩固 |

---

## Day 14：第 2 周复盘

### 第 2 周学到了什么

| 天数 | 内容 | 掌握度 |
|------|------|:--:|
| Day 8-9 | 函数基础 + 进阶（参数、返回值、默认参数） | 🟡 |
| Day 10 | 字符串深入（split/join/strip/replace/find） | 🟡 |
| Day 11 | 列表字典综合（嵌套、sorted key、聚合） | 🟡 |
| Day 12 | 模块与包（import、__name__、random/math/datetime） | 🟡 |

### 最难理解的概念

1. **字符串不可变性** — 所有字符串方法返回新字符串，必须赋值
2. **函数副作用** — Python 传参传引用，修改参数会影响外部
3. **sorted key 必须是函数** — `key=lambda x: ...`，不是字符串

### 项目的亮点

- 成功完成了模块拆分（grade_core.py + grade_cli.py）
- 理解了数据层 / 交互层的职责分离
- 掌握了 `copy.deepcopy` 避免副作用

### 下个方向

- ✅ 题 4 已完成（4 文件架构：models / services / cli / main）
- 进入第 3 周：文件读写 + 异常处理 + 面向对象

---

## 题 4：完整学生成绩管理系统 v2（2026-05-29 完成）

### 项目架构（4 文件）

| 文件 | 职责 | 函数数 |
|------|------|:--:|
| `models.py` | 初始数据定义 | 0 |
| `services.py` | 核心业务逻辑（增删改查/统计），不写 input/print | 13 |
| `cli.py` | 菜单 + 用户交互（input/print），调用 services | 2 |
| `main.py` | 程序入口 | 0 |

### services.py 函数清单

| 函数 | 功能 | 状态 |
|------|------|:--:|
| `add_student` | 添加学生（deepcopy，返回新数据） | ✅ |
| `add_score` | 添加成绩（deepcopy，返回新数据） | ✅ |
| `check_score` | 查看某学生所有成绩 | ✅ |
| `get_average` | 计算某学生平均分 | ✅ |
| `max_subject_score` | 找某学科最高分学生 | ✅ |
| `min_subject_score` | 找某学科最低分学生 | ✅ |
| `search_student` | 按姓名模糊搜索 | ✅ |
| `check_maxandmin_subject` | 某学生最高/最低分科目 | ✅ |
| `rank_by_avg` | 按平均分排名打印 | ✅ |
| `find_failing` | 查询不及格学生 | ✅ |
| `total_avg` | 班级总平均分 | ✅ |
| `report` | 打印成绩报告 | ✅ |

### 题4 发现的新问题

| 问题 | 说明 |
|------|------|
| f-string 变量写死 `f"第{1}名"` | 字面量 {1} 不是变量 i，所有排名显示"第1名" |
| `subjects.value()` 少 s | 应为 `subjects.values()`，AttributeError |
| `import grade_core` 依赖外部模块 | 新项目不应依赖旧文件，已改为 deepcopy |
| `input()` 返回值未转 int | `score = input(...)` 应加 `int()` |
| 函数返回值未 print | cli.py 中多处调了 return 函数但没打印结果 |

---

## ⏳ 待完成

- [x] 题 4：完整学生成绩管理系统
- [ ] GitHub 发布流程（创建仓库、推送代码、打 tag week02）
- [ ] 第 2 周复盘 markdown（review.md）

---

## 📝 今日关键代码片段

### parse_scores — 文本解析

```python
def parse_scores(text):
    scores = {}
    for line in text.strip().split('\n'):
        parts = line.split()
        name = parts[0]
        scores[name] = {}
        for item in parts[1:]:
            subject, score_str = item.split(':')
            scores[name][subject] = int(score_str)
    return scores
```

### add_score — 不修改原始数据

```python
import copy

def add_score(scores, name, subject, grade):
    new_scores = copy.deepcopy(scores)
    if name not in new_scores:
        new_scores[name] = {}
    new_scores[name][subject] = grade   # 直接赋值，不是 append
    return new_scores
```

### show_ranking — 排名打印

```python
def show_ranking(scores):
    ranked = []
    for name, subjects in scores.items():
        avg = sum(subjects.values()) / len(subjects)
        ranked.append((name, avg))
    ranked.sort(key=lambda x: x[1], reverse=True)
    for i, (name, avg) in enumerate(ranked, 1):
        print(f"  第{i}名：{name}，平均分 {avg:.1f}")
```
