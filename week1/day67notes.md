# Day 6-7 笔记：第 1 周综合回顾 + 复盘

> 日期：2026-05-22
> 方式：6 道综合练习题覆盖第 1 周全知识点

---

## 1. break vs continue（题 R1）

```python
# continue：跳过本次循环剩余代码，继续下一轮
for i in range(1, 6):
    if i == 3:
        continue      # i=3 时跳过 print，但 4、5 照常执行
    print(i, end=" ")
# 输出：1 2 4 5

# break：直接跳出整个循环
for i in range(1, 6):
    if i == 3:
        break         # i=3 时直接终止循环
    print(i, end=" ")
# 输出：1 2
```

⚠️ 初答错误：以为 continue 输出 `3`。记牢：**continue = 跳过本次，下一轮继续；break = 直接走人。**

---

## 2. 元组不可变性（题 R2）

```python
t = (1, 2, 3, 4, 5)
t[0]       # ✅ 读操作，正常
t[0] = 10  # ❌ 元组不可修改，TypeError
t[1:4]     # ✅ 切片，正常
t.append(6) # ❌ 元组没有 append 方法
t = (10, 20, 30)  # ✅ 变量重新赋值，不是修改元组本身
a, b, c, d, e = t  # ✅ 解包（如果元素数量匹配）
```

核心：元组不可变指的是不能修改已有元组的元素，但变量名可以重新绑定到新元组。

---

## 3. 字符串方法（题 R3）

```python
name = input('your name: ')
print(name.strip().lower().title())

# "  jOhN sMiTh  " → "John Smith"
```

方法链：`strip()` 去空格 → `lower()` 全小写 → `title()` 首字母大写。

---

## 4. 字典做计数器（题 R4）

```python
# 方式一：in 判断（已掌握）
count = {}
for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1
return count

# 方式二：get() 安全获取（更简洁）
count = {}
for word in words:
    count[word] = count.get(word, 0) + 1
return count
```

⚠️ 注意：函数应 `return` 结果给调用者，而不是内部 `print()`。另外参数不要被 `input()` 覆盖。

---

## 5. while 循环 + break + while-else（题 R5）

```python
answer = 42
n = 0                          # 一定要初始化！

while n < 5:
    number = int(input('请输入：'))
    if number > answer:
        print('大了')
    elif number < answer:
        print('小了')
    else:
        print(f'猜中了，一共{n + 1}次')  # +1 是因为本轮还没加
        break
    n = n + 1                   # 循环末尾统一 +1
else:
    print(f'5次都没猜中，答案是{answer}')  # while-else：没被 break 才执行
```

⚠️ 关键坑点：
- `n` 必须初始化（`n = 0`）
- 猜中时打印 `n + 1`（不是 `n`）
- 失败提示用 `while-else`，不是手动 `else` 分支
- `n = n + 1` 放在循环末尾统一处理

---

## 6. 嵌套结构遍历 + 条件统计（题 R6）

```python
students = [
    {"name": "张三", "scores": [85, 90, 78]},
    {"name": "李四", "scores": [92, 88, 95]},
    {"name": "王五", "scores": [70, 65, 72]},
    {"name": "赵六", "scores": [88, 93, 85]},
]

# 1. 计算并存储平均分
for student in students:
    avg = sum(student['scores']) / len(student['scores'])
    student['average'] = round(avg, 1)
    print(f"{student['name']}的平均分是{avg:.1f}")

# 2. 统计 >= 85 的人数（print 放循环外！）
count = 0
for student in students:
    if student['average'] >= 85:
        count += 1
print(f"平均分≥85的人数：{count}")

# 3. 找最高分（print 放循环外！）
best = students[0]
for student in students:
    if student['average'] > best['average']:
        best = student
print(f"最高分：{best['name']}，{best['average']}分")
```

⚠️ 关键：统计结果的 `print()` 必须放在循环**外面**，否则每次迭代都打印中间值。

---

## 第 1 周知识地图

```
变量 → 类型（str/int/float/bool）
  ├─ 输入输出：input() / print() / f-string
  ├─ 运算符：+ - * / // % **，== != > <，and or not
  ├─ 条件分支：if / elif / else（缩进 4 空格）
  ├─ 循环
  │   ├─ for 循环：遍历列表/字典/range()
  │   ├─ while 循环：需要明确退出条件
  │   ├─ break：跳出循环
  │   └─ continue：跳过本轮，继续下一轮
  ├─ 列表：[]
  │   ├─ 增：append / insert / extend
  │   ├─ 删：pop / remove / del
  │   ├─ 查：索引 [0] [-1]、切片 [start:stop:step]
  │   └─ 遍历：for item in lst  / enumerate
  ├─ 元组：()
  │   └─ 不可变，但变量可重新赋值
  └─ 字典：{}
      ├─ 访问：d[key]（抛错） / d.get(key)（安全）
      ├─ 遍历：.items() / .keys() / .values()
      └─ 嵌套：列表放字典 / 字典放列表 / 字典放字典
```

---

## 今日收获

- 第 1 周 11 个复盘检查项全部勾选（continue 标记为"需巩固"）
- 薄弱点从 6 个增至 8 个，其中 4 个已标记为"已记住/已纠正"
- 全程变量名拼写无 typo，进步明显
- 下一步：Day 8 函数基础（`def`、参数、`return`）
