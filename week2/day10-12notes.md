# Day 10-12 学习笔记

> 日期：2026-05-27
> 覆盖：字符串处理 + 列表字典综合 + 模块与包

---

## Day 10：字符串处理

### 核心方法速查

| 方法 | 作用 | 注意 |
|------|------|------|
| `s.split(sep)` | 按分隔符拆成列表；不传参按任意空白拆分 | 和 `join` 互逆 |
| `sep.join(list)` | 用分隔符拼接列表为字符串 | `",".join(["a","b"])` → `"a,b"` |
| `s.strip()` | 去除首尾空白（空格、`\n`、`\t`） | 不修改原字符串，返回新字符串 |
| `s.replace(old, new)` | 替换子串 | 全部替换 |
| `s.startswith(x)` / `s.endswith(x)` | 判断开头/结尾 | 返回 bool |
| `s.find(x)` | 查找子串位置 | **找不到返回 -1** |
| `s.index(x)` | 同 find | **找不到抛异常** |
| `s.count(x)` | 统计出现次数 | |
| `x in s` | 判断是否存在 | 返回 bool |

### 转义字符
- `\n` 换行
- `\t` Tab
- `\\` 反斜杠本身

### ⚠️ 容易出错
- 字符串方法是**返回新字符串**，不修改原字符串（字符串不可变）
- `split()` 不传参时，连续空白会被合并处理
- `find()` 和 `index()` 的区别：前者返回 -1，后者报错

---

## Day 11：列表、字典综合训练

### 三种嵌套结构

| 结构 | 写法 | 取值方式 |
|------|------|---------|
| 列表嵌套（矩阵） | `[[1,2], [3,4]]` | `m[0][1]` — 两次索引，每次剥一层 |
| 字典列表（表格） | `[{"name":"A"}, {"name":"B"}]` | `list[0]["name"]` |
| 字典嵌套字典（层次） | `{"A": {"math":90}}` | `d["A"]["math"]` |

**关键心法**：每次 `[]` 只剥开一层，不要跳过中间层。

### `sorted()` 的 `key` 参数

`key` 是一个**函数**，告诉 `sorted`「用元素的什么属性来比较」：

```python
# 按字典的 score 字段排序
sorted(students, key=lambda s: s["score"])

# 按平均分排序（嵌套字典）
sorted(scores.items(), key=lambda item: sum(item[1]) / len(item[1]))
```

`sorted` 的流程：对每个元素调 `key` 函数 → 得到比较值 → 排序 → 返回原始元素。

`reverse=True` 降序。

### lambda 简写

```python
lambda s: s["score"]
# 等价于
def get_score(s):
    return s["score"]
```

只在一处使用的简单函数，用 lambda 省去命名。

### 聚合函数

`sum()` / `max()` / `min()` / `len()` 在嵌套结构中组合使用。

---

## Day 12：模块与包

### import 三种写法

| 写法 | 调用方式 | 场景 |
|------|---------|------|
| `import math` | `math.sqrt(4)` | 一般情况，清晰 |
| `from math import sqrt` | `sqrt(4)` | 只用一两个函数 |
| `import numpy as np` | `np.array(...)` | 模块名长的缩写 |

`from xxx import *` — ⚠️ 不推荐，污染命名空间。

### `__name__` 机制（重点）

每个 `.py` 文件运行时 Python 自动设 `__name__`：
- **直接运行**（`python xxx.py`）→ `__name__` = `"__main__"`
- **被导入**（`import xxx`）→ `__name__` = `"xxx"`（模块名）

```python
if __name__ == "__main__":
    # 只在直接运行时执行，被 import 时不执行
    test()
```

用途：测试代码放在这里，不影响导入。

### 包（Package）

包 = 包含 `__init__.py` 的文件夹：

```
grade_manager/
    __init__.py      # 标识为包（可为空）
    main.py
    student.py
    stats.py
```

导入：`from grade_manager.student import add_student`

### 标准库速查

**random**：
```python
import random
random.randint(1, 6)          # [1, 6] 闭区间随机整数
random.choice(["A","B"])      # 随机选一个
random.sample(lst, k)         # 随机选 k 个不重复 → 返回列表
random.shuffle(lst)           # 原地打乱
```

**math**：
```python
import math
math.sqrt(16)      # 4.0
math.ceil(3.1)     # 4（向上取整）
math.floor(3.9)    # 3（向下取整）
math.pi            # 3.14159...
```

**datetime**：
```python
from datetime import datetime, timedelta
now = datetime.now()
now.strftime("%Y-%m-%d %H:%M")   # "2026-05-27 14:30"
future = now + timedelta(days=30) # 30天后
(future - now).days               # 相差天数
```

### 函数拆分三层模式

| 层 | 职责 | 认识什么 |
|----|------|---------|
| 数据层 (`draw_winners`) | 纯数据操作（取人、删人） | 只认识列表 |
| 业务层 (`do_draw`) | 业务流程（检查 → 抽 → 标记） | 认识数据层 |
| 交互层 (`main`) | 菜单 + 用户输入翻译 | 认识业务层 |

**原则**：每层只认识下一层。改数据逻辑只动数据层，改菜单只动交互层。

---

## ⚠️ 本次暴露的易错点

### 概念学习阶段（D12-1、D12-2）

1. **`range(1, n+1)` vs 直接 `for i in n`**：整数不能遍历，必须用 `range()`
2. **阶乘公式**：`result = result * i`，不是 `result += i * result`
3. **`list.pop(i)` vs `list.remove(v)`**：`pop` 参数是**索引**，`remove` 参数是**值**
4. **参数名不要覆盖内置函数**：不要用 `list` 做参数名，会覆盖内置 `list()`
5. **全局变量 vs 参数传入**：函数需要的值应通过参数传入，而不是依赖全局变量

### 练习阶段（P1–P4）

6. **字符串方法返回值必须赋值**（🔴 核心）
   - `s.strip()` 不修改原字符串，必须写 `result = s.strip()`
   - `s.replace()`、`s.split()`、`sep.join()` 同理，全都是返回新对象
   - 题 1 三个函数全挂在这一个点上

7. **`find()` 返回值必须接住使用**
   - `filename.find('.')` 找到了但没赋值给变量，等于白找
   - 正确：`dot = filename.find('.')`，然后用 `dot` 做切片

8. **`sorted()` / `max()` 的 `key` 是函数，不是字符串**（🔴 反复出现）
   - ❌ `sorted(students, key='math')` — 传字符串没用
   - ✅ `sorted(students, key=lambda s: s['math'])` — 传函数
   - 题 3、题 4 多次犯这个错误

9. **`list.append()` vs `=` 覆盖列表**
   - 往列表加元素用 `.append()`：`scores[name].append(score)`
   - 不要用 `=` 直接赋值：`scores[name] = score` 会把整个列表覆盖成单个数字

10. **字典不能用数字索引**
    - `scores[0]` 会报 `KeyError`，字典的键是字符串（如 `"Alice"`）
    - 遍历字典找最大值要用 `for key in scores:` 或 `max(scores.items(), key=...)`

11. **函数调用时参数要传全**
    - 定义 `def add_student(scores, name):` 有两个参数
    - 调用 `add_student(name=name)` 少传了 `scores` → 直接报错

12. **不要直接修改传入的参数（副作用）**
    - `best_student` 和 `rank` 中用 `scores[key] = avg` 把原始成绩列表覆盖成了数字
    - 后续操作全部乱掉。应该用新变量保存计算结果，不动原始数据
