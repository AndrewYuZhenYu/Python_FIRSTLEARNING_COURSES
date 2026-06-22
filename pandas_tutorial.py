# -*- coding: utf-8 -*-
"""
======================================================================
    Python 常用库教程 —— pandas 数据分析库详解（完整自学版）
    涵盖 pandas 核心功能，包含大量中文注释、原理说明、使用场景和示例代码
    安装：pip install pandas
======================================================================

【pandas 是什么？】
pandas 的名字来源于 "Panel Data"（面板数据）和 "Python Data Analysis" 的结合。
它是 Python 生态中最核心的数据分析库。你可以把它理解为"程序员的 Excel"——
它能让你用代码完成 Excel 中几乎所有的数据操作，而且更加高效、可重复。

【pandas 能做什么？】
  - 读取各种格式的数据（CSV、Excel、SQL、JSON、HTML...）
  - 数据清洗：处理缺失值、重复值、异常值
  - 数据筛选与过滤：按条件选取行和列
  - 数据分组聚合：按类别统计（类似 Excel 透视表）
  - 数据合并：多个表按键连接（类似 SQL JOIN）
  - 时间序列分析：日期数据的排序、重采样、移动平均
  - 数据导出：保存为 CSV、Excel 等格式

【pandas 的两个核心数据结构】
  1. Series  —— 一维序列（可以理解为一列数据，带标签的数组）
  2. DataFrame —— 二维表格（最核心、最常用的数据结构，行列都有标签）

【重要概念：索引（index）】
  pandas 最大的特色是"索引"。每一行和每一列都有标签（label），
  这些标签让你可以用名字（而不仅仅是位置）来访问数据。
  索引可以理解为 Excel 中的行号，但功能更强——可以自定义、可以重复、可以有层次。
"""

import pandas as pd
import numpy as np

# ═══════════════════════════════════════════════════════════════════════
#  第 1 节  Series（一维序列）
# ═══════════════════════════════════════════════════════════════════════
# Series 是 pandas 中最基本的一维数据结构，相当于"有标签的数组"。
# 它的两个核心属性：values（值）和 index（索引）。
# 你可以把 Series 想象成 Excel 中的一列，其中：
#   - 第一列（行号）是 index
#   - 第二列（数据）是 values

print("=" * 70)
print("第 1 节  Series（一维序列）")
print("=" * 70)

# ── 1.1 创建 Series ──
print()
print("── 1.1 创建 Series ──")

# 从列表创建 —— 索引默认为 0, 1, 2, ...
# 这是最简单的创建方式，适合数据天然有序的场景
s1 = pd.Series([10, 20, 30, 40])
print(f"从列表创建（默认索引 0,1,2,...）:")
print(s1)
print(f"  类型: {type(s1)}")
print(f"  值: {s1.values}")             # NumPy 数组
print(f"  索引: {s1.index}")            # RangeIndex
print()

# 自定义索引 —— 给每个值起一个有意义的"名字"
# 索引可以是数字、字符串、日期等任何可哈希的类型
# 为什么要自定义索引？因为数据通常有标识符（如商品 ID、日期、人名）
s2 = pd.Series([10, 20, 30], index=["a", "b", "c"])
print(f"自定义索引:")
print(s2)
print(f"  索引: {s2.index}")
print()

# 从字典创建 —— 键自动成为索引，值成为数据
# 这是实践中非常常用的方式，因为很多数据的自然形态就是键值对
s3 = pd.Series({"苹果": 5, "香蕉": 3, "橘子": 8})
print(f"从字典创建（键=索引，值=数据）:")
print(s3)
print()

# 指定数据类型（dtype 参数）
# 为什么要指定 dtype？为了节省内存或确保数据精度
# 常用的 dtype：int64, float64, bool, str, datetime64, category（分类）
s4 = pd.Series([1, 2, 3], dtype="float64")
print(f"指定 dtype='float64':")
print(s4)
print(f"  dtype: {s4.dtype}")
print()

# 使用标量值创建（所有元素相同的 Series）
# 适合创建初始值或占位数据
s5 = pd.Series(100, index=["x", "y", "z"])  # 所有值都是 100
print(f"标量创建（所有值相同）:")
print(s5)
print()

# 从 NumPy 数组创建
s6 = pd.Series(np.array([1.1, 2.2, 3.3]))
print(f"从 NumPy 数组创建:")
print(s6)
print()

# ── 1.2 访问 Series 数据 ──
print("── 1.2 访问 Series 数据 ──")

s = pd.Series([100, 200, 300, 400, 500], index=["x", "y", "z", "a", "b"])
print(f"原始 Series:")
print(s)
print()

# --- 按标签（索引名）访问 ---
# 使用 [] 并传入索引标签名
print("--- 按标签访问 ---")
print(f"s['x']: {s['x']}")                # 100（取单个值，返回标量）
print(f"s[['x', 'z']] 取多个标签:")        # 取多个值，返回 Series
print(s[['x', 'z']])

# --- 按位置访问 ---
# iloc = integer location，按 0-based 整数位置访问
# 语法：s.iloc[位置]，和 Python 列表索引行为一致
print("\n--- 按位置访问（iloc）---")
print(f"s.iloc[0]: {s.iloc[0]}")          # 100（第一个元素）
print(f"s.iloc[-1]: {s.iloc[-1]}")        # 500（最后一个元素）
print(f"s.iloc[1:3]:")                    # 按位置切片（不包含结束位置）
print(s.iloc[1:3])

# --- 标签切片（重要区别！）---
# 标签切片包含两端！这是初学者最容易混淆的地方
# Python 普通切片 [a:b] 不包含 b，但 pandas 标签切片 s['x':'z'] 包含 'z'
print("\n--- 标签切片（注意：包含两端！）---")
print(f"s['x':'z'] 标签切片（包含'z'）:")
print(s['x':'z'])                         # 包含 'x', 'y', 'z' 三个元素！

# --- 布尔索引（条件筛选）---
# 这是 pandas 中最强大的数据选择方式
# 原理：先生成一个布尔 Series（True/False），再用它筛选
print("\n--- 布尔索引 ---")
print(f"s > 200 的布尔结果:")
print(s > 200)                             # 一个全是 True/False 的 Series
print(f"\ns[s > 200] 筛选结果:")
print(s[s > 200])                         # 只保留 True 对应的行

# 多条件筛选（& 表示 and，| 表示 or，~ 表示 not）
# 注意：每个条件必须用括号括起来！因为 & 的优先级比 > 高
print(f"\ns[(s > 100) & (s < 500)]:")     # 大于 100 且小于 500
print(s[(s > 100) & (s < 500)])

# ── 1.3 Series 的基本属性和方法 ──
print()
print("── 1.3 Series 常用属性和方法 ──")

s = pd.Series([3, 1, 4, 1, 5, 9, 2, 6], index=list("abcdefgh"))
print(f"原始数据:")
print(s)
print()

# 基本属性
print(f"dtype（数据类型）: {s.dtype}")
print(f"size（元素个数）: {s.size}")
print(f"shape（形状）: {s.shape}")

# 统计方法 —— 直接对整个 Series 进行统计，无需循环
print(f"\ns.sum():   {s.sum()}")           # 总和
print(f"s.mean():  {s.mean():.2f}")        # 均值
print(f"s.median():{s.median()}")          # 中位数
print(f"s.max():   {s.max()}")             # 最大值
print(f"s.min():   {s.min()}")             # 最小值
print(f"s.std():   {s.std():.4f}")         # 标准差
print(f"s.var():   {s.var():.4f}")         # 方差

# describe() —— 一次性查看所有统计信息
print(f"\ns.describe() 统计摘要:")
print(s.describe())

# 排序
print(f"\ns.sort_values() 按值升序:")
print(s.sort_values())
print(f"\ns.sort_values(ascending=False) 按值降序:")
print(s.sort_values(ascending=False))

# 值计数（统计每个值出现的次数）—— 非常实用！
print(f"\ns.value_counts():")
print(s.value_counts())

# ── 1.4 向量化运算（Series 的效率核心）──
print()
print("── 1.4 Series 向量化运算 ──")
# 向量化运算意味着对整个 Series 的每个元素同时执行同一个操作
# 不需要写 for 循环！底层由 NumPy 的 C 代码高效执行
# 这是 pandas 比纯 Python 循环快几十到几百倍的根本原因

s = pd.Series([1, 2, 3, 4, 5])
print(f"原始: {s.values}")
print(f"s + 10:  {list(s + 10)}")          # 每个元素加 10
print(f"s * 2:   {list(s * 2)}")           # 每个元素乘 2
print(f"s ** 2:  {list(s ** 2)}")          # 每个元素平方
print(f"s > 2:   {list(s > 2)}")           # 比较运算也向量化了

# 两个 Series 之间运算
s1 = pd.Series([1, 2, 3])
s2 = pd.Series([10, 20, 30])
print(f"\ns1 + s2: {list(s1 + s2)}")        # [11, 22, 33] 逐元素相加

# 注意：不同索引的 Series 运算会自动对齐（aligned by index）
# 这是 pandas 的独有特性，非常重要！
s_a = pd.Series([1, 2, 3], index=["a", "b", "c"])
s_b = pd.Series([10, 20, 30], index=["a", "c", "d"])
print(f"\n不同索引的 Series 相加（自动对齐，缺失值填 NaN）:")
print(s_a + s_b)  # a:11, b:NaN, c:23, d:NaN


# ═══════════════════════════════════════════════════════════════════════
#  第 2 节  DataFrame（二维表格）—— pandas 最核心的数据结构
# ═══════════════════════════════════════════════════════════════════════
# DataFrame 可以理解为一个"增强版的 Excel 工作表"：
#   - 每列可以有不同的数据类型（int、float、str、datetime 等）
#   - 行和列都有标签（index 和 columns）
#   - 支持 SQL 式的查询、分组、连接操作
#   - 底层数据存储在 NumPy 数组中，运算高效
# 在日常工作中，DataFrame 占了 pandas 用量的 95% 以上

print()
print("=" * 70)
print("第 2 节  DataFrame（二维表格）")
print("=" * 70)

# ── 2.1 创建 DataFrame ──
print()
print("── 2.1 创建 DataFrame ──")

# 方式1：从字典创建 —— 最常用！
# 每个 key 变成列名，每个 value（列表）变成该列的数据
# 各列的长度必须相同，否则会报错
df1 = pd.DataFrame({
    "姓名": ["张三", "李四", "王五"],
    "年龄": [25, 30, 28],
    "城市": ["北京", "上海", "广州"],
})
print(f"从字典创建（每列等长）:")
print(df1)
print(f"  每列数据类型:\n{df1.dtypes}")
print()

# 方式2：从列表字典创建 —— 每行是一个字典
# 适合 JSON 数据的导入场景
df2 = pd.DataFrame([
    {"name": "Alice", "score": 85, "city": "北京"},
    {"name": "Bob", "score": 92, "city": "上海"},
    {"name": "Charlie", "score": 78, "city": "广州"},
])
print(f"从列表字典创建（每行一个 dict）:")
print(df2)
print()

# 方式3：从 NumPy 数组创建 —— 适合模拟数据和科学计算
df3 = pd.DataFrame(
    np.random.randn(4, 3),              # 4行3列的随机数（标准正态分布）
    columns=["温度", "湿度", "风速"],    # 自定义列名
    index=["北京", "上海", "广州", "深圳"],  # 自定义行标签
)
print(f"从 NumPy 数组创建:")
print(df3)
print()

# 方式4：指定数据类型 —— 用 columns 参数定义列结构
df4 = pd.DataFrame(columns=["ID", "名称", "价格"])
print(f"创建空 DataFrame（只有列结构，用于后续填充）:")
print(df4)
print(f"  shape: {df4.shape}")           # (0, 3) —— 0 行 3 列
print()

# ── 2.2 查看 DataFrame 的基本信息 ──
print("── 2.2 查看 DataFrame 的基本信息 ──")
# 拿到一个陌生的 DataFrame，首先要"看看"数据长什么样
# 以下方法是你日常数据分析的"第一步"

print(f"df1.shape  （行列数）: {df1.shape}")
print(f"df1.columns（列名列表）: {list(df1.columns)}")
print(f"df1.index  （行索引列表）: {list(df1.index)}")
print(f"df1.size   （总元素数）: {df1.size}")
print()

# head(n) —— 查看前 n 行，默认 5 行
# 大数据集的第一件事：df.head() 看一眼数据长什么样
print(f"df1.head(2) 前两行:")
print(df1.head(2))
print()

# tail(n) —— 查看后 n 行
print(f"df1.tail(1) 最后一行:")
print(df1.tail(1))
print()

# info() —— 最全面的数据概况
# 会显示：列数、列名、非空值数量、每列的数据类型、内存占用
# 特别重要：可以看到哪些列有缺失值（非空值数量 != 总行数）
print("df1.info():")
df1.info()
print()

# describe() —— 数值列的统计摘要
# 输出：count（非空数量）、mean（均值）、std（标准差）、
#       min、25%（Q1）、50%（中位数）、75%（Q3）、max
# 仅对数值列生效，非数值列自动跳过
print("describe() 统计摘要:")
print(df1.describe())
print()

# values —— 获取底层的 NumPy 数组
# 当你需要用 NumPy 的函数处理 DataFrame 数据时使用
print(f"df1.values 底层数组:")
print(df1.values)
print(f"  类型: {type(df1.values)}")  # numpy.ndarray

# ── 2.3 选择列 ──
print()
print("── 2.3 选择列 ──")

df = pd.DataFrame({
    "姓名": ["张三", "李四", "王五", "赵六"],
    "年龄": [25, 30, 28, 35],
    "分数": [85, 92, 78, 88],
    "城市": ["北京", "上海", "广州", "深圳"],
})
print(f"原始 DataFrame:")
print(df)
print()

# 选择单列 —— 返回 Series
# 这是最常用的操作之一
print("--- 选择单列 ---")
print(f"df['姓名'] 返回 Series:")
print(df["姓名"])
print(f"  类型: {type(df['姓名'])}")      # pandas.core.series.Series
print()

# 选择多列 —— 返回 DataFrame（用双层方括号 [[]])
# 注意：单括号 df['A'] 返回 Series，双括号 df[['A']] 返回 DataFrame
print("--- 选择多列 ---")
print(f"df[['姓名', '分数']] 返回 DataFrame:")
print(df[["姓名", "分数"]])
print(f"  类型: {type(df[['姓名', '分数']])}")  # pandas.core.frame.DataFrame
print()

# 用点语法选择单列 —— df.列名
# 优点：IDE 会提供自动补全
# 缺点：列名必须是合法的 Python 变量名（不能有空格、特殊字符等）
#       当列名和 DataFrame 的方法名冲突时会出问题（如 df.count）
print(f"df.姓名（点语法，仅限合法变量名）:")
print(df.姓名)
print()

# ── 2.4 选择行 —— loc 和 iloc ──
# loc 和 iloc 是 pandas 中最重要的两个选择器，必须熟练掌握
# loc：按标签（label），即按照 index 的值来选
#   - 语法：df.loc[行标签, 列标签]
#   - 切片包含两端！
# iloc：按整数位置（integer location）
#   - 语法：df.iloc[行位置, 列位置]
#   - 切片不包含结束位置（和 Python 行为一致）
# 记忆技巧：loc = label, iloc = integer

print()
print("── 2.4 选择行 —— loc 和 iloc ──")

# 先用更有意义的索引
df_idx = df.set_index("姓名")  # 把"姓名"列设为行索引
print(f"将'姓名'设为索引后的 DataFrame:")
print(df_idx)
print()

# --- loc[] 按标签选择 ---
print("--- loc[] 按标签 ---")
print(f"df_idx.loc['李四'] 单行:")
print(df_idx.loc["李四"])
print()
print(f"df_idx.loc['张三':'王五'] 标签切片（包含王五）:")
print(df_idx.loc["张三":"王五"])
print()
# loc 同时选择行和列
print(f"df_idx.loc['李四', '分数'] 指定行+列: {df_idx.loc['李四', '分数']}")
print(f"df_idx.loc[:, ['年龄', '分数']] 所有行的指定列:")
print(df_idx.loc[:, ["年龄", "分数"]])
print()

# --- iloc[] 按位置选择 ---
print("--- iloc[] 按位置 ---")
print(f"df_idx.iloc[1] 第2行:")
print(df_idx.iloc[1])
print()
print(f"df_idx.iloc[0:2] 前2行（不含第3行）:")
print(df_idx.iloc[0:2])
print()
# iloc 同时选择行和列
print(f"df_idx.iloc[1, 1] 第2行第2列: {df_idx.iloc[1, 1]}")

# ── 2.5 布尔索引（条件筛选）—— 最实用的数据筛选方式 ──
print()
print("── 2.5 布尔索引（条件筛选）──")
# 布尔索引的原理：先生成一个全是 True/False 的 Series，
# 然后用这个布尔 Series 去筛选 DataFrame 的行
# 这是 pandas 中最常用的数据筛选方式，类似 SQL 的 WHERE 子句

# 恢复原始 DataFrame
print(f"数据:")
print(df)
print()

# 单条件筛选
print(f"df[df['分数'] >= 85]  分数>=85 的行:")
print(df[df["分数"] >= 85])
print()

# 多条件筛选 —— 使用 & (与)、| (或)、~ (非)
# 关键：每个条件必须用括号括起来！否则 Python 的运算符优先级会导致错误
# 错误写法：df[df['年龄'] > 25 & df['分数'] > 80]  ← 会报错！
# 正确写法：df[(df['年龄'] > 25) & (df['分数'] > 80)]
print(f"df[(df['年龄'] > 25) & (df['分数'] > 80)]  年龄>25 且 分数>80:")
print(df[(df["年龄"] > 25) & (df["分数"] > 80)])
print()

print(f"df[(df['年龄'] < 28) | (df['分数'] > 90)]  年龄<28 或 分数>90:")
print(df[(df["年龄"] < 28) | (df["分数"] > 90)])
print()
print(f"df[~(df['年龄'] > 30)]  年龄不大于30（即 <=30）:")
print(df[~(df["年龄"] > 30)])
print()

# isin() —— 检查某个列的值是否在指定的列表中
# 等价于 SQL 的 WHERE column IN (...)
print(f"df[df['城市'].isin(['上海', '深圳'])]  城市是'上海'或'深圳':")
print(df[df["城市"].isin(["上海", "深圳"])])
print()

# between() —— 检查值是否在某个区间内（包含两端）
print(f"df[df['年龄'].between(25, 30)]  年龄在 25-30 之间:")
print(df[df["年龄"].between(25, 30)])
print()

# query() —— 用字符串表达式筛选（语法更接近自然语言）
# 优点：嵌套条件多时比布尔索引更易读
# 缺点：底层用 eval，极端情况有性能开销
print(f"df.query('年龄 > 25 and 分数 >= 85'):")
print(df.query("年龄 > 25 and 分数 >= 85"))


# ═══════════════════════════════════════════════════════════════════════
#  第 3 节  数据修改与操作
# ═══════════════════════════════════════════════════════════════════════
# 数据处理中 80% 的时间都在做"数据清洗"——修改列、处理缺失值、去重等
# 以下操作是日常工作中使用频率最高的

print()
print("=" * 70)
print("第 3 节  数据修改与操作")
print("=" * 70)

df = pd.DataFrame({
    "姓名": ["张三", "李四", "王五"],
    "分数": [85, 92, 78],
})
print(f"原始数据:")
print(df)
print()

# ── 3.1 添加新列 ──
print("── 3.1 添加新列 ──")
# 添加新列非常简单，就像给字典添加新的 key 一样
# df['新列名'] = 值

# 方式1：赋标量值（所有行相同）
df["及格"] = df["分数"] >= 80     # 布尔 Series
print(f"添加'及格'列后:")
print(df)
print()

# 方式2：赋列表（长度必须匹配）
df["等级"] = ["B", "A", "C"]
print(f"添加'等级'列后:")
print(df)
print()

# ── 3.2 修改已有列 ──
print("── 3.2 修改已有列 ──")

# 向量化修改：对整列同时操作
df["分数"] = df["分数"] + 5       # 给每个人加 5 分
print(f"每人加5分后:")
print(df)
print()

# apply() —— 对列的每个元素应用自定义函数
# 这是最灵活的列操作方式，可以对每个值执行任意复杂逻辑
# 注意：如果逻辑简单，优先用向量化运算（如 df['a'] * 2），比 apply 快
df["评价"] = df["分数"].apply(
    lambda x: "优秀" if x >= 90 else ("良好" if x >= 80 else "需努力")
)
print(f"apply() 生成'评价'列:")
print(df)
print()

# ── 3.3 assign() —— 函数式地添加列 ──
# assign() 返回一个新的 DataFrame，不会修改原 DataFrame
# 适合方法链（method chaining）的编程风格
df2 = df.assign(
    额外加分=df["分数"] + 10,
    是否优秀=df["分数"] >= 90,
)
print(f"assign() 同时添加多列（返回新 DataFrame）:")
print(df2)
print()

# ── 3.4 添加行 ──
print("── 3.4 添加行 ──")
# pandas 不推荐频繁地逐行添加数据（性能差）
# 批量添加用 concat()，单行添加用 loc

# 用 concat 追加新行
new_row = pd.DataFrame([{"姓名": "赵六", "分数": 88}])
df = pd.concat([df, new_row], ignore_index=True)
print(f"concat 追加新行后:")
print(df)
print()

# 用 loc 在末尾添加行
df.loc[len(df)] = ["钱七", 95, True, "A", "优秀"]
print(f"loc 追加新行后:")
print(df)
print()

# ── 3.5 删除行/列 ──
print("── 3.5 删除行/列 ──")

# drop() —— 删除行或列（轴参数 axis=0 为行，axis=1 为列）
# 默认 axis=0，即删除行
# drop() 默认返回新 DataFrame，不修改原数据（inplace=False）
df_dropped = df.drop([0, 2])    # 删除索引为 0 和 2 的行
print(f"drop 第0和第2行后:")
print(df_dropped)
print()

# drop() 删除列
df_dropped_col = df.drop(columns=["及格", "等级", "评价"])
print(f"drop 列后:")
print(df_dropped_col)
print()

# 布尔索引反向删除
df = df[df["姓名"] != "王五"]  # 删除王五所在的行
print(f"布尔索引删除王五后:")
print(df)
print()

# ── 3.6 排序 ──
print("── 3.6 排序 ──")

# sort_values() —— 按值排序
# by 参数指定排序的列，ascending 控制升降序
df_sorted = df.sort_values("分数", ascending=False)
print(f"按分数降序排列:")
print(df_sorted)
print()

# 多列排序
df_multi = pd.DataFrame({
    "班级": ["A", "A", "B", "B", "A"],
    "姓名": ["张三", "李四", "王五", "赵六", "钱七"],
    "成绩": [85, 92, 78, 88, 90],
})
print(f"多列排序示例数据:")
print(df_multi)
print()

# 先按班级升序，同班级内按成绩降序
df_multi_sorted = df_multi.sort_values(["班级", "成绩"], ascending=[True, False])
print(f"先班级升序、再成绩降序:")
print(df_multi_sorted)
print()

# sort_index() —— 按索引排序
# 当你把日期、ID 等作为索引时，按索引排序很常用
df_idx_sorted = df_multi_sorted.sort_index(ascending=False)
print(f"按索引降序:")
print(df_idx_sorted)
print()

# ── 3.7 重命名 ──
print("── 3.7 重命名 ──")

df_rename = pd.DataFrame({"姓名": ["张三"], "年龄": [18]})
print(f"原始: {list(df_rename.columns)}")

# rename() 重命名列或索引
df_rename = df_rename.rename(columns={"姓名": "名字", "年龄": "岁数"})
print(f"rename 后: {list(df_rename.columns)}")
print()

# ── 3.8 重置索引 ──
print("── 3.8 重置索引 ──")
# 很多操作（如 drop、排序）后索引会变得不连续
# reset_index() 让索引重新从 0 开始编号
df_reset = df_sorted.reset_index(drop=True)   # drop=True 不保留旧索引
print(f"reset_index 后（连续索引）:")
print(df_reset)
print()

# set_index() —— 设置某列为新的行索引
# 常用场景：将日期列、ID 列设为索引，方便后续筛选和查询
df_for_index = pd.DataFrame({
    "日期": ["2024-01", "2024-02", "2024-03"],
    "销量": [100, 150, 120],
})
df_indexed = df_for_index.set_index("日期")
print(f"set_index('日期') 后:")
print(df_indexed)
print(f"索引: {list(df_indexed.index)}")


# ═══════════════════════════════════════════════════════════════════════
#  第 4 节  缺失值处理
# ═══════════════════════════════════════════════════════════════════════
# 真实世界的数据几乎总是有缺失值的——传感器坏了、用户没填、数据融合导致空值
# pandas 用 NaN（Not a Number）表示缺失值

print()
print("=" * 70)
print("第 4 节  缺失值处理")
print("=" * 70)

# 创建含缺失值的数据
df = pd.DataFrame({
    "姓名": ["张三", "李四", "王五", "赵六", "钱七"],
    "年龄": [25, np.nan, 28, np.nan, 32],
    "分数": [85, 92, np.nan, 88, np.nan],
    "城市": ["北京", None, "广州", np.nan, "上海"],
})
print(f"含缺失值的数据（NaN 和 None 在 pandas 中都会被转为 NaN）:")
print(df)
print()

# ── 4.1 检测缺失值 ──
print("── 4.1 检测缺失值 ──")

# isna() / isnull() —— 检查每个元素是否为 NaN（两者完全等价）
print(f"df.isna() 缺失值矩阵:")
print(df.isna())
print()

# 每列的缺失值数量 —— 非常实用！
print(f"df.isna().sum() 每列缺失数:")
print(df.isna().sum())
print()

# 每行的缺失值数量
print(f"df.isna().sum(axis=1) 每行缺失数:")
print(df.isna().sum(axis=1))
print()

# notna() —— isna() 的反向检查（元素不是缺失值）
print(f"df['年龄'].notna() 年龄列非缺失:")
print(df["年龄"].notna())
print()

# 找出存在缺失值的行
print(f"df[df['年龄'].isna()] 年龄缺失的行:")
print(df[df["年龄"].isna()])
print()

# ── 4.2 处理缺失值的策略 ──
print("── 4.2 处理缺失值 ──")

# 策略1：删除包含缺失值的行 —— dropna()
# how='any'（默认）：任意列有缺失就删除
# how='all'：所有列都缺失才删除
# subset 参数：只检查指定列的缺失
print(f"dropna() 删除任何列有NaN的行:")
print(df.dropna())
print()

print(f"dropna(subset=['年龄']) 只检查'年龄'列:")
print(df.dropna(subset=["年龄"]))
print()

# 策略2：填充缺失值 —— fillna()
# 这是更常用的策略，因为删除会损失数据

# 用常量填充
print(f"fillna(0) 填0:")
print(df.fillna(0))
print()

# 用列的统计量填充（均值、中位数、众数）
# 这是最合理的填充方式之一
df_filled = df.copy()
df_filled["年龄"] = df_filled["年龄"].fillna(df_filled["年龄"].mean())
df_filled["分数"] = df_filled["分数"].fillna(df_filled["分数"].median())
print(f"年龄用均值填充，分数用中位数填充:")
print(df_filled)
print()

# 用前一个/后一个值填充 —— ffill() / bfill()
# ffill = forward fill（用前面的值填充，即"向下填充"）
# bfill = backward fill（用后面的值填充，即"向上填充"）
# 特别适合时间序列数据（如上一条观测代替缺失值）
print(f"ffill() 用前一行的值填充:")
print(df.ffill())
print()

print(f"bfill() 用后一行的值填充:")
print(df.bfill())
print()


# ═══════════════════════════════════════════════════════════════════════
#  第 5 节  分组聚合 groupby —— pandas 最强大的功能
# ═══════════════════════════════════════════════════════════════════════
# groupby 遵循 H.Split-Apply-Combine" 模式：
#   1. Split（分组）：按某个条件将数据分成多个组
#   2. Apply（应用）：对每个组独立执行某个操作（求和、求均值等）
#   3. Combine（合并）：将所有组的结果汇总成一个新表
# 这等价于 SQL 中的 GROUP BY 语句，但功能更灵活

print()
print("=" * 70)
print("第 5 节  分组聚合 groupby")
print("=" * 70)

# 创建示例数据
df = pd.DataFrame({
    "部门":   ["销售", "销售", "技术", "技术", "技术", "人事"],
    "员工":   ["张三", "李四", "王五", "赵六", "钱七", "孙八"],
    "工资":   [8000,  7500,  12000,  15000,  13000,  9000],
    "年龄":   [25,    28,    30,     35,     32,     27],
    "绩效分": [88,    92,    95,     90,     85,     78],
})
print(f"员工数据:")
print(df)
print()

# ── 5.1 基本分组 ──
print("── 5.1 基本分组 ──")

# groupby() 本身不会做任何计算，它返回一个"分组对象"
grouped = df.groupby("部门")
print(f"groupby('部门') 返回分组对象: {type(grouped)}")
print()

# 查看分组（遍历 groupby 对象）
print("各组的名称和数据:")
for name, group in grouped:
    print(f"--- 部门: {name} ---")
    print(group)
    print(f"    共 {len(group)} 人")
print()

# ── 5.2 聚合操作 ──
print("── 5.2 聚合操作 ──")

# 分组求和 —— 每个部门的工资总和
print(f"grouped['工资'].sum() 各部门工资总额:")
print(grouped["工资"].sum())
print()

# 分组求均值
print(f"grouped['工资'].mean() 各部门平均工资:")
print(grouped["工资"].mean())
print()

# 同时应用多个聚合函数 —— agg()
print(f"agg(['count', 'sum', 'mean', 'max', 'min']) 多函数统计:")
print(grouped["工资"].agg(["count", "sum", "mean", "max", "min"]))
print()

# 对不同的列应用不同的聚合函数 —— 最灵活的用法！
result = df.groupby("部门").agg({
    "工资": ["sum", "mean"],      # 对工资列求总和和均值
    "年龄": ["mean", "max"],       # 对年龄列求均值和最大值
    "绩效分": "mean",               # 对绩效分列只求均值
})
print(f"不同列不同聚合函数:")
print(result)
print()

# ── 5.3 transform() —— 保留原始行数 ──
print("── 5.3 transform() —— 保留原始形状 ──")
# agg() 会"压缩"数据（每个组只剩一行），transform() 保持原始行数
# 用途：给每一行添加对应组的统计值（如组均值、组排名）

# 添加部门平均工资列（每行都能看到自己部门平均是多少）
df["部门均薪"] = df.groupby("部门")["工资"].transform("mean")
print(f"添加'部门均薪'列:")
print(df[["员工", "部门", "工资", "部门均薪"]])
print()

# 添加组内排名（每个员工在自己部门的工资排名）
df["工资排名(部门内)"] = df.groupby("部门")["工资"].transform(
    "rank", ascending=False
).astype(int)
print(f"添加部门内工资排名:")
print(df[["员工", "部门", "工资", "工资排名(部门内)"]])
print()

# ── 5.4 filter() —— 按组筛选 ──
print("── 5.4 filter() —— 按组筛选 ──")

# 只保留人数 >= 2 的部门
filtered = df.groupby("部门").filter(lambda g: len(g) >= 2)
print(f"filter(人数>=2) 保留的部门:")
print(filtered[["员工", "部门", "工资"]])
print()


# ═══════════════════════════════════════════════════════════════════════
#  第 6 节  数据合并 —— 类似 SQL 的 JOIN
# ═══════════════════════════════════════════════════════════════════════
# 在数据分析中，经常需要将多个表"拼接"在一起
# pandas 提供了三种主要的合并方式：merge、join、concat

print()
print("=" * 70)
print("第 6 节  数据合并 merge / join / concat")
print("=" * 70)

# ── 6.1 merge() —— 表连接 ──
print()
print("── 6.1 merge() —— 类似 SQL JOIN ──")
# merge() 根据一个或多个公共列将两个 DataFrame 连接起来
# 这是最常用的表合并方式，几乎等价于 SQL 的各种 JOIN

employees = pd.DataFrame({
    "员工ID": [1, 2, 3, 4],
    "姓名": ["张三", "李四", "王五", "赵六"],
})
salaries = pd.DataFrame({
    "员工ID": [1, 2, 3, 5],
    "工资": [8000, 7500, 12000, 10000],
})

print(f"员工表:")
print(employees)
print()
print(f"工资表:")
print(salaries)
print()

# 四种连接方式的详解：

# 1. inner join（内连接）—— 只保留两个表都有的键
# 结果中只有员工ID为 1、2、3 的人（两边都有）
# 员工4 在工资表中没有记录，员工5 在员工表中没有记录，都被丢弃
print("--- inner join（内连接）: 只保留两表都有的 key ---")
inner = pd.merge(employees, salaries, on="员工ID", how="inner")
print(inner)
print(f"  结果行数: {len(inner)}")  # 3 行
print()

# 2. left join（左连接）—— 保留左表的全部行
# 员工4 在工资表中没有数据，工资显示为 NaN
print("--- left join（左连接）: 保留左表所有行 ---")
left = pd.merge(employees, salaries, on="员工ID", how="left")
print(left)
print(f"  结果行数: {len(left)}")    # 4 行（保留了员工4，工资为 NaN）
print()

# 3. right join（右连接）—— 保留右表的全部行
# 员工5 在员工表中没有数据，姓名显示为 NaN
print("--- right join（右连接）: 保留右表所有行 ---")
right = pd.merge(employees, salaries, on="员工ID", how="right")
print(right)
print(f"  结果行数: {len(right)}")   # 4 行（保留了员工5，姓名为 NaN）
print()

# 4. outer join（外连接）—— 保留两个表的所有行
# 缺失的数据用 NaN 填充
print("--- outer join（外连接）: 保留所有行 ---")
outer = pd.merge(employees, salaries, on="员工ID", how="outer")
print(outer)
print(f"  结果行数: {len(outer)}")   # 5 行（包括了员工4和员工5）
print()

# merge() 的进阶参数：
#   on=多个列：当 key 由多个列组成时使用
#   left_on/right_on：两表的主键列名不同时使用
#   suffixes：当两表有同名的非主键列时，给它们加后缀区分
print("--- 列名不同的连接 ---")
employees2 = pd.DataFrame({
    "emp_id": [1, 2, 3],
    "emp_name": ["张三", "李四", "王五"],
})
salaries2 = pd.DataFrame({
    "staff_id": [1, 2, 3],
    "salary": [8000, 7500, 12000],
})
merged_diff = pd.merge(employees2, salaries2,
                       left_on="emp_id", right_on="staff_id")
print(merged_diff)
print()

# ── 6.2 concat() —— 纵向/横向拼接 ──
print("── 6.2 concat() 拼接 ──")
# merge 是"根据键连接"，concat 是"直接堆叠"
# concat 不关心键的匹配，只是把数据"摞在一起"或"并排放"

df_a = pd.DataFrame({
    "姓名": ["张三", "李四"],
    "分数": [85, 92],
})
df_b = pd.DataFrame({
    "姓名": ["王五", "赵六"],
    "分数": [78, 88],
})
print(f"表A:")
print(df_a)
print(f"\n表B:")
print(df_b)
print()

# 纵向拼接（axis=0，默认）—— 追加行
# 列名必须匹配！不匹配的列会用 NaN 填充
vertical = pd.concat([df_a, df_b], axis=0, ignore_index=True)
print(f"纵向拼接（axis=0，追加行）:")
print(vertical)
print()

# 横向拼接（axis=1）—— 追加列
# 行索引必须匹配！不匹配的行会用 NaN 填充
df_c = pd.DataFrame({
    "城市": ["北京", "上海"],
    "年龄": [25, 30],
})
horizontal = pd.concat([df_a, df_c], axis=1)
print(f"横向拼接（axis=1，追加列）:")
print(horizontal)


# ═══════════════════════════════════════════════════════════════════════
#  第 7 节  数据透视表 pivot_table
# ═══════════════════════════════════════════════════════════════════════
# 数据透视表类似 Excel 的透视表功能，能够快速将"长数据"转为"宽表格"
# 常用于制作交叉统计表、销售汇总表等

print()
print("=" * 70)
print("第 7 节  数据透视表 pivot_table")
print("=" * 70)

# 创建销售数据
df = pd.DataFrame({
    "日期":   ["2024-01", "2024-01", "2024-02", "2024-02", "2024-01", "2024-02"],
    "产品":   ["苹果",    "香蕉",    "苹果",    "香蕉",    "苹果",    "香蕉"],
    "地区":   ["华北",    "华北",    "华北",    "华北",    "华南",    "华南"],
    "销量":   [100,      150,      120,      180,      90,       200],
    "收入":   [500,      300,      600,      360,      450,      400],
})
print(f"原始销售明细数据（长格式）:")
print(df)
print()

# 数据透视表：地区为行，产品为列，销量总和为值
pivot = pd.pivot_table(
    df,
    values="销量",          # 要汇总的值
    index="地区",           # 行标签（透视表的"行头"）
    columns="产品",         # 列标签（透视表的"列头"）
    aggfunc="sum",          # 聚合函数（sum, mean, count, max, min 等）
    fill_value=0,           # 缺失值填充为 0
)
print(f"透视表：行=地区，列=产品，值=销量 sum")
print(pivot)
print()

# 带总计的透视表
pivot_margins = pd.pivot_table(
    df,
    values="销量",
    index="地区",
    columns="产品",
    aggfunc="sum",
    fill_value=0,
    margins=True,           # 添加"总计"行列
    margins_name="合计",     # 自定义总计名称
)
print(f"带总计的透视表:")
print(pivot_margins)
print()

# ── 7.2 melt() —— 宽表变长表（逆透视）──
print("── 7.2 melt() 宽表变长表 ──")
# melt 是 pivot_table 的逆操作
# 将"宽格式"（每列是一个指标）转为"长格式"（每行是一个观测）

df_wide = pd.DataFrame({
    "姓名": ["张三", "李四"],
    "语文": [85, 92],
    "数学": [78, 88],
    "英语": [90, 85],
})
print(f"宽表（每科一列）:")
print(df_wide)
print()

# melt：指定 id_vars（保持不动的列），其余列"融化"成行
df_long = pd.melt(
    df_wide,
    id_vars=["姓名"],          # 固定列（类似于"主键"）
    var_name="科目",            # 原来的列名变成新列"科目"
    value_name="分数",          # 原来的值变成新列"分数"
)
print(f"长表（每行是一个科目的成绩）:")
print(df_long)
print()


# ═══════════════════════════════════════════════════════════════════════
#  第 8 节  时间序列处理
# ═══════════════════════════════════════════════════════════════════════
# 时间序列是金融、气象、运维等领域最常见的数据类型
# pandas 的时间序列功能是所有数据分析工具中最强大的

print()
print("=" * 70)
print("第 8 节  时间序列处理")
print("=" * 70)

# ── 8.1 创建日期 ──
print()
print("── 8.1 创建日期 ──")

# pd.to_datetime() —— 将字符串转为 datetime 类型
dates = pd.to_datetime(["2024-01-01", "2024-02-01", "2024-03-01"])
print(f"pd.to_datetime() 转换结果: {list(dates)}")
print(f"  dtype: {dates.dtype}")  # datetime64[ns]
print()

# pd.date_range() —— 生成连续的日期范围
# 这是创建时间序列索引的必备函数
print("date_range 创建日期:")
dr1 = pd.date_range("2024-01-01", periods=7, freq="D")
print(f"  7天（freq='D'）: {list(dr1)}")

dr2 = pd.date_range("2024-01-01", periods=5, freq="W")
print(f"  5周（freq='W'）: {list(dr2)}")

dr3 = pd.date_range("2024-01-01", "2024-06-30", freq="MS")
print(f"  每月1号（freq='MS' Month Start）:")
print(f"    {list(dr3)}")

# 频率别名：D(天) W(周) M(月末) MS(月初) Q(季末) QS(季初) Y(年末) H(小时) T/min(分钟) S(秒)
print()

# ── 8.2 时间序列操作 ──
print("── 8.2 时间序列操作 ──")

# 创建以日期为索引的 DataFrame
dates = pd.date_range("2024-01-01", periods=10, freq="D")
df = pd.DataFrame({
    "销量": [120, 135, 140, 128, 145, 150, 148, 160, 155, 165],
}, index=dates)
print(f"时间序列数据:")
print(df)
print()

# 日期切片 —— 可以用字符串直接索引！
print(f"df['2024-01-03':'2024-01-07'] 日期切片:")
print(df["2024-01-03":"2024-01-07"])
print(f"df.loc['2024-01'] 整个1月:")
print(df.loc["2024-01"])
print()

# ── 8.3 重采样 resample() —— 改变数据频率 ──
print("── 8.3 重采样 resample ──")
# resample 类似 groupby，但分组依据是时间
# 语法：df.resample('频率').聚合函数()

print(f"按2天聚合求和:")
print(df.resample("2D").sum())       # 每2天统计一次
print()
print(f"按2天聚合求均值:")
print(df.resample("2D").mean())
print(f"\n按周聚合（sum）:")
print(df.resample("W").sum())
print()

# ── 8.4 滚动窗口 rolling() —— 移动平均 ──
print("── 8.4 滚动窗口 rolling ──")
# rolling 在时间序列上创建一个"滑动窗口"
# 最经典的用法：计算移动平均线（如 7 日均线）

df["3日移动均量"] = df["销量"].rolling(window=3).mean()
df["5日移动均量"] = df["销量"].rolling(window=5).mean()
print(f"添加移动平均线:")
print(df)
print()
# 注意前 window-1 行是 NaN，因为数据不够


# ═══════════════════════════════════════════════════════════════════════
#  第 9 节  文件读写
# ═══════════════════════════════════════════════════════════════════════

print()
print("=" * 70)
print("第 9 节  文件读写")
print("=" * 70)

# ── 9.1 CSV 读写 ──
print()
print("── 9.1 CSV 读写 ──")
# CSV 是最通用的数据交换格式，几乎所有工具都支持

# 写入
df = pd.DataFrame({
    "姓名": ["张三", "李四", "王五"],
    "年龄": [25, 30, 28],
    "分数": [85, 92, 78],
})
# index=False：不把行索引写入文件（通常不需要）
# encoding='utf-8-sig'：Excel 可以正确识别中文
df.to_csv("demo.csv", index=False, encoding="utf-8-sig")
print("已写入 demo.csv")

# 读取
df_read = pd.read_csv("demo.csv")
print(f"读取 demo.csv ({df_read.shape[0]} 行, {df_read.shape[1]} 列):")
print(df_read)
print()

# pd.read_csv() 的常用参数（处理各种格式的 CSV）：
#   sep=','         列分隔符（默认逗号，有的 CSV 用制表符 \t）
#   encoding='utf-8'文件编码
#   header=0         第几行作为列名（默认第1行，None 表示没有列名）
#   index_col=None   第几列作为行索引
#   usecols=None     只读取指定的列（传入列名列表，节省内存）
#   nrows=None       只读取前 n 行（预览大文件时非常有用）
#   dtype=None       指定列的数据类型（如 {'ID': 'str'} 防止前导零丢失）
#   parse_dates=False  是否自动解析日期列
#   chunksize=None   分块读取（超大文件必须用这个，每次读 N 行）

# ── 9.2 Excel 读写 ──
print("── 9.2 Excel 读写 ──")
print("需要安装 openpyxl: pip install openpyxl")
print("需要安装 xlrd:    pip install xlrd（读取旧版 .xls）")
print()
# df.to_excel("demo.xlsx", index=False, sheet_name="员工表")
# df = pd.read_excel("demo.xlsx", sheet_name="员工表")
# pd.read_excel("file.xlsx", sheet_name=None)  # 读取所有 Sheet，返回字典

import os
os.remove("demo.csv")
print("（已清理 demo.csv）")


# ═══════════════════════════════════════════════════════════════════════
#  第 10 节  常用技巧与实战套路
# ═══════════════════════════════════════════════════════════════════════

print()
print("=" * 70)
print("第 10 节  常用技巧与实战套路")
print("=" * 70)

# ── 10.1 去重 ──
print()
print("── 10.1 去重 ──")

df_dup = pd.DataFrame({
    "名字": ["张三", "李四", "张三", "王五"],
    "分数": [85, 92, 85, 78],
})
print(f"含重复数据:")
print(df_dup)
print()

# drop_duplicates() 去重
print(f"完全重复的行去重:")
print(df_dup.drop_duplicates())
print()

# 按指定列去重（保留第一个出现）
print(f"按'名字'去重（保留第一次出现）:")
print(df_dup.drop_duplicates(subset=["名字"], keep="first"))
print()

# keep='last' 保留最后一个，keep=False 删除所有重复
print(f"按'名字'去重（保留最后一次出现）:")
print(df_dup.drop_duplicates(subset=["名字"], keep="last"))
print()

# ── 10.2 value_counts() & nunique() ──
print("── 10.2 频次统计 ──")

df_text = pd.DataFrame({
    "班级": ["A", "B", "A", "C", "A", "B"],
    "等级": ["优秀", "良好", "中等", "良好", "优秀", "中等"],
})
print(f"数据:")
print(df_text)
print()

# value_counts() —— 统计每个值出现次数
print(f"value_counts() 班级分布:")
print(df_text["班级"].value_counts())
print()

# normalize=True 返回比例
print(f"value_counts(normalize=True) 比例:")
print(df_text["班级"].value_counts(normalize=True))
print()

# nunique() —— 唯一值数量
print(f"nunique() 唯一班级数: {df_text['班级'].nunique()}")
print()

# ── 10.3 字符串列的操作 ──
print("── 10.3 字符串列操作（str 访问器）──")
# .str 访问器让你对整列字符串执行 Python 字符串方法

df_str = pd.DataFrame({
    "名称": [" 张三 ", "李四", "WANG WU"],
    "邮箱": ["abc@qq.com", "xyz@163.com", "test@gmail.com"],
})
print(f"数据:")
print(df_str)
print()

# 常用的 .str 方法
print(f"str.strip() 去除空白: '{df_str['名称'].str.strip().values}'")
print(f"str.lower() 转小写:   '{df_str['名称'].str.lower().values}'")
print(f"str.len() 长度:        {df_str['名称'].str.len().values}")

# str.contains() —— 检查是否包含子串
print(f"str.contains('163') 邮箱含163: {list(df_str['邮箱'].str.contains('163'))}")

# str.split() —— 按分隔符分割（返回列的列表）
print(f"str.split('@') 按@分割:")
print(df_str["邮箱"].str.split("@"))

# str.extract() —— 用正则表达式提取子串
print(f"str.extract('@(.*)') 提取域名:")
print(df_str["邮箱"].str.extract(r"@(.*)"))
print()

# ── 10.4 cut() / qcut() —— 数据分箱 ──
print("── 10.4 数据分箱 ──")
# 将连续数值转换为分类标签

scores = pd.Series([55, 65, 75, 85, 95, 45, 72, 88, 60])

# cut() 按指定区间分箱（等宽分箱）
bins = [0, 60, 70, 80, 90, 100]
labels = ["不及格", "及格", "中等", "良好", "优秀"]
result_cut = pd.cut(scores, bins=bins, labels=labels, include_lowest=True)
print(f"cut() 按分数段分箱:")
print(pd.DataFrame({"原始分": scores, "等级": result_cut}))
print()

# qcut() 按数量分箱（等频分箱，每个箱子数量相同）
result_qcut = pd.qcut(scores, q=3, labels=["低", "中", "高"])
print(f"qcut() 按数量等分（3组）:")
print(pd.DataFrame({"原始分": scores, "分档": result_qcut}))
print()

# ── 10.5 跨行/跨列运算 ──
print("── 10.5 跨行跨列运算 ──")

df_math = pd.DataFrame({
    "语文": [85, 92, 78],
    "数学": [90, 88, 82],
    "英语": [88, 95, 75],
})
print(f"学生成绩:")
print(df_math)
print()

# axis=1 表示按行操作（对每一行求结果）
df_math["总分"] = df_math.sum(axis=1)
df_math["平均分"] = df_math.mean(axis=1).round(1)
df_math["最高分"] = df_math.max(axis=1)
df_math["最低分"] = df_math.min(axis=1)
print(f"添加按行计算（axis=1）的汇总列:")
print(df_math)
print()

# axis=0 表示按列操作（对每一列求结果，这是默认行为）
print(f"按列（axis=0）求平均分:")
print(df_math.mean(axis=0))
print()

# idxmax / idxmin —— 返回最大值/最小值的索引（行标签或列标签）
print(f"总分最高的行标签: {df_math['总分'].idxmax()}")

# ── 10.6 条件替换 ──
print()
print("── 10.6 条件替换 ──")

s = pd.Series([1, 2, 3, 4, 5])
print(f"原始: {s.values}")

# where() —— 保留满足条件的值，不满足的替换
print(f"where(>=3, 0):  {s.where(s >= 3, other=0).values}")

# mask() —— where() 的反向
print(f"mask(>=3, 0):   {s.mask(s >= 3, other=0).values}")

# clip() —— 截断值到区间
print(f"clip(2, 4):     {s.clip(lower=2, upper=4).values}")
print()

# ── 10.7 map / apply / applymap 的区别（重要！）──
print("── 10.7 map/apply/applymap 的区别 ──")
# 这三个方法非常容易混淆，以下是清晰的区分：
#   - map()：Series 专用，对每个元素应用函数或字典映射
#   - apply()：DataFrame 和 Series 都可用，
#       对 Series：同 map，对每个元素
#       对 DataFrame：对每列或每行应用函数
#   - applymap()：DataFrame 专用，对每个单元格逐个应用函数

s_map = pd.Series(["a", "b", "c"])
# map 可以用字典做值映射（最常用！）
mapping = {"a": "苹果", "b": "香蕉", "c": "橘子"}
print(f"map() 字典映射: {list(s_map.map(mapping))}")
print(f"map() 函数映射: {list(s_map.map(lambda x: x.upper()))}")
print()

# 实用案例：用 map 给分类数据打标签
df_map = pd.DataFrame({
    "性别代码": [1, 2, 1, 2, 1, 2],
    "成绩": [85, 92, 78, 88, 90, 76],
})
gender_map = {1: "男", 2: "女"}
df_map["性别"] = df_map["性别代码"].map(gender_map)
print(f"map() 打标签:")
print(df_map)

print()
print("=" * 70)
print("                     pandas 教程结束")
print("=" * 70)
print("""
【pandas 学习路线建议】

  第一阶段（基础操作，建议 3-5 天）：
    - DataFrame 的创建和查看（head, info, describe, shape）
    - 列选择和行选择（loc, iloc, 布尔索引）
    - 基本的数据修改（添加列、排序、重命名）

  第二阶段（数据处理核心，建议 5-7 天）：
    - 缺失值处理（isna, fillna, dropna）
    - 分组聚合 groupby（agg, transform, filter）
    - 数据合并（merge, concat）
    - apply / map 的应用

  第三阶段（进阶技巧，建议 3-5 天）：
    - 时间序列（resample, rolling, shift）
    - 数据透视表（pivot_table, melt）
    - 字符串操作（str 访问器）
    - 多层索引（MultiIndex）

  学习资源推荐：
    - 官方文档：pandas.pydata.org/docs/
    - 官方 Cookbook：pandas.pydata.org/docs/user_guide/cookbook.html
    - 实战练习平台：Kaggle（kaggle.com）上的数据分析竞赛
    - 书籍推荐：《利用 Python 进行数据分析（Python for Data Analysis）》

  核心心法：
    - 多用向量化操作，少用 for 循环
    - 拿到数据先 head()、info()、describe()
    - 布尔索引是最强大的筛选工具
    - groupby + agg 能解决 80% 的统计需求
""")
