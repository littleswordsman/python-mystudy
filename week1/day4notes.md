# Day 4 学习笔记

> 日期：2026-05-19
> 教材：《Python编程从入门到实践》第 5 章（if 语句）
> 练习文件：`week1/day4.ipynb`

---

## 一、比较运算符

```python
==    # 等于
!=    # 不等于
>     # 大于
<     # 小于
>=    # 大于等于
<=    # 小于等于
```

示例：

```python
request_topping = 'mushrooms'
if request_topping != 'anchovies':
    print('hold the anchovies')
```

---

## 二、逻辑运算符

### and（与）

两边都为 True 才返回 True：

```python
age_0 = 18
age_1 = 22
age_0 >= 21 and age_1 >= 21    # False（age_0 不满足）
```

### or（或）

任意一边为 True 就返回 True：

```python
age_0 >= 21 or age_1 >= 21     # True（age_1 满足）
```

### 短路求值

- `and`：左边为 False，右边不再计算
- `or`：左边为 True，右边不再计算

---

## 三、in 运算符

判断元素是否在列表中：

```python
fruits = ['apple', 'banana', 'cherry']
'fig' in fruits    # True
```

---

## 四、if / elif / else 结构

```python
number = int(input("your number"))
if number >= 90:
    print("A")
elif number >= 80:
    print("B")
elif number >= 70:
    print("C")
elif number >= 60:
    print("D")
else:
    print("F")
```

⚠️ **关键规则**：
- `if` 必须有一个
- `elif` 可以有 0 到多个
- `else` 可以有 0 或 1 个
- 从上到下依次判断，命中一个后跳过剩余分支

⚠️ **elif 自动排除前面条件**：

```python
if bmi < 18.5:
    print("偏瘦")
elif bmi < 24:      # 走到这里说明 bmi >= 18.5，不需要再写 and
    print("正常")
elif bmi < 28:      # 走到这里说明 bmi >= 24
    print("超重")
else:               # 走到这里说明 bmi >= 28
    print("肥胖")
```

---

## 五、嵌套 if

if 里面再写 if，一层套一层：

```python
username = input("用户名：")
if username == "admin":
    password = input("密码：")
    if password == "123456":
        print("登录成功")
    else:
        print("密码错误")
else:
    print("用户不存在")
```

结构理解：

```
if 用户名正确：
    ├── 让用户输入密码
    ├── if 密码正确：
    │       print("登录成功")
    │   else：
    │       print("密码错误")
else：
    print("用户不存在")
```

⚠️ **常见错误**：用 `elif` 代替嵌套 if

```python
# ❌ 错误：elif 和 if 是平级分支，不会同时执行
if username == "admin":
    pwd = input("密码：")
elif pwd == "123456":    # 永远不会执行到这里
    ...
```

---

## 六、复杂条件组合

闰年判断需要同时使用 `and` 和 `or`：

```python
year = int(input('请输入年份：'))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("闰年")
else:
    print("不是闰年")
```

⚠️ **用括号明确优先级**：`and` 优先级高于 `or`，但加括号更清晰。

---

## 七、for + if 结合

循环中嵌入条件判断：

```python
fruits = ['apple', 'banana', 'cherry', 'date', 'elderberry', 'fig', 'grape']
for fruit in fruits:
    if fruit == 'fig':
        print(fruit.upper())
    else:
        print(fruit.title())
```

---

## 八、今日易错点

| 易错点 | 正确做法 |
|--------|---------|
| 闰年只判断了 4 整除，漏了 400 整除 | 完整条件：`(year%4==0 and year%100!=0) or year%400==0` |
| 用 `elif` 代替嵌套 if | 需要逐层判断时用嵌套 if（if 里面写 if） |
| elif 中重复写已被排除的条件 | 利用 elif 自动排除前面条件的特性，不需要写 `and` |
| BMI 公式写成 height / weight | 正确公式：`weight / (height ** 2)` |
| 边界值未覆盖 | `>=` 和 `>` 要区分清楚，确保边界值被正确归类 |

---

*笔记根据 day4.ipynb 实际练习内容整理*
