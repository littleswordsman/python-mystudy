# Day 2 学习笔记

> 日期：2026-05-13
> 教材：《Python编程从入门到实践》第 3 章（列表简介）

---

## 一、复习：运算与类型

### 运算符回顾

```python
17 % 5      # 取余 → 2 (int)
2 ** 10     # 幂运算 → 1024 (int)
15 / 4      # 浮点除法 → 3.75 (float)
15 // 4     # 整除 → 3 (int)
5 + 3.0     # 混合运算自动提升为 float → 8.0
```

⚠️ **牢记**：`//` 结果永远是 int，`/` 结果永远是 float。

### 浮点数精度问题

```python
print(0.1 + 0.2)        # 0.30000000000000004，不是精确的 0.3！
```

原因：二进制无法精确表示某些十进制小数（类似十进制无法精确表示 1/3）。

### round() 用法

```python
a = 0.1 + 0.2
round(a, 2)             # → 0.3  保留两位小数
```

⚠️ `round()` 是内置函数，不是 float 对象的方法 —— 写作 `round(a, 2)` 而不是 `a.round()`。

### bool() 转换规则

```python
bool(0)      # False    — 零值
bool(42)     # True     — 非零
bool("")     # False    — 空字符串
bool(" ")    # True     — 非空（空格也算字符）
bool(None)   # False    — None 是假值
```

---

## 二、字符串索引

```python
s = "Hello, Python!"
s[0]         # 'H'  — 第一个字符
s[2:6]       # 'llo,' — 切片 [2:6)，不包含索引 6
```

---

## 三、秒数换算小工具

```python
total = int(input("请输入秒数： "))
hour = total // 3600
remaining = total % 3600
minute = remaining // 60
second = remaining % 60
print(f"{total} 秒 = {hour} 小时 {minute} 分 {second} 秒")
```

⚠️ 变量名不要叫 `input`，否则会覆盖内置函数 `input()`。

---

## 四、列表 (List) —— 今日核心

### 4.1 创建与访问

```python
names = ['cat', 'dog', 'pig', 'bird']
names[0]        # 'cat'  — 索引从 0 开始
names[-1]       # 'bird' — 负数索引倒着数
```

### 4.2 修改元素

```python
names[0] = 'monkey'    # 直接赋值替换
```

列表是可变的（mutable），与字符串的不可变性形成对比。

### 4.3 添加元素

| 方法 | 用途 | 示例 |
|------|------|------|
| `append(x)` | 在末尾追加 | `names.append('pig')` |
| `insert(i, x)` | 在索引 i 处插入 | `names.insert(0, 'fish')` |

### 4.4 删除元素

| 方法 | 用途 | 示例 |
|------|------|------|
| `del lst[i]` | 按索引删除 | `del names[0]` |
| `pop()` | 弹出末尾元素（可接收返回值） | `names.pop()` |
| `pop(i)` | 弹出索引 i 的元素 | `names.pop(2)` |
| `remove(x)` | 按值删除（只删第一个匹配项） | `names.remove('cat')` |

### 4.5 排序

| 方法/函数 | 效果 | 是否改变原列表 |
|-----------|------|---------------|
| `lst.sort()` | 永久升序排序 | ✅ 改变 |
| `lst.sort(reverse=True)` | 永久降序排序 | ✅ 改变 |
| `sorted(lst)` | 临时升序排序 | ❌ 不改变 |
| `sorted(lst, reverse=True)` | 临时降序排序 | ❌ 不改变 |
| `lst.reverse()` | 反转列表顺序（不是排序！） | ✅ 改变 |

⚠️ **`sort()` vs `sorted()`**：
- `sort()` 是列表方法，直接修改原列表，返回 `None`
- `sorted()` 是内置函数，返回新列表，原列表不变

⚠️ **`reverse()` 不是排序**：它只是把元素顺序反转，不比较大小。

### 4.6 列表长度

```python
len(honored_guest)    # → 4
```

### 4.7 f-string 配合列表

```python
print(f"{names[0]},hello")    # → cat,hello
```

---

## 五、综合练习：地点列表

```python
place = ['ch', 'hl', 'jp', 'ko', 'am']

print(place)                          # 原始顺序
print(sorted(place))                  # 临时升序
print(place)                          # 确认原列表不变
print(sorted(place, reverse=True))    # 临时降序
print(place)                          # 确认原列表不变

place.reverse()                       # 反转
print(place)
place.reverse()                       # 再反转回来
print(place)

place.sort()                          # 永久升序
print(place)
place.sort(reverse=True)              # 永久降序
print(place)
```

---

## 六、今日易错点

| 易错点 | 正确做法 |
|--------|---------|
| `a.round()` 写法不存在 | 用 `round(a, 2)` |
| 变量名叫 `input` 会覆盖内置函数 | 改用 `total`、`user_input` 等 |
| `sort()` 和 `sorted()` 混淆 | sort() = 方法，永久；sorted() = 函数，临时 |
| `reverse()` 不等于降序排序 | reverse() 只反转顺序，不比较大小 |
| Jupyter cell 执行顺序跳跃 | 注意执行计数，按顺序从上到下运行 |

---

*笔记根据 day2.ipynb 实际练习内容整理*
