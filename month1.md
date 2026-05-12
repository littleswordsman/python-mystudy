# Python 一个月学习计划（细化版）

> 适用人群：零基础或有一点编程接触的自学者。
> 每日参考用时：2–3 小时（周末可延长至 4–5 小时）。
> 核心原则：**每天写代码 > 每天看视频**。遇到不懂的，先写代码试，再查资料。

---

## 第 1 周：Python 基础语法

**周目标**：能独立写出带输入输出、条件判断、循环、列表字典的小程序。

---

### Day 1：环境搭建 + 第一个 Python 程序

🎯 **今日目标**：Python 跑起来，写出第一个 `.py` 文件并用 Git 提交。

📖 **学习内容**

| 概念 | 要理解到什么程度 |
|------|-----------------|
| Python 解释器 | 知道 `.py` 文件是由 `python` 命令执行的 |
| `print()` | 输出字符串、数字、变量；了解 `sep` / `end` 参数 |
| 变量 | 变量名规则（字母/数字/下划线，不能数字开头）；赋值 `=` |
| 基本数据类型 | `str`、`int`、`float`、`bool` 四种，用 `type()` 查看 |
| `input()` | 永远返回字符串，转数字用 `int()` / `float()` |
| f-string | `f"你好 {name}"` |
| VS Code | 打开文件夹、创建文件、终端、Python 插件 |
| Git 基础 | `git init` / `git add` / `git commit` |

✍️ **分步练习**（按顺序做）

1. 安装 Python 3.10+，终端输入 `python --version` 确认成功。
2. 安装 VS Code + Python 插件。
3. 安装 Git，终端输入 `git --version` 确认成功。
4. 创建文件夹 `python-month-1/day01/`，新建 `hello.py`。
5. 写一个打印"Hello, Python!"的程序，运行。
6. 写一个程序：询问姓名和年龄，打印"你好，XXX，你明年 X 岁"。
7. 继续写 8 个小程序，覆盖以下场景：
   - 两个数字相加
   - 摄氏度转华氏度
   - 圆的面积（输入半径）
   - 打印一句话的长度
   - 字符串拼接
   - 布尔值练习（`True` / `False`）
   - 用 `type()` 打印 4 种数据类型
   - 故意写错变量名，看报错长什么样

📋 **自查清单**

- [ ] `python hello.py` 能正常运行
- [ ] 知道 ` input()` 返回的是字符串
- [ ] 能区分 `int` 和 `str`
- [ ] 会用 f-string 拼接变量
- [ ] VS Code 终端能正常使用
- [ ] 完成第一次 Git 提交

⏱️ **参考用时**：2.5 小时

📝 **Git 提交**

```bash
git init
git add .
git commit -m "day01: 环境搭建 + 10 个输入输出练习"
```

---

### Day 2：数字、字符串、条件判断

🎯 **今日目标**：能写出有分支逻辑的程序（if/elif/else）。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| `int` | 整数运算：`+` `-` `*` `/` `//` `%` `**` |
| `float` | 浮点数精度问题（`0.1 + 0.2`），`round()` |
| `str` | `len()`、索引 `s[0]`、`upper()` / `lower()` / `strip()` |
| `bool` | `True` / `False`，`bool()` 转换规则 |
| 比较运算符 | `==` `!=` `>` `<` `>=` `<=` |
| 逻辑运算符 | `and` `or` `not`，短路求值 |
| `if / elif / else` | 缩进规则（4 空格），嵌套 if |

✍️ **分步练习**

1. 写 5 个算术运算练习：加、减、乘、除、取余、整除、幂运算。
2. 探索浮点数精度：打印 `0.1 + 0.2`，想想为什么不是 `0.3`。
3. 字符串练习：取第一个字符、最后一个字符、转大写。
4. 写一个「及格判断」：输入分数，>= 60 打印"及格"，否则"不及格"。
5. 写一个「等级判断」：>= 90 → A，>= 80 → B，>= 70 → C，>= 60 → D，< 60 → F。
6. 写一个「闰年判断」：能被 4 整除但不能被 100 整除，或能被 400 整除。
7. **项目：BMI 计算器**
   - 输入身高（m）和体重（kg）
   - 计算 BMI = 体重 / 身高²
   - 判断：< 18.5 偏瘦 / 18.5–24 正常 / 24–28 超重 / ≥ 28 肥胖
   - 扩展：输入非法（负数、0、非数字）时给出提示；保留 2 位小数

📋 **自查清单**

- [ ] 能解释 `//` 和 `/` 的区别
- [ ] 知道 `and` 和 `or` 的短路行为
- [ ] if/elif/else 的缩进不会搞混
- [ ] BMI 计算器能处理非法输入

⏱️ **参考用时**：2.5 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day02: 条件判断 + BMI 计算器"
```

---

### Day 3：循环

🎯 **今日目标**：能用 for 和 while 写出循环逻辑。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| `for` 循环 | 遍历字符串、列表、`range()` |
| `range(start, stop, step)` | 注意 stop 不包含 |
| `while` 循环 | 注意避免死循环 |
| `break` | 跳出整个循环 |
| `continue` | 跳过本次循环剩余代码 |
| `else` 在循环中 | for/while 正常结束（没被 break）时执行 |
| 嵌套循环 | 理解内层和外层 |

✍️ **分步练习**

1. 用 for 打印 1–100 的所有偶数。
2. 用 while 打印 1–100 的所有奇数。
3. 打印九九乘法表（嵌套 for）。
4. 写一个「求和」程序：持续输入数字直到输入 0，打印总和。
5. 写一个「密码验证」：最多 3 次输入机会，正确则退出。
6. **项目：猜数字游戏**
   - 程序用 `random.randint(1, 100)` 生成随机数
   - 用户最多猜 7 次
   - 每次提示"大了"或"小了"
   - 猜中显示用了几次；7 次没猜中显示答案
   - 扩展：支持重新开始；支持难度选择（简单 1–50 10 次 / 普通 1–100 7 次 / 困难 1–200 5 次）

📋 **自查清单**

- [ ] 能解释 `range(1, 10)` 为什么只到 9
- [ ] 知道 `break` 和 `continue` 的区别
- [ ] while 循环有明确的退出条件，不会死循环
- [ ] 猜数字游戏 3 个难度都能正常运行

⏱️ **参考用时**：2.5 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day03: 循环 + 猜数字游戏"
```

---

### Day 4：列表

🎯 **今日目标**：掌握列表的增删改查和遍历。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| 列表创建 | `[]`、`list()` |
| 索引和切片 | `lst[0]`、`lst[-1]`、`lst[1:3]`、`lst[::-1]` |
| 添加 | `append()`、`insert()`、`extend()` |
| 删除 | `remove()`、`pop()`、`del` |
| 修改 | 直接赋值 `lst[0] = x` |
| 排序 | `sort()`、`sorted()`、`reverse` 参数 |
| 遍历 | `for item in lst:`、`for i, item in enumerate(lst):` |
| 列表推导式 | `[x*2 for x in range(10)]`（先了解，不要求熟练） |
| `in` 运算符 | 判断元素是否在列表中 |

✍️ **分步练习**

1. 创建一个包含 5 个水果名的列表，练习所有增删改查操作。
2. 写一个程序：输入 5 个数字存入列表，打印最大值、最小值、总和、平均值。
3. 列表去重：输入一串数字（空格分隔），去除重复后打印。
4. 用切片反转一个列表。
5. 用 `enumerate` 打印带编号的列表。
6. **项目：待办事项列表**
   - 功能菜单：1 添加任务 / 2 查看任务 / 3 标记完成 / 4 删除任务 / 5 退出
   - 每个任务包含 title 和 done（布尔值）
   - 循环运行直到用户选择退出
   - 数据结构：`[{"title": "学 Python", "done": False}, ...]`

📋 **自查清单**

- [ ] 知道 `append` 和 `extend` 的区别
- [ ] 会用负数索引
- [ ] 会写切片 `[start:stop:step]`
- [ ] 待办事项增删改查都正常

⏱️ **参考用时**：2.5 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day04: 列表 + 待办事项列表"
```

---

### Day 5：字典与嵌套数据

🎯 **今日目标**：用字典建模结构化数据。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| 字典创建 | `{}`、`dict()` |
| 访问 | `d[key]`、`d.get(key, default)` |
| 添加/修改 | `d[key] = value` |
| 删除 | `del d[key]`、`d.pop(key)` |
| 遍历 | `for k, v in d.items():`、`.keys()`、`.values()` |
| 嵌套结构 | 列表里放字典、字典里放列表、字典里放字典 |
| `in` 运算符 | 判断 key 是否存在 |

✍️ **分步练习**

1. 创建一个学生字典：姓名、年龄、成绩列表，练习增删改查。
2. 写一个「单词计数器」：输入一句话，统计每个单词出现次数。
3. 写一个「翻译器」：用一个字典存 10 个英文-中文映射，输入英文输出中文。
4. 嵌套数据练习：创建一个班级字典，包含多个学生，每个学生有姓名和成绩列表。
5. **项目：通讯录**
   - 功能：添加联系人 / 查询联系人 / 删除联系人 / 修改电话 / 展示所有
   - 数据结构：`{"张三": {"phone": "123", "email": "a@b.com"}}`
   - 查询支持模糊匹配（包含关键字即显示）
   - 删除前确认

📋 **自查清单**

- [ ] 知道 `d[key]` 和 `d.get(key)` 的区别
- [ ] 能遍历字典的 key、value、item
- [ ] 能写出 3 层嵌套的数据结构
- [ ] 通讯录能正确处理不存在的联系人

⏱️ **参考用时**：2.5 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day05: 字典 + 通讯录"
```

---

### Day 6：第 1 周综合项目

🎯 **今日目标**：把前 5 天的小项目整合成一个工具箱，学会拆分代码。

📦 **项目：命令行工具箱**

分步实现：

1. 创建目录结构：
   ```
   week01_toolbox/
     main.py          # 主菜单
     bmi.py           # BMI 计算器（从 day02 迁移）
     guess_number.py  # 猜数字（从 day03 迁移）
     todo.py          # 待办事项（从 day04 迁移）
     contacts.py      # 通讯录（从 day05 迁移）
     README.md
   ```

2. 将每个功能封装成函数，例如 `bmi.py` 中写 `run_bmi()`。
3. 在 `main.py` 中写主菜单：
   ```
   1. BMI 计算器
   2. 猜数字游戏
   3. 待办事项
   4. 通讯录
   5. 退出
   ```
4. 用 `import` 导入各模块，根据用户选择调用对应函数。
5. 主循环支持重复运行，直到用户选择退出。

📋 **自查清单**

- [ ] 目录结构正确
- [ ] 主菜单能正常循环
- [ ] 4 个子功能都能正常运行
- [ ] 代码行数 ≥ 200 行

⏱️ **参考用时**：3–4 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day06: 第 1 周综合项目 — 命令行工具箱"
```

---

### Day 7：复盘 + 重构 + Git 整理

🎯 **今日目标**：把代码整理干净，学会复盘。

📋 **任务清单**

1. **加注释**：每个函数加 docstring（`"""..."""`）。
2. **变量名检查**：有没有叫 `a`、`b`、`x` 的？改成有意义的名字。
3. **删除重复代码**：相似的逻辑抽成函数。
4. **写 README**：
   ```markdown
   # Week 01 Python Toolbox
   第 1 周 Python 综合练习项目。

   ## 功能
   - BMI 计算器
   - 猜数字游戏
   - 待办事项
   - 通讯录

   ## 如何运行
   python main.py
   ```
5. **推到 GitHub**：
   - 创建 GitHub 仓库 `python-learning`
   - `git remote add origin ...`
   - `git push -u origin main`

🔍 **常见坑点总结（第 1 周）**

| 坑 | 解释 |
|----|------|
| `input()` 返回字符串 | 做数学运算前必须 `int()` 或 `float()` 转换 |
| `=` vs `==` | 一个赋值，一个比较 |
| 列表/字典是可变对象 | 赋值是引用，不是拷贝 |
| `range(1, 10)` 不含 10 | Python 区间左闭右开 |
| 缩进不一致 | 混用 tab 和空格会报错 |
| 死循环 | while 忘记更新循环变量 |

📝 **复盘模板**（写在 day07/review.md）：

```markdown
# 第 1 周复盘

## 学到的语法
-

## 完成的项目
-

## 遇到的最难 bug
-

## 还不熟练的地方
-
```

⏱️ **参考用时**：2–3 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day07: 复盘 + 重构 + README"
git tag week01
git push origin week01
```

---

## 第 2 周：函数、模块、数据结构进阶

**周目标**：从"能写脚本"升级到"能组织代码"。学会函数拆分、模块导入、字符串处理。

---

### Day 8：函数基础

🎯 **今日目标**：理解函数的定义、参数、返回值、作用域。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| `def` | 函数定义，命名规则同变量 |
| 参数 | 位置参数、关键字参数 |
| 返回值 | `return`，无 return 时返回 `None` |
| 默认参数 | `def f(a, b=10):` |
| 作用域 | 局部变量 vs 全局变量，`global` 关键字 |
| 文档字符串 | `"""函数说明"""` |

✍️ **分步练习**

1. 写一个加法函数 `add(a, b)`，返回和。
2. 扩展成 `calculator.py`，包含加、减、乘、除、幂运算、取余 6 个函数。
3. 每个函数加 docstring 说明用途。
4. 写一个「计算器程序」：输入两个数字和运算符，调用对应函数。
5. 练习默认参数：写 `greet(name, greeting="你好")`。
6. 练习作用域：在函数内外分别打印同名变量，观察差异。

📋 **自查清单**

- [ ] 能区分形参和实参
- [ ] 知道默认参数要放在后面
- [ ] 理解 `return` 和 `print` 的区别
- [ ] 能解释函数内外的变量关系

⏱️ **参考用时**：2 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day08: 函数基础 + calculator"
```

---

### Day 9：函数拆分与菜单系统

🎯 **今日目标**：把一个大的功能拆成多个小函数。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| 单一职责 | 一个函数只做一件事 |
| 函数长度 | 尽量控制在 30 行以内 |
| 主程序模式 | `if __name__ == "__main__":` |
| 函数之间的调用 | 一个函数调用另一个函数 |

✍️ **分步练习**

1. 打开第 1 周的 `guess_number.py`，将其重构：
   - `generate_number(difficulty)` → 根据难度生成数字
   - `get_guess()` → 获取用户输入并验证
   - `check_guess(guess, target)` → 返回"大了/小了/正确"
   - `play_game()` → 主逻辑
2. 打开 `todo.py`，同样重构：
   - `show_menu()` / `add_task()` / `view_tasks()` / `mark_done()` / `delete_task()`
3. 检查：每个函数是否只做一件事？

📋 **自查清单**

- [ ] 每个函数 ≤ 30 行
- [ ] 每个函数只做一件事
- [ ] 能解释 `if __name__ == "__main__":` 的作用

⏱️ **参考用时**：2.5 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day09: 函数拆分重构"
```

---

### Day 10：字符串处理

🎯 **今日目标**：掌握字符串常用方法，能处理文本数据。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| 索引/切片 | 同列表的切片语法 |
| `split()` | 按分隔符拆分，默认按空白字符 |
| `join()` | 用分隔符拼接列表为字符串 |
| `strip()` / `lstrip()` / `rstrip()` | 去除空白字符 |
| `replace()` | 替换子串 |
| `startswith()` / `endswith()` | 判断开头/结尾 |
| `find()` / `index()` | 查找子串位置 |
| `count()` | 统计子串出现次数 |
| `in` 运算符 | 判断子串是否存在 |
| 转义字符 | `\n` `\t` `\\` |

✍️ **分步练习**

1. 写一个「姓名格式化」：输入" 张三 " → 输出"张三"。
2. 写一个「CSV 行解析」：`"Alice,25,Beijing"` → `["Alice", "25", "Beijing"]`。
3. 写一个「单词反转」：`"Hello World"` → `"World Hello"`。
4. **项目：文本分析器**
   - 输入一段多行文本（用三引号 `"""..."""` 或读取用户多行输入）
   - 输出：
     - 总字符数（含空格/不含空格）
     - 单词数
     - 行数
     - 某个关键词出现次数
     - 最长的单词
     - 去除多余空格后的文本

📋 **自查清单**

- [ ] `split()` 和 `join()` 互为逆操作
- [ ] 能去除字符串首尾空白
- [ ] 知道 `find()` 找不到时返回 -1
- [ ] 文本分析器 5 项统计都正确

⏱️ **参考用时**：2 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day10: 字符串处理 + 文本分析器"
```

---

### Day 11：列表、字典综合训练

🎯 **今日目标**：用列表和字典处理稍微复杂的数据。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| 列表嵌套 | `[[1,2], [3,4]]` |
| 字典列表 | `[{"name": "A"}, {"name": "B"}]` |
| 字典嵌套 | `{"A": {"scores": [90,80]}}` |
| 排序 | `sorted()` 的 `key` 参数 |
| 聚合 | `sum()` / `len()` / `max()` / `min()` |

✍️ **分步练习**

1. 写一个「成绩统计」：给定 `[85, 90, 78, 92, 88]`，输出均值、最高、最低、排名。
2. 写一个「词频排序」：给定一段文本，统计词频并按频率从高到低排序。
3. **项目：学生成绩管理系统 v1**
   - 数据结构：`{"Alice": [90, 85, 92], "Bob": [70, 88, 81]}`
   - 功能：
     - 添加学生
     - 添加成绩
     - 查看某学生所有成绩
     - 计算某学生平均分
     - 找最高分学生
     - 找最低分学生
     - 按平均分排序展示

📋 **自查清单**

- [ ] 会用 `sorted(..., key=...)` 自定义排序
- [ ] 能正确计算嵌套数据的聚合值
- [ ] 成绩管理 7 个功能都正常

⏱️ **参考用时**：2.5 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day11: 列表字典综合 + 学生成绩管理 v1"
```

---

### Day 12：模块与包

🎯 **今日目标**：理解 `import` 机制，能把代码拆到多个文件。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| `import` | 导入整个模块 |
| `from ... import` | 导入特定函数/类 |
| `import ... as` | 别名 |
| 自定义模块 | 把 `.py` 文件当模块导入 |
| `__name__` | 区分"直接运行"和"被导入" |
| 标准库速览 | `random`、`math`、`datetime`、`pathlib`、`os`、`sys` |
| `random` | `randint`、`choice`、`shuffle`、`random` |
| `math` | `sqrt`、`ceil`、`floor`、`pi`、`sin` |
| `datetime` | `datetime.now()`、`strftime`、`timedelta` |

✍️ **分步练习**

1. 创建一个 `mymath.py`，包含 `add`、`multiply`、`factorial` 三个函数。
2. 在另一个文件中 `import mymath` 并调用。
3. 用 `random` 写一个「掷骰子」程序。
4. 用 `datetime` 写一个「倒计时」：输入目标日期，计算还有多少天。
5. **任务：重构学生成绩系统**
   - 创建目录 `grade_manager/`
   - 拆分文件：`main.py`（菜单）、`student.py`（学生操作）、`stats.py`（统计）、`menu.py`（菜单显示）
   - 每个文件用 `if __name__ == "__main__":` 写测试代码

📋 **自查清单**

- [ ] 理解 `import` 时的搜索路径
- [ ] 会用标准库的 `random` 和 `datetime`
- [ ] 成绩系统能跨文件正常导入

⏱️ **参考用时**：2.5 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day12: 模块与包 + 标准库 + 成绩系统拆分"
```

---

### Day 13：小型项目日

🎯 **今日目标**：写一个 ≥ 300 行的多文件项目。

📦 **项目：学生成绩管理系统 v2**

在 v1 基础上增加：

1. 菜单循环，支持错误输入处理。
2. 扩展功能：
   - 查询不及格学生（平均 < 60）
   - 查询某学生最高分和最低分
   - 计算班级总平均分
   - 按姓名搜索学生
   - 导出成绩报告（纯文本，先不涉及文件写入）
3. 代码规范：
   - ≥ 300 行
   - 至少 4 个文件
   - 至少 10 个函数
   - 所有输入有错误处理

📋 **自查清单**

- [ ] 4 个文件正常导入
- [ ] 10 个函数都加了 docstring
- [ ] 输入非数字不会崩溃
- [ ] 代码行数 ≥ 300

⏱️ **参考用时**：3–4 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day13: 学生成绩管理系统 v2 完成"
```

---

### Day 14：复盘 + GitHub 发布

🎯 **今日目标**：整理第 2 周项目，推到 GitHub。

📋 **任务清单**

1. 写 README。
2. 添加运行截图（可选，先放本地）。
3. 创建 GitHub 仓库 `grade-manager-cli`。
4. 推送代码。
5. 打 tag：

```bash
git tag week02
git push origin week02
```

🔍 **常见坑点总结（第 2 周）**

| 坑 | 解释 |
|----|------|
| `import` 找不到模块 | 检查文件是否在同一目录，或 `sys.path` |
| 循环导入 | A import B，B 又 import A → 死锁 |
| 可变默认参数 | `def f(lst=[]):` 是经典陷阱 |
| 函数只 `print` 不 `return` | 导致返回值是 `None` |
| `sorted()` vs `list.sort()` | 一个返回新列表，一个原地修改 |

📝 **复盘模板**（写在 day14/review.md）

```markdown
# 第 2 周复盘

## 新学的语法
-

## 最难理解的概念
-

## 项目的亮点
-

## 下个方向想学什么
-
```

⏱️ **参考用时**：2 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day14: 第 2 周复盘 + GitHub 发布"
```

---

## 第 3 周：文件、异常、测试、命令行程序

**周目标**：让程序能保存数据、读取数据、处理真实文件。

---

### Day 15：文件读写

🎯 **今日目标**：用 Python 读写文本文件。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| `open()` | 模式：`'r'` / `'w'` / `'a'` / `'r+'` |
| `read()` | 一次性读取全部 |
| `readline()` | 逐行读取 |
| `readlines()` | 读取所有行到列表 |
| `write()` | 写入字符串 |
| `writelines()` | 写入多行 |
| `with open(...) as f:` | 上下文管理器，自动关闭文件 |
| `pathlib.Path` | 现代文件路径操作：`Path('a/b/c.txt')` |
| 编码 | `encoding='utf-8'` |

✍️ **分步练习**

1. 写一个程序，创建一个 `diary.txt`，写入 3 行日记。
2. 读回并打印内容。
3. 追加一行新日记。
4. 用 `pathlib` 检查文件是否存在、获取文件大小。
5. 写一个「合并文件」程序：将 `file1.txt` 和 `file2.txt` 合并为 `merged.txt`。
6. **项目：简单日记程序**
   - 运行后显示：1 写日记 / 2 查看日记 / 3 退出
   - 写日记：输入内容，追加到 `diary.txt`，自动加时间戳
   - 查看日记：打印全部内容

📋 **自查清单**

- [ ] 知道 `'w'` 和 `'a'` 的区别
- [ ] 理解为什么用 `with open` 而不是裸 `open`
- [ ] 会用 `pathlib.Path` 检查文件
- [ ] 日记程序数据能持久化

⏱️ **参考用时**：2.5 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day15: 文件读写 + 日记程序"
```

---

### Day 16：CSV 和 JSON

🎯 **今日目标**：会读写结构化数据文件。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| CSV | `csv.reader()` / `csv.writer()` / `csv.DictReader` |
| JSON | `json.dumps()` / `json.loads()` / `json.dump()` / `json.load()` |
| `indent` 参数 | JSON 美化输出 |
| `ensure_ascii=False` | 保留中文 |

✍️ **分步练习**

1. 写一个 CSV 文件（3 列，5 行），用 Python 读取并打印。
2. 创建一个字典，用 `json.dump` 保存到文件，`json.load` 读回来。
3. 尝试修改 JSON 数据后再写回。
4. **任务：学生成绩管理系统 v3**
   - 程序启动时从 `students.json` 读取数据
   - 程序运行时修改数据
   - 退出时自动保存到 `students.json`
   - 第一次运行时文件不存在：自动创建空数据结构

📋 **自查清单**

- [ ] 知道 `json.dumps` 和 `json.dump` 的区别
- [ ] CSV 和 JSON 各自适用什么场景
- [ ] 成绩系统数据能持久化，重启不丢失

⏱️ **参考用时**：2 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day16: CSV + JSON + 成绩系统持久化"
```

---

### Day 17：异常处理

🎯 **今日目标**：用户乱输入，程序也不能崩。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| `try / except` | 捕获异常 |
| `try / except / else` | 无异常时执行 else |
| `try / except / finally` | 无论是否异常都执行 finally |
| 常见异常类型 | `ValueError`、`TypeError`、`FileNotFoundError`、`ZeroDivisionError`、`KeyError`、`IndexError` |
| `except Exception as e:` | 获取异常信息 |
| 多重 except | 不同异常不同处理 |
| 自定义异常提示 | `raise ValueError("自定义消息")` |

✍️ **分步练习**

1. 写一个「安全除法」：用户输入两个数，除数为 0 时提示而非崩溃。
2. 写一个「安全文件读取」：文件不存在时提示，而非崩溃。
3. 写一个「安全字典查询」：key 不存在时返回默认值。
4. **任务：给所有之前的项目加异常保护**
   - BMI 计算器：身高体重不能为非数字或负数
   - 猜数字：输入必须是整数
   - 待办事项：删除不存在的任务编号时提示
   - 通讯录：查询不存在的联系人时提示
   - 成绩系统：所有数值输入加 try/except

📋 **自查清单**

- [ ] 能区分 5 种以上常见异常
- [ ] 知道 `except Exception` 会捕获几乎所有异常（慎用）
- [ ] 所有之前的项目加了异常处理后不会崩溃

⏱️ **参考用时**：2.5 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day17: 异常处理 — 所有项目加保护"
```

---

### Day 18：pytest 入门

🎯 **今日目标**：学会写测试，验证代码正确性。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| 为什么要测试 | 改代码后快速验证，防止引入 bug |
| `assert` | 断言，False 时抛出 AssertionError |
| pytest 安装 | `pip install pytest` |
| 测试函数命名 | `test_` 开头 |
| 测试文件命名 | `test_*.py` |
| `pytest` 命令 | 自动发现并运行测试 |
| 测试异常 | `with pytest.raises(ValueError):` |
| 参数化测试 | `@pytest.mark.parametrize`（了解即可） |

✍️ **分步练习**

1. 创建 `test_calculator.py`，为 day08 的 calculator 函数写测试。
2. 写一个故意失败的测试，看 pytest 的输出格式。
3. 测试一个会抛出异常的函数。
4. **任务：给成绩系统的统计函数写测试**
   - `test_average()`：测试平均分计算
   - `test_max_score()`：测试最高分
   - `test_failing_students()`：测试不及格筛选
   - `test_empty_list()`：测试空列表时是否合理处理
   - 运行 `pytest`，保证 5 个测试通过

📋 **自查清单**

- [ ] `pytest` 命令能正常运行
- [ ] 理解 assert 失败时 pytest 的输出
- [ ] 至少有 5 个测试通过

⏱️ **参考用时**：2 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day18: pytest 入门 + 5 个测试"
```

---

### Day 19：命令行参数

🎯 **今日目标**：写出能接收命令行参数的工具。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| `sys.argv` | 命令行参数列表，`sys.argv[0]` 是脚本名 |
| `argparse` | 标准库，定义参数、类型检查、帮助信息 |
| `ArgumentParser` | 创建解析器 |
| `add_argument` | 添加参数：位置参数 / 可选参数（`--`） |
| `type` 参数 | 自动类型转换 |
| `help` 参数 | 自动生成 `--help` 帮助信息 |

✍️ **分步练习**

1. 写一个 `greet.py`：`python greet.py 张三` → 输出"你好，张三"。
2. 用 `argparse` 改写，添加 `--uppercase` 选项输出大写。
3. 写一个 `add.py`：`python add.py 3 5` → 输出 8，输入非数字时提示。
4. **项目：命令行字数统计工具**
   - 运行：`python wc.py article.txt`
   - 输出：行数、单词数、字符数
   - 支持 `--lines` 只输出行数
   - 支持 `--help` 显示帮助
   - 文件不存在时给出友好提示

📋 **自查清单**

- [ ] 知道 `sys.argv` 和 `argparse` 的区别
- [ ] 能用 `--help` 自动生成帮助
- [ ] 字数统计工具 3 个选项都正常

⏱️ **参考用时**：2 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day19: 命令行参数 + 字数统计工具"
```

---

### Day 20：小型项目日

🎯 **今日目标**：综合运用文件、异常处理，写一个实用的工具。

📦 **项目：文件整理器**

功能：

1. 扫描指定文件夹。
2. 按文件扩展名分类：
   - 图片 → `images/`：`.jpg` `.jpeg` `.png` `.gif` `.bmp` `.svg`
   - 文档 → `docs/`：`.pdf` `.doc` `.docx` `.txt` `.md`
   - 表格 → `spreadsheets/`：`.csv` `.xlsx` `.xls`
   - 代码 → `code/`：`.py` `.js` `.html` `.css` `.java`
   - 压缩包 → `archives/`：`.zip` `.rar` `.tar.gz` `.7z`
   - 其他 → `others/`
3. 移动文件到对应子文件夹。
4. 输出整理报告：每个类别移动了多少文件。

分步实现：

1. 创建 `file_organizer/main.py`、`organizer.py`、`config.py`。
2. `config.py`：定义扩展名到分类的映射字典。
3. `organizer.py`：
   - `scan_directory(path)` → 返回文件列表
   - `classify_file(filename)` → 返回分类名
   - `organize(path)` → 执行整理
4. `main.py`：用 `argparse` 接收目标文件夹路径。
5. 异常处理：文件夹不存在、权限不足、文件被占用。
6. 日志输出：每个操作打印一条日志。

📋 **自查清单**

- [ ] 3 个文件正常导入
- [ ] 6 种文件类型能正确分类
- [ ] 不会覆盖同名文件（加数字后缀或跳过）
- [ ] 使用 `pathlib` 而非 `os.path`
- [ ] README 写了使用方法

⏱️ **参考用时**：3–4 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day20: 文件整理器完成"
```

---

### Day 21：复盘 + 测试 + Git 整理

🎯 **今日目标**：给文件整理器加测试，整理代码。

📋 **任务清单**

1. 给文件整理器写 5 个 pytest 测试。
2. 写 README。
3. 创建 GitHub 仓库，推送。
4. 每个功能点一个 commit（用 `git log` 检查）。
5. **尝试一次回滚**：`git revert` 或 `git reset`。

🔍 **常见坑点总结（第 3 周）**

| 坑 | 解释 |
|----|------|
| 文件编码 | Windows 默认 GBK，open 时最好指定 `utf-8` |
| `'w'` 模式会清空文件 | 追加用 `'a'` |
| `json.dump` vs `json.dumps` | 一个写文件，一个返回字符串 |
| `except` 捕获太宽 | `except Exception` 会吞掉 KeyboardInterrupt |
| `pathlib` vs `os.path` | 新代码优先用 `pathlib` |
| 测试函数没有 `assert` | 没有 assert 的测试永远通过，没有意义 |

📝 **复盘模板**（写在 day21/review.md）：

```markdown
# 第 3 周复盘

## 文件操作掌握情况
-

## 异常处理习惯养成
-

## 测试的价值体会
-

## 还想深入的方向
-
```

⏱️ **参考用时**：2 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day21: 第 3 周复盘 + 测试"
git tag week03
git push origin week03
```

---

## 第 4 周：面向对象、综合项目、工程习惯

**周目标**：进入"复杂 Python 编程"的起点。学会类与对象、项目结构、完整开发流程。

---

### Day 22：面向对象基础

🎯 **今日目标**：理解 class 和 object 的概念。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| `class` | 定义类 |
| `__init__` | 构造函数，`self` 指向实例 |
| 属性 | `self.name = name` |
| 方法 | `def method(self):` |
| `self` | 每个实例方法的第一个参数 |
| `__str__` / `__repr__` | 控制打印输出 |
| 类属性 vs 实例属性 | 类属性所有实例共享 |

✍️ **分步练习**

1. 写一个 `Student` 类：
   ```python
   class Student:
       def __init__(self, name):
           self.name = name
           self.scores = []

       def add_score(self, score):
           self.scores.append(score)

       def average(self):
           if not self.scores:
               return 0
           return sum(self.scores) / len(self.scores)
   ```
2. 创建 3 个 Student 实例，各添加 3 个成绩，打印平均分。
3. 添加 `__str__` 方法，打印学生信息。
4. 写一个 `Rectangle` 类：属性 width/height，方法 area/perimeter。
5. 写一个 `BankAccount` 类：属性 owner/balance，方法 deposit/withdraw（不能透支）。

📋 **自查清单**

- [ ] 能解释类（class）和实例（object）的关系
- [ ] 理解 `self` 是什么
- [ ] `__init__` 什么时候被调用
- [ ] 3 个类都能正常运行

⏱️ **参考用时**：2.5 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day22: 面向对象基础 — Student / Rectangle / BankAccount"
```

---

### Day 23：类的组合

🎯 **今日目标**：一个类调用另一个类，数据封装。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| 组合（Composition） | 一个类的属性是另一个类的实例 |
| 封装 | 数据和方法绑定在一起 |
| 方法拆分 | 复杂方法拆成多个小方法 |
| `@property` | 把方法当属性调用（了解即可） |

✍️ **分步练习**

1. 写一个 `Course` 类：属性 name、students 列表（Student 实例）。
2. `Course` 添加方法 `add_student`、`course_average`。
3. **任务：面向对象版学生成绩管理系统**
   - `Student` 类：存姓名和成绩
   - `GradeBook` 类：管理多个 Student，提供增删改查统计
   - `FileStorage` 类：负责 JSON 读写
   - `main.py` 中组合这 3 个类

📋 **自查清单**

- [ ] 理解"组合优于继承"的含义
- [ ] GradeBook 和 FileStorage 各司其职
- [ ] 数据能正确保存和恢复

⏱️ **参考用时**：2.5 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day23: 类组合 + 成绩系统 OOP 版"
```

---

### Day 24：项目结构进阶

🎯 **今日目标**：学会规范的 Python 项目目录结构。

📖 **学习内容**

| 概念 | 要点 |
|------|------|
| 推荐目录结构 | `src/`、`tests/`、`data/`、`README.md`、`.gitignore` |
| `.gitignore` | 排除 `__pycache__/`、`.venv/`、`.pytest_cache/`、`.vscode/` |
| `requirements.txt` | 列出项目依赖 |
| 虚拟环境 | `python -m venv .venv` |
| `pip freeze` | 导出已安装的包 |

✍️ **分步练习**

1. 创建标准项目结构：
   ```
   learning_manager/
     src/
       __init__.py
       main.py
       models.py
       storage.py
       services.py
       menu.py
     tests/
       __init__.py
       test_models.py
       test_services.py
     data/
       students.json
     README.md
     requirements.txt
     .gitignore
   ```
2. 创建虚拟环境并激活。
3. 安装 pytest：`pip install pytest`，写入 `requirements.txt`。
4. 确认 `pytest` 能从 `tests/` 目录运行。

📋 **自查清单**

- [ ] 目录结构符合规范
- [ ] `.gitignore` 至少排除 5 类文件
- [ ] 虚拟环境能正常激活
- [ ] `requirements.txt` 不为空

⏱️ **参考用时**：2 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day24: 项目结构 + 虚拟环境 + .gitignore"
```

---

### Day 25：综合项目设计

🎯 **今日目标**：把前 24 天所学整合进一个完整的项目。

📦 **项目：命令行学习管理系统**

功能要求：

1. **课程管理**：添加课程、查看课程列表、删除课程。
2. **任务管理**：在课程下添加学习任务（标题、是否完成、学习时长分钟）。
3. **标记完成**：标记某个任务为已完成。
4. **学习统计**：
   - 每日学习总时长
   - 每个课程的完成率（已完成任务数 / 总任务数）
   - 总学习时长
5. **搜索任务**：按关键字搜索任务。
6. **数据持久化**：保存到 JSON，启动时自动加载。

数据模型：

```json
{
    "courses": [
        {
            "name": "Python",
            "tasks": [
                {"title": "学函数", "done": true, "minutes": 60},
                {"title": "学类", "done": false, "minutes": 45}
            ]
        }
    ]
}
```

设计原则：

- 类设计：`Course`、`Task`、`LearningManager`、`FileStorage`
- 菜单系统：主菜单 → 课程菜单 → 任务菜单
- 所有输入加异常处理
- 数据修改后自动保存

⏱️ **参考用时**：2 小时（只做设计，不写代码；画菜单流程图，确定类的方法列表）

📝 **Git 提交**

```bash
git add .
git commit -m "day25: 综合项目设计文档"
```

---

### Day 26–27：综合项目开发

🎯 **两天目标**：把 Day 25 的设计变成代码。

📋 **最低交付标准**

- 至少 5 个 Python 文件
- 至少 3 个类（`Course`、`Task`、`LearningManager`、`FileStorage` 任选 3+）
- 至少 15 个函数/方法
- 至少 5 个 pytest 测试
- 至少 15 次 Git commit（开发过程中逐步提交）
- README 完整
- 程序可以反复运行，数据不丢失

📋 **分阶段开发计划**

**Day 26 上午**：搭骨架
- 创建所有文件
- 写 `Task` 和 `Course` 类
- 写 `FileStorage` 类（save / load）
- 写主菜单框架

**Day 26 下午**：填功能
- 课程增删查
- 任务增删查改
- 标记完成

**Day 27 上午**：加统计
- 每日学习时长
- 课程完成率
- 任务搜索

**Day 27 下午**：测试 + 完善
- 写 5 个 pytest 测试
- 全面测试异常输入
- 写 README

⏱️ **参考用时**：每天 4–5 小时，共 8–10 小时

📝 **Git 提交**（至少 15 次，例如）

```bash
git commit -m "feat: Task 和 Course 类"
git commit -m "feat: FileStorage 读写 JSON"
git commit -m "feat: 主菜单框架"
git commit -m "feat: 添加课程功能"
git commit -m "feat: 添加任务功能"
git commit -m "feat: 标记任务完成"
git commit -m "feat: 删除课程/任务"
git commit -m "feat: 每日学习统计"
git commit -m "feat: 课程完成率统计"
git commit -m "feat: 任务搜索"
git commit -m "fix: 空课程列表时异常处理"
git commit -m "test: 添加 Course 测试"
git commit -m "test: 添加 FileStorage 测试"
git commit -m "docs: 完成 README"
git commit -m "chore: 最终整理"
```

---

### Day 28：调试、重构、错误处理

🎯 **今日目标**：把代码从"能用"变成"好用"。

📋 **检查清单**

**错误处理**
- [ ] 所有 `input()` 都有 try/except
- [ ] 文件不存在时自动创建
- [ ] JSON 格式损坏时给出提示而非崩溃
- [ ] 空数据时统计函数不会报错（如除零）

**代码质量**
- [ ] 没有重复代码（相似逻辑抽成函数/方法）
- [ ] 函数命名统一（动词开头：`add_` `get_` `delete_` `show_`）
- [ ] 类职责清晰：一个类只有一个职责
- [ ] 所有 public 方法有 docstring

**测试覆盖**
- [ ] 所有核心函数有测试
- [ ] `pytest` 全部通过

🔧 **调试技巧速览**

| 技巧 | 用法 |
|------|------|
| `print()` 大法 | 在关键位置打印变量值 |
| `type()` 检查 | 确认变量类型 |
| `pprint` | 美观打印嵌套结构 |
| VS Code 断点 | 左侧点击红点，F5 调试 |
| 二分注释法 | 注释掉一半代码定位 bug |
| 橡皮鸭调试法 | 向一个物体逐行解释你的代码 |

⏱️ **参考用时**：3 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day28: 调试 + 重构 + 错误处理完善"
```

---

### Day 29：GitHub 项目发布

🎯 **今日目标**：把项目正式发布到 GitHub。

📋 **任务清单**

1. 创建 GitHub 仓库 `learning-manager-cli`。
2. 推送代码。
3. 写 README，包含：
   - 项目名称和简介
   - 功能列表
   - 技术栈
   - 如何运行
   - 如何测试
   - 学习总结
4. 打 tag：

```bash
git tag week04
git push origin week04
```

📄 **README 模板**

```markdown
# Learning Manager CLI

命令行学习管理系统，Python 一个月学习计划的收官项目。

## 功能

- 添加/删除课程
- 添加/删除学习任务
- 标记任务完成
- 记录学习时长
- 每日学习统计
- 课程完成率
- 任务关键字搜索
- JSON 数据持久化

## 技术栈

- Python 3.10+
- JSON
- pathlib
- pytest
- Git

## 如何运行

python src/main.py

## 如何测试

pytest

## 一个月学习收获

- 掌握了 Python 基础语法：变量、条件、循环、列表、字典
- 学会了函数拆分和模块导入
- 掌握了文件读写和 JSON 序列化
- 理解了面向对象编程的核心概念
- 学会了用 pytest 写测试
- 养成了用 Git 管理代码的习惯
- 完成了 4 个综合项目
```

⏱️ **参考用时**：1.5 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day29: GitHub 发布 + README 完善"
```

---

### Day 30：复盘日

🎯 **今日目标**：回顾一个月的学习，规划下一步。

📝 **复盘模板**（保存为 `REVIEW.md`）

```markdown
# Python 第一个月复盘

## 我完成了什么项目

1. 命令行工具箱（Week 1）— 整合了 4 个小工具
2. 学生成绩管理系统（Week 2）— 多文件项目
3. 文件整理器（Week 3）— 实用工具 + 命令行参数
4. 学习管理系统（Week 4）— OOP 综合项目

## 我掌握了什么语法

- [ ] 变量和数据类型
- [ ] 条件判断 if/elif/else
- [ ] 循环 for/while
- [ ] 列表（增删改查、切片、排序）
- [ ] 字典（嵌套、遍历）
- [ ] 函数（定义、参数、返回值、作用域）
- [ ] 模块和包（import、自定义模块）
- [ ] 字符串处理（split/join/strip/replace）
- [ ] 文件读写（open/with/pathlib）
- [ ] CSV 和 JSON
- [ ] 异常处理（try/except）
- [ ] pytest 测试
- [ ] 命令行参数（sys.argv/argparse）
- [ ] 面向对象（class/__init__/self/方法）
- [ ] 项目结构（src/tests/data）
- [ ] Git 版本管理
- [ ] 虚拟环境

## 我还不熟的地方

-

## 我遇到过哪些 bug（选出最难忘的 3 个）

1.
2.
3.

## 我如何用 Git 管理代码

-

## 下个月我要进入什么方向
-
```

⏱️ **参考用时**：1.5 小时

📝 **Git 提交**

```bash
git add .
git commit -m "day30: 一个月复盘"
git tag month01
git push origin month01
```

---

## 附录

### 推荐资源

| 资源 | 用途 | 链接 |
|------|------|------|
| Python 官方教程 | 系统学习 | docs.python.org/zh-cn/3/tutorial |
| Real Python | 深度文章 | realpython.com |
| W3Schools Python | 快速查询 | w3schools.com/python |
| Python 标准库文档 | 查模块用法 | docs.python.org/zh-cn/3/library |
| pytest 官方文档 | 测试入门 | docs.pytest.org |
| git - 简明指南 | Git 速查 | rogerdudler.github.io/git-guide/index.zh.html |

### 每天的学习节奏建议

1. **前 30 分钟**：读概念，看文档/教程，理解今天要学什么。
2. **中间 1–1.5 小时**：写代码，按分步练习一项一项做。**遇到不懂的先试 5 分钟，再查资料。**
3. **最后 30 分钟**：完成自查清单，写 Git commit，记录今天遇到的坑。

### 如果某天落后了怎么办

- 不要跳过练习直接看下一天。**写代码是学的唯一方式。**
- 周末的复盘日可以作为缓冲。
- 最关键不能跳的天：Day 1（环境）、Day 6（项目）、Day 12（模块）、Day 16（文件持久化）、Day 22（面向对象）、Day 26–27（综合项目）。
- 30 天只是一个参考节奏，35 天完成也很正常。
