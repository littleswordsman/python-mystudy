# Day 5 笔记：字典与嵌套数据

> 日期：2026-05-22  
> 教材：《Python编程从入门到实践》第 6 章

---

## 1. 字典基本操作

### 1.1 创建字典

```python
# 空字典
d = {}
d = dict()

# 带初始值的字典
alien = {'color': 'green', 'point': 5}
```

⚠️ 注意：多个键值对放在**同一对花括号**里，用逗号分隔：
```python
# ✅ 正确：一个字典，两个键值对
contacts = {"张三": "138xxxx", "李四": "139xxxx"}

# ❌ 错误：会变成两个字典组成的元组
contacts = {"张三": "138xxxx"}, {"李四": "139xxxx"}
```

### 1.2 访问值

| 方式 | 语法 | key 不存在时 |
|------|------|-------------|
| 直接访问 | `d[key]` | **KeyError 崩溃** |
| 安全访问 | `d.get(key)` | 返回 `None` |
| 带默认值 | `d.get(key, default)` | 返回 `default` |

```python
book = {"title": "Python入门", "price": 59.9}
book["price"]         # 59.9
book.get("price")     # 59.9
book.get("author")    # None（不报错）
book["author"]        # KeyError!
```

### 1.3 添加 / 修改

语法一样，都是 `d[key] = value`：key 不存在则添加，存在则覆盖。

```python
alien['x_position'] = 0     # 添加新键值对
alien['color'] = 'yellow'   # 修改已有键的值
```

### 1.4 删除

```python
del alien['point']          # 方式一：del
alien.pop('point')          # 方式二：pop（同时返回被删除的值）
```

### 1.5 判断 key 是否存在

```python
if 'color' in alien:        # 只判断 key，不判断 value
    print(alien['color'])
```

---

## 2. 遍历字典

### 2.1 遍历键值对 `.items()`

```python
for key, value in d.items():
    print(f'{key}: {value}')
```

### 2.2 只遍历键 `.keys()`

```python
for name in favorite_languages.keys():
    print(name.title())
```

`.keys()` 可以省略，`for name in d:` 默认也是遍历键。但显式写出更清晰。

### 2.3 只遍历值 `.values()`

```python
for language in favorite_languages.values():
    print(language)
```

### 2.4 排序遍历

```python
for name in sorted(favorite_languages.keys()):
    print(name.title())
```

### 2.5 去重

```python
for language in set(favorite_languages.values()):
    print(language)
```

---

## 3. 字典做计数器（重要模式）

```python
counts = {}
for word in words:
    if word in counts:
        counts[word] += 1   # 出现过，次数 +1
    else:
        counts[word] = 1    # 第一次出现，初始化为 1
```

---

## 4. 嵌套结构

### 4.1 列表里放字典

```python
aliens = []
for i in range(30):
    new_alien = {'color': 'green', 'point': 5, 'speed': 'slow'}
    aliens.append(new_alien)

for alien in aliens[:3]:    # 修改前 3 个
    alien['color'] = 'yellow'
```

### 4.2 字典里放列表

```python
pizza = {
    'crust': 'thick',
    'toppings': ['mushrooms', 'extra cheese'],
}
```

### 4.3 字典里放字典

```python
contacts = {
    "张三": {"phone": "123", "email": "a@b.com"},
    "李四": {"phone": "456", "email": "c@d.com"},
}
```

---

## 5. 常见错误与纠正

| 错误 | 原因 | 纠正 |
|------|------|------|
| `append(85, 92, 78)` | append 只能加一个 | 改用 `extend([85, 92, 78])` |
| 入库 `stock[name] = number` | 覆盖了原库存 | 累加：`stock[name] = stock.get(name, 0) + n` |
| `input()` 后直接做运算 | input 返回字符串 | 用 `int()` 或 `float()` 转换 |
| 变量名拼错 `conut` | Python 不报错，静默出错 | 写完后检查变量名 |
| 字典初始多余逗号变元组 | `{a:b},{c:d}` → 元组 | 写在同一对 `{}` 里 |

---

## 6. 练习总结

- 第一轮（5 道）：字典基本操作、遍历统计、计数器、嵌套结构、通讯录
- 第二轮（4 道）：get() 安全访问、投票计数器、成绩查询嵌套、库存管理
- 正确率：后两轮明显提升，计数器模式、菜单循环、get() 安全访问已掌握
- 需加强：入库累加模式、input() 后 int() 转换的肌肉记忆
