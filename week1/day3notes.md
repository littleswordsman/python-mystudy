# Day 3 学习笔记

> 日期：2026-05-14
> 教材：《Python编程从入门到实践》第 4 章（操作列表）

---

## 一、for 循环遍历列表

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(magician)
```

- `for` 后面跟的变量名（`magician`）是临时变量，每次循环取列表中的一个元素
- 循环体必须缩进（4 空格），Python 靠缩进识别代码块

### 循环内操作

```python
for magician in magicians:
    print('hello, ' + magician.title() + "\n")

print("thank you, everyone")  # 这个在循环外，只打印一次
```

### 循环结束后继续使用临时变量

```python
for magician in magicians:
    print('hello, ' + magician.title() + "\n")

print("thank you, " + magician.title())  # magician 此时是循环最后一个值 'carolina'
```

---

## 二、缩进错误（IndentationError）

### 忘记缩进

```python
for magician in magicians:
print('hello, ' + magician.title())   # ❌ IndentationError
```

Python 要求 `for` 后的语句块必须缩进。

### 不必要的缩进

```python
message = "hello, world"
    print(message)   # ❌ IndentationError: unexpected indent
```

没有冒号的代码块不需要缩进。

---

## 三、range() 函数

```python
for i in range(1, 5):   # 输出 1, 2, 3, 4（不包含 5）
    print(i)
```

⚠️ `range(start, stop)` — **包含 start，不包含 stop**。

### list(range()) 创建数字列表

```python
numbers = list(range(1, 10))     # → [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

---

## 四、用循环生成列表（平方数）

### ❌ 常见错误：变量名覆盖

```python
squares = []
for value in range(1, 11):
    squares = value ** 2           # 把列表 squares 覆盖成了整数！
    squares.append(squares)        # AttributeError: 'int' object has no attribute 'append'
```

### ✅ 正确写法

```python
squares = []
for value in range(1, 11):
    square = value ** 2            # 用不同的变量名
    squares.append(square)
print(squares)                     # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

### ✅ 更简洁的写法

```python
squares = []
for value in range(1, 11):
    squares.append(value ** 2)     # 直接 append 计算结果
```

---

## 五、数字列表统计

```python
digits = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
min(digits)      # 1
max(digits)      # 10
sum(digits)      # 55
```

---

## 六、列表切片

```python
magicians = ['alice', 'david', 'carolina', 'jack', 'tom']

magicians[0:3]     # ['alice', 'david', 'carolina']  — 索引 0~2
magicians[1:4]     # ['david', 'carolina', 'jack']    — 索引 1~3
magicians[-3:]     # ['carolina', 'jack', 'tom']      — 最后 3 个
```

⚠️ 切片 `[start:stop]` — 包含 start，不包含 stop，和 `range()` 规则一致。

### 遍历切片

```python
for value in magicians[1:4]:
    print('The first three magician is : ' + value)
```

---

## 七、元组（Tuple）

```python
dimensions = (200, 50)
for a in dimensions:
    print(a)
```

### 元组不可变

```python
food_cn = ('fish', 'miaobao', 'milk', 'miantiao', 'beef')
food_cn[0] = 'pig'  # ❌ TypeError: 'tuple' object does not support item assignment
```

- 元组用 `()` 定义，列表用 `[]` 定义
- **不可修改**：不能修改、添加、删除元素
- **可以重新赋值**：`food_cn = ('pig', 'miaobao', ...)` 是允许的（变量指向新元组）

---

## 八、今日练习题反馈

| 题号 | 知识点 | 结果 |
|------|--------|------|
| 1 | 字符串 title() + for 循环 | ✅ |
| 2 | range(3,20,3) + max + sum | ✅ |
| 3 | 切片 [0:3] / [2:5] / [-2:] | ✅ |
| 4 | 条件判断 if/elif/else | ⏭ 明天学 |
| 5 | 元组遍历 + 不可变性 + 重新赋值 | ✅ |

---

## 九、今日易错点

| 易错点 | 正确做法 |
|--------|---------|
| `for` 后忘记缩进 | for 的循环体必须缩进 4 空格 |
| 不该缩进的地方缩进了 | 没有冒号的行不要缩进 |
| `range(1,5)` 以为包含 5 | range 是前闭后开 `[start, stop)` |
| 循环内变量名覆盖了列表名 | 用不同的变量名，如 `square` vs `squares` |
| 试图修改元组元素 | 元组不可变，只能整体重新赋值 |

---

*笔记根据 day3.ipynb 实际练习内容整理*
