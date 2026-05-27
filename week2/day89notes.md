# Day 8-9：函数基础 + 函数进阶 练习笔记

> 日期：2026-05-26
> 覆盖：Day 8（函数基础）+ Day 9（函数进阶）
> 形式：4 道综合编程练习

---

## 一、核心知识点回顾

### 1. 函数定义与调用

```python
def 函数名(参数1, 参数2):
    """文档字符串"""
    # 函数体
    return 结果
```

### 2. return vs print —— 关键区分

|                  | return                              | print                      |
|------------------|-------------------------------------|----------------------------|
| 作用             | 把值交还给调用者                     | 把内容显示到屏幕            |
| 函数外能否拿到值 | ✅ 能（`result = 函数()`）           | ❌ 不能（返回 None）       |
| 函数内能否用     | ✅                                  | ⚠️ 只在需要直接展示时用    |

**原则**：处理数据的函数用 `return`，展示结果由调用者（主程序）用 `print` 负责。

### 3. 参数传入 vs input() —— 职责分离

```python
# ✅ 正确：主程序负责交互，函数负责逻辑
def add_product(inventory, name, price, stock):
    inventory[name] = {"price": price, "stock": stock}

# 主程序
name = input("商品名: ")
price = float(input("单价: "))
stock = int(input("库存: "))
add_product(inventory, name, price, stock)

# ❌ 错误：函数内部 input() 覆盖了参数
def add_product(inventory, name, price, stock):
    name = input("商品名: ")   # 参数白传了
```

### 4. 循环内 vs 循环外初始化

```python
# ❌ 错误：每次循环清零
for item in items:
    total = 0          # 每轮重置
    total += item

# ✅ 正确：循环前初始化一次
total = 0
for item in items:
    total += item
```

同样的规则适用于：计数器、累加器、空字典/空列表。

### 5. 嵌套字典访问

```python
inventory = {"苹果": {"price": 5, "stock": 100}}

inventory["苹果"]               # → {"price": 5, "stock": 100}  内层字典
inventory["苹果"]["price"]      # → 5                            单价
inventory["苹果"]["stock"]      # → 100                          库存

# ❌ 错误：把内层字典当成数字
inventory["苹果"] -= 10         # 字典不能减法

# ✅ 正确：精确到具体字段
inventory["苹果"]["stock"] -= 10
```

### 6. 字典遍历

```python
# 只遍历键
for key in contacts:
    print(key)

# 同时遍历键和值（常用）
for name, phone in contacts.items():   # ← 注意 .items()！
    print(f"{name}: {phone}")
```

### 7. 模糊匹配

```python
keyword = "张"
name = "张三"

keyword in name    # → True  （子串检查）
keyword == name    # → False （精确匹配）
```

### 8. 找最大值模式（应用于字典）

```python
# 列表中找最大值（题1）
max_s = scores[0]
for s in scores:
    if s > max_s:
        max_s = s

# 字典中找 value 最大的键（题2 most_common）
max_word = None
max_count = 0
for word, count in word_dict.items():
    if count > max_count:
        max_count = count
        max_word = word
```

### 9. if __name__ == "__main__"

```python
def main():
    # 主程序逻辑

if __name__ == "__main__":
    main()    # 直接运行时执行，import 时不执行
```

### 10. 边界条件

```python
# 卖出时判断库存
if qty > stock:    # > 不是 >=（等于库存时可以卖出）
    print("库存不足")
```

---

## 二、练习记录

### 题 1：拆函数 — 学生成绩分析 ✅

- 将大杂烩函数拆成 3 个小函数，每个单一职责
- 全部用 `return` 返回，主程序用 `print` 展示
- 正确率 100%

### 题 2：单词计数器 ⚠️

- count_words：初版 `count = {}` 写在循环内（每轮清空），已修正
- most_common：逻辑错误（`word_dict[0]` 字典不支持数字索引、`word_dict[value]` 混淆了值和键），尚未正确实现

### 题 3：通讯录菜单 ⚠️

- 模糊匹配方向正确（`keyword in name`）
- found 标志位处理未找到正确
- 遗漏 `contacts.items()`，直接遍历字典缺少键值解包

### 题 4：库存管理系统 ❌ → ✅

初版 6 处错误：
1. 参数被 input() 覆盖
2. `for fruit in inventory` + `name not in fruit` 误用
3. `inventory[name] -= qty` 把字典当数字
4. `total = 0` 在循环内每轮清零
5. `for key, value in fruit` 遍历字符串
6. `main()` 缩进嵌套

修正版全部解决，结构与逻辑正确。

---

## 三、容易出错的地方

| 场景 | 常见错误 | 正确做法 |
|------|---------|----------|
| 函数内需要数据 | 用 `input()` 覆盖参数 | 参数由调用者传入，函数只管处理 |
| 遍历字典要键值对 | `for k, v in dict`（缺 .items()） | `for k, v in dict.items()` |
| 累加/累乘/统计 | 变量初始化写在循环内 | 初始化写在循环前 |
| 嵌套结构取字段 | 只取到外层 | 一层一层取到底：`d[k1][k2]` |
| 判断库存是否够 | `qty >= stock` 用等号 | `qty > stock`（刚好等于时可以卖） |

---

*本文件由 AI 助手在 Day 8-9 练习结束后生成。*
