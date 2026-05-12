# Day 1 学习笔记

> 日期：2026-05-12
> 教材：《Python编程从入门到实践》第 2 章

---

## 一、Git 命令速查

### 基础操作

```bash
git status                        # 查看仓库当前状态（最常用）
git add 文件名                    # 把文件放到待提交区（staging）
git commit -m "提交信息"          # 提交一版，-m 后面写说明（一定要带 -m！）
git log                           # 查看提交历史
git log --oneline                 # 简洁版，每行一条
```

### 对比差异

```bash
git diff                          # 工作区 vs staging（还没 add 的改动）
git diff --staged                 # staging vs 上次提交
```

### 撤销和回滚

```bash
git checkout -- 文件名             # 撤销工作区的修改（还没 add 时用）
git reset HEAD 文件名              # 把文件从 staging 区移出来（已 add 但没 commit）
git reset --soft HEAD~1           # 撤销最近一次 commit，保留文件改动
git reset --hard HEAD~1           # 撤销最近一次 commit，文件也回到之前的样子（慎用）
```

### 注意

- `git commit` 不带 `-m` 会进入 Vim 编辑器，按 `Esc` → `:q!` → 回车退出
- 命令选项用两个短横线 `--oneline`，不是中文破折号
- LF / CRLF 警告是 Windows 换行符问题，不影响学习

---

## 二、变量

```python
message = "hello world"    # 变量赋值
print(message)             # 打印变量
message = "hello python"   # 变量可以重新赋值
```

- 变量名规则：字母、数字、下划线组成，不能以数字开头
- 区分大小写：`name` 和 `Name` 是两个变量

---

## 三、四种基本数据类型

| 类型 | 英文 | 示例 | 说明 |
|------|------|------|------|
| 整数 | `int` | `42`, `-5`, `0` | 没有小数点的数字 |
| 浮点数 | `float` | `3.14`, `-0.5` | 带小数点的数字 |
| 字符串 | `str` | `"hello"`, `"42"` | 引号包着的内容 |
| 布尔值 | `bool` | `True`, `False` | 表示真/假 |

### type() 查看类型

```python
print(type(42))        # <class 'int'>
print(type(3.14))      # <class 'float'>
print(type("hello"))   # <class 'str'>
print(type(True))      # <class 'bool'>
```

### 布尔值要点

- 比较运算产生布尔值：`10 > 5` → `True`，`3 == 4` → `False`
- 值为 False 的情况：`0`, `""`（空字符串）, `None`
- 其他值都是 True

---

## 四、字符串方法

```python
name = "li tonghe"

name.title()          # 首字母大写 → "Li Tonghe"
name.upper()          # 全大写 → "LI TONGHE"
name.lower()          # 全小写 → "li tonghe"
```

### 字符串拼接

```python
firstname = "li"
lastname = "tonghe"
fullname = firstname + " " + lastname    # 用 + 拼接
```

### 制表符和换行符

```python
print("\tpython")                    # \t = Tab 缩进
print("languages:\n\tPython\n\tC")   # \n = 换行，\t = 缩进
```

### 删除空白

```python
text = "Python "
text.rstrip()                        # 去掉右边空格
text = text.rstrip()                 # 结果回存到变量
```

---

## 五、f-string 格式化字符串

```python
name = "albert einstein"
message = f"{name} said hello"       # f 开头，花括号放变量
print(message)

age = 16
print(f"Today I am {age + 1}")       # 花括号里可以放表达式

# 保留小数
price = 12.3456
print(f"价格是 {price:.2f} 元")      # → "12.35 元"
```

---

## 六、input() 交互输入

```python
name = input("请输入你的名字：")      # input 永远返回字符串
print(f"hello {name}!")

# 转成数字才能做数学运算
age = int(input("请输入年龄："))       # 转整数
price = float(input("请输入价格："))   # 转浮点数
```

---

## 七、类型转换

```python
str(42)        # "42"      — int → str
int("42")      # 42        — str → int
float("3.14")  # 3.14      — str → float
```

常见错误：`"Happy" + 16` → TypeError
正确：`"Happy " + str(16)`

---

## 八、数学运算符

| 运算符 | 含义 | 示例 | 结果 |
|--------|------|------|------|
| `+` | 加 | `5 + 3` | `8` |
| `-` | 减 | `5 - 3` | `2` |
| `*` | 乘 | `5 * 3` | `15` |
| `/` | 除 | `10 / 3` | `3.333...`（float） |
| `//` | 整数除法 | `10 // 3` | `3`（int）⚠️ 容易错 |
| `%` | 取余 | `10 % 3` | `1` |
| `**` | 幂运算 | `2 ** 3` | `8` |

⚠️ **`//` 结果是 int，不是 float**

---

## 九、print() 高级用法

```python
print(5+3, 2**3, 16//2, sep="\n")    # sep 控制分隔符，默认空格
```

---

## 十、len() 函数

```python
name = "jack"
print(len(name))        # 4（字符个数，空格也算）
```

---

## 十一、摄氏/华氏温度转换

```python
# 华氏度 → 摄氏度
F = float(input("请输入华氏度："))
C = (F - 32) * 5 / 9
print(f"{F}°F = {C:.1f}°C")

# 摄氏度 → 华氏度
C = float(input("请输入摄氏温度："))
F = C * 9 / 5 + 32
print(f"{C}°C = {F:.2f}°F")
```

---

## 十二、常见报错速查

| 报错 | 原因 | 解决 |
|------|------|------|
| `TypeError: unsupported operand type(s) for -: 'str' and 'int'` | 字符串不能直接做数学运算 | 用 `int()` / `float()` 转换 |
| `TypeError: can only concatenate str (not "int") to str` | 字符串和数字不能直接拼接 | 用 `str()` 转成字符串 |
| `NameError: name 'xxx' is not defined` | 变量名拼写错了或没定义 | 检查拼写 |

---

## 十三、今天容易错的地方

1. **`10 // 3` 结果是 int（3），不是 float（3.0）** — 整数除法永远返回整数
2. **年份用 `int()` 不用 `float()`** — 避免出现 `26.0` 而不是 `26`
3. **f-string 保留小数用 `{变量:.2f}`** — 不加不会自动保留两位
4. **`input()` 返回的一律是字符串** — 做数学运算前必须手动转换类型
5. **`git commit` 必须带 `-m`** — 否则会卡进 Vim 编辑器
