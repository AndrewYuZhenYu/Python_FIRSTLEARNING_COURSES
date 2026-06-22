# -*- coding: utf-8 -*-
"""
======================================================================
    Python 常用库教程 —— NumPy 数值计算库详解（完整自学版）
    涵盖 NumPy 核心功能，包含大量中文注释、原理说明和示例代码
    安装：pip install numpy

【NumPy 是什么？】
NumPy（Numerical Python）是 Python 科学计算的基石。它提供了一个高性能的
多维数组对象（ndarray），以及大量数学运算工具。
几乎所有其他数据科学库（pandas、scipy、scikit-learn、matplotlib）都建立在
NumPy 之上。可以说，不学 NumPy，就理解不了 Python 数据科学的底层逻辑。

【为什么需要 NumPy？Python 自带的列表不好吗？】
Python 列表有两大问题：
  1. 速度慢：列表的元素是 Python 对象，每次运算都要类型检查、函数调用
  2. 内存大：列表存储的是对象的引用（指针），实际数据分散在内存各处
NumPy 的解决：
  1. 速度快：数组元素都是同类型的 C 语言数据类型，在 C 层面直接运算
  2. 内存小：数据在内存中连续存放，没有对象开销，CPU 缓存命中率高
  3. 功能强：内置广播机制、切片、花式索引等高级操作

【数值对比】100 万个整数的 Python 列表占用约 28MB，NumPy int64 数组仅 8MB。
======================================================================
"""

import numpy as np
import time

# ═══════════════════════════════════════════════════════════════════════
#  第 1 节  创建数组（ndarray）
# ═══════════════════════════════════════════════════════════════════════
# ndarray（N-dimensional array）是 NumPy 的核心数据类型
# 它是一个同质（所有元素类型相同）的多维数组
# 对比 Python 列表：列表是异质的，可以混合存放 int、str 等
# NumPy 数组是同质的，所有元素必须是同一类型（如全是 int64 或全是 float64）

print("=" * 70)
print("第 1 节  创建数组（ndarray）")
print("=" * 70)

# ── 1.1 从 Python 列表创建 ──
print()
print("── 1.1 从 Python 列表创建 ──")

# np.array() 是最基础的创建函数
# 将 Python 列表（或嵌套列表）转换为 NumPy 数组

# 一维数组
arr1 = np.array([1, 2, 3, 4, 5])
print(f"一维数组:")
print(f"  值: {arr1}")
print(f"  类型: {type(arr1)}")              # <class 'numpy.ndarray'>
print(f"  dtype（每个元素的类型）: {arr1.dtype}")
print(f"  shape（形状）: {arr1.shape}")      # (5,)
print(f"  ndim（维度数）: {arr1.ndim}")      # 1
print(f"  size（元素总数）: {arr1.size}")    # 5

# 二维数组（矩阵）
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print(f"\n二维数组:")
print(arr2)
print(f"  shape: {arr2.shape}")              # (2, 3) —— 2行3列
print(f"  ndim: {arr2.ndim}")                # 2

# 三维数组
arr3 = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(f"\n三维数组 shape: {arr3.shape}")     # (2, 2, 2)
# 理解 shape：(最外层, 中间层, 最内层) 即 (2组, 每组2行, 每行2列)

# 指定数据类型
# 默认情况下 np.array() 会推断类型，自动选择能容纳所有值的最小类型
arr_int = np.array([1, 2, 3], dtype="float64")
print(f"\n指定 dtype='float64': {arr_int}, dtype={arr_int.dtype}")

# ── 1.2 快速创建数组的函数 ──
# 实践中很少用 np.array() 手动输入，更多是用这些快速创建函数
print()
print("── 1.2 快速创建数组 ──")

# zeros —— 全 0 数组（内存高效，元素在 C 层面初始化为 0）
print(f"np.zeros(5)         全零数组: {np.zeros(5)}")
print(f"np.zeros((2, 3))   全零矩阵:\n{np.zeros((2, 3))}")

# ones —— 全 1 数组
print(f"\nnp.ones(5)         全一数组: {np.ones(5)}")

# full —— 填充指定的值
print(f"np.full((2, 3), 7.5) 填充指定值:\n{np.full((2, 3), 7.5)}")

# eye —— 单位矩阵（对角线为 1，其余为 0，在线性代数中非常重要）
print(f"\nnp.eye(3) 单位矩阵（对角线=1）:")
print(np.eye(3))

# diag —— 从一维数组创建对角矩阵
print(f"\nnp.diag([1, 2, 3]) 对角矩阵:")
print(np.diag([1, 2, 3]))

# empty —— 创建"空的"数组（不初始化，内容随机，但速度最快）
# 适用于后续一定会覆盖所有元素的情况
print(f"\nnp.empty(3) 未初始化数组（内容随机）: {np.empty(3)}")

# ── 1.3 创建数值序列 ──
print()
print("── 1.3 创建数值序列 ──")

# arange(start, stop, step) —— 不包含 stop（和 range 行为一致）
# 注意：由于浮点数精度，arange 生成的浮点数可能不精确
#       需要精确的浮点数序列时用 linspace
print(f"np.arange(10):       {np.arange(10)}")         # [0,1,...,9]
print(f"np.arange(2, 10, 2): {np.arange(2, 10, 2)}")   # [2,4,6,8]

# linspace(start, stop, num) —— 生成 num 个等距点，包含 stop
# 这是生成等距数列的推荐方式（尤其是浮点数）
# 用途：画图时的 x 轴坐标、机器学习中的参数网格
print(f"\nnp.linspace(0, 1, 5):   {np.linspace(0, 1, 5)}")
print(f"np.linspace(0, 10, 6):  {np.linspace(0, 10, 6)}")
print(f"np.linspace(0, 2*np.pi, 10): 圆周上的10个等距点")

# 为什么浮点数序列要用 linspace 而不是 arange？
# arange(0, 1, 0.1) 可能因为精度问题产生意外的元素数量
# linspace(0, 1, 10) 总是精确生成 10 个点
print(f"\nnp.arange(0, 1, 0.1) 结果不确定（浮点误差）: {np.arange(0, 1, 0.1)}")
print(f"np.linspace(0, 0.9, 10) 结果精确: {np.linspace(0, 0.9, 10)}")

# ── 1.4 随机数组 ──
print()
print("── 1.4 随机数组 ──")

# 设置随机种子 —— 确保每次运行产生相同的"随机"数
# 这对于调试和论文复现至关重要
np.random.seed(42)

# rand —— 生成 [0, 1) 均匀分布的随机数
print(f"np.random.rand(5)   [0,1)均匀分布: {np.random.rand(5)}")
print(f"np.random.rand(2,3) 2x3矩阵:\n{np.random.rand(2, 3)}")

# randn —— 生成标准正态分布（均值0，标准差1）的随机数
print(f"\nnp.random.randn(5)   标准正态分布: {np.random.randn(5)}")

# randint —— 生成随机整数
print(f"np.random.randint(0, 10, 5)  [0,10)随机整数: {np.random.randint(0, 10, 5)}")

# choice —— 从给定序列中随机抽取
print(f"np.random.choice(['A','B','C'], 5) 随机抽样: {np.random.choice(['A', 'B', 'C'], 5)}")

# shuffle —— 原地打乱数组
arr_shuffle = np.arange(10)
np.random.shuffle(arr_shuffle)
print(f"np.random.shuffle([0..9]): {arr_shuffle}")


# ═══════════════════════════════════════════════════════════════════════
#  第 2 节  数组的属性、索引和形状操作
# ═══════════════════════════════════════════════════════════════════════

print()
print("=" * 70)
print("第 2 节  属性和索引")
print("=" * 70)

arr = np.array([[1, 2, 3], [4, 5, 6]])
print(f"示例数组:")
print(arr)
print()

# ── 2.1 基本属性 ──
print("── 2.1 基本属性 ──")
print(f"shape   形状: {arr.shape}")          # (2, 3) —— 元组，第一维=行，第二维=列
print(f"ndim    维度数: {arr.ndim}")         # 2
print(f"size    元素总数: {arr.size}")       # 6
print(f"dtype   元素类型: {arr.dtype}")      # int64 —— 64位有符号整数
print(f"itemsize 每元素字节: {arr.itemsize}") # 8 字节
print(f"nbytes  总字节数: {arr.nbytes}")     # 48 字节 (= 6 * 8)

# 理解 dtype 的意义：不同的 dtype 占用不同内存
# int8   → 1 字节，范围 [-128, 127]，适合存储年龄、等级等小数值
# int32  → 4 字节，范围 [-2^31, 2^31-1]，适合大部分整数场景
# float32 → 4 字节，约 7 位有效数字，适合神经网络训练（省显存）
# float64 → 8 字节，约 16 位有效数字，Python float 的默认类型
print()

# ── 2.2 索引和切片 ──
print("── 2.2 索引和切片 ──")
# NumPy 的索引规则和 Python 列表类似，但功能更强大
# 关键区别：NumPy 切片返回的是"视图"而非"副本"（后面会详细说明）

arr = np.arange(12).reshape(3, 4)  # reshape 改变形状，元素按行排列
# reshape(3,4)：12 个元素变成 3 行 4 列，按行填充
# 0  1  2  3
# 4  5  6  7
# 8  9  10 11
print(f"3x4 数组:")
print(arr)
print()

# 基本索引
print(f"arr[1, 2]  第2行第3列: {arr[1, 2]}")        # 6
print(f"arr[-1, -1]  最后一行最后一列: {arr[-1, -1]}")  # 11

# 行切片
print(f"\narr[0, :]  第1行全部列: {arr[0, :]}")
print(f"arr[0]  省略列索引也取整行: {arr[0]}")
print(f"arr[:2]  前两行: \n{arr[:2]}")

# 列切片
print(f"\narr[:, 1]  取第2列所有行: {arr[:, 1]}")
print(f"arr[:, 1:3]  取第2-3列所有行:\n{arr[:, 1:3]}")

# 混合索引
print(f"\narr[1:, :2]  第2行起的前2列:\n{arr[1:, :2]}")

# 花式索引（fancy indexing）—— 用整数列表或数组指定不连续的行/列
print(f"\narr[[0, 2]]  取第1行和第3行:\n{arr[[0, 2]]}")
print(f"arr[[0, 2, 1]]  按指定顺序取行:\n{arr[[0, 2, 1]]}")

# 布尔索引 —— 基于条件筛选
print(f"\narr[arr > 5]  大于5的所有元素: {arr[arr > 5]}")
print(f"arr[arr % 2 == 0]  所有偶数: {arr[arr % 2 == 0]}")

# 布尔索引组合
print(f"arr[(arr > 3) & (arr < 8)]  大于3小于8:\n{arr[(arr > 3) & (arr < 8)]}")

# ── 2.3 形状操作 ──
print()
print("── 2.3 形状操作 ──")

arr = np.arange(12)
print(f"原始一维数组: {arr}")

# reshape —— 改变形状，但元素总数必须相同！
# 返回视图（view），不复制数据
reshaped = arr.reshape(3, 4)
print(f"reshape(3, 4):\n{reshaped}")
print(f"  修改 reshape 会影响原数组吗？验证中...")
reshaped[0, 0] = 999
print(f"  修改 reshaped[0,0]=999 后，arr[0] = {arr[0]}")
print(f"  → 是的！reshape 默认返回视图，修改会互相影响")

# -1 自动推断 —— reshape 最实用的技巧
arr = np.arange(12)
print(f"\nreshape(-1, 4) 自动算行数:\n{arr.reshape(-1, 4)}")     # 12/4=3 行
print(f"reshape(2, -1) 自动算列数:\n{arr.reshape(2, -1)}")       # 12/2=6 列
print(f"reshape(-1) 展平为1维: {arr.reshape(-1)}")

# ravel() / flatten() —— 展平（变回一维）
# ravel()  返回视图（推荐，修改会影响原数组，但不需要复制数据）
# flatten()返回副本（安全，但多一次复制操作）
arr = np.array([[1, 2], [3, 4]])
print(f"\n原始:\n{arr}")
print(f"ravel(): {arr.ravel()}")
print(f"flatten(): {arr.flatten()}")

# 验证视图 vs 副本
flat_view = arr.ravel()
flat_copy = arr.flatten()
flat_view[0] = 999
print(f"修改 ravel() 视图后原数组:\n{arr}")     # arr[0,0] 变成了 999
flat_copy[0] = 777
print(f"修改 flatten() 副本后原数组:\n{arr}")    # 不变

# transpose() —— 转置（行变列，列变行）
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(f"\n原数组 shape={arr.shape}:")
print(arr)
print(f"转置 shape={arr.T.shape}:")
print(arr.T)

# newaxis —— 增加维度（广播时的利器）
arr = np.array([1, 2, 3])  # shape=(3,)
print(f"\n原始 arr shape={arr.shape}")
print(f"arr[:, np.newaxis] shape={arr[:, np.newaxis].shape}")  # (3, 1)
print(f"arr[np.newaxis, :] shape={arr[np.newaxis, :].shape}")  # (1, 3)

# ── 2.4 拼接和分割 ──
print()
print("── 2.4 拼接和分割 ──")

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(f"a:\n{a}")
print(f"b:\n{b}")

# 拼接
print(f"\nvstack 垂直堆叠（按行，axis=0）:\n{np.vstack([a, b])}")
print(f"hstack 水平堆叠（按列，axis=1）:\n{np.hstack([a, b])}")
print(f"concatenate([a,b], axis=0) 同 vstack:\n{np.concatenate([a, b], axis=0)}")
print(f"concatenate([a,b], axis=1) 同 hstack:\n{np.concatenate([a, b], axis=1)}")

# 分割 —— 把大数组切成小数组
arr = np.arange(9)
print(f"\n原始: {arr}")
print(f"split(arr, 3) 均分3份: {np.split(arr, 3)}")
# hsplit, vsplit 分别按列、行分割


# ═══════════════════════════════════════════════════════════════════════
#  第 3 节  向量化运算 —— NumPy 性能的核心
# ═══════════════════════════════════════════════════════════════════════
# 向量化运算意味着操作直接作用于整个数组而不是单一元素
# 底层的 C 语言循环比 Python 的 for 循环快 10-100 倍
# 这是 NumPy 存在的根本原因！

print()
print("=" * 70)
print("第 3 节  向量化运算")
print("=" * 70)

arr = np.array([1, 2, 3, 4, 5])
print(f"arr = {arr}")

# ── 3.1 数组与标量的运算 ──
print()
print("── 3.1 数组与标量运算 ──")
print(f"arr + 10:  {arr + 10}")          # 每个元素加 10
print(f"arr - 1:   {arr - 1}")
print(f"arr * 2:   {arr * 2}")
print(f"arr / 2:   {arr / 2}")
print(f"arr ** 2:  {arr ** 2}")          # 平方
print(f"arr % 3:   {arr % 3}")           # 取余
print(f"arr // 3:  {arr // 3}")          # 整除
print(f"1 / arr:   {1 / arr}")           # 每个元素的倒数

# ── 3.2 数组与数组的逐元素运算 ──
print()
print("── 3.2 数组间逐元素运算 ──")
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(f"a = {a}, b = {b}")
print(f"a + b: {a + b}")                # [5, 7, 9]
print(f"a * b: {a * b}")                # [4, 10, 18]  逐元素乘！
# 注意：a * b 不是矩阵乘法！只是逐元素相乘
# 矩阵乘法用 a @ b 或 np.dot(a, b)

# ── 3.3 比较运算 ──
print()
print("── 3.3 比较运算 ──")
print(f"arr > 2:   {arr > 2}")          # 返回布尔数组
print(f"arr == 3:  {arr == 3}")
print(f"arr != 3:  {arr != 3}")

# 比较运算的结果常用于条件筛选
print(f"arr[arr > 2]: {arr[arr > 2]}")   # 选出大于 2 的元素

# ── 3.4 通用函数（ufunc）──
print()
print("── 3.4 通用函数 ufunc ──")
# ufunc 是 NumPy 中逐元素操作的核心机制，用 C 实现，极快
print(f"np.sqrt(arr):  {np.sqrt(arr)}")      # 平方根
print(f"np.log(arr):   {np.log(arr)}")        # 自然对数（以 e 为底）
print(f"np.log2(arr):  {np.log2(arr)}")       # 以 2 为底的对数
print(f"np.log10(arr): {np.log10(arr)}")      # 以 10 为底的对数
print(f"np.exp(arr):   {np.exp(arr)}")        # e^x
print(f"np.sin(arr):   {np.sin(arr)}")        # 正弦
print(f"np.cos(arr):   {np.cos(arr)}")        # 余弦
print(f"np.abs([-2, 3, -4]): {np.abs([-2, 3, -4])}")
print(f"np.round([1.234, 2.718], 2): {np.round([1.234, 2.718], 2)}")
print(f"np.ceil([1.2, 2.7]): {np.ceil([1.2, 2.7])}")     # 向上取整
print(f"np.floor([1.2, 2.7]): {np.floor([1.2, 2.7])}")   # 向下取整
print(f"np.sign([-3, 0, 3]): {np.sign([-3, 0, 3])}")     # 符号函数


# ═══════════════════════════════════════════════════════════════════════
#  第 4 节  广播机制（Broadcasting）—— 最强大也最容易出错
# ═══════════════════════════════════════════════════════════════════════
# 广播是 NumPy 的核心机制，允许不同形状的数组进行运算
# 它自动"扩展"较小的数组以匹配较大数组的形状，而无需显式复制数据
# 广播不创建完整的扩展数组——它只是"看起来"扩展了，实际上没有额外内存开销

print()
print("=" * 70)
print("第 4 节  广播机制（Broadcasting）")
print("=" * 70)

print("""
广播的三条规则（从后往前比较 shape）：
  1. 如果数组维度数不同，在 shape 前面补 1
  2. 如果某个维度上长度不同，且其中一个为 1，则该维度复制扩展到一致
  3. 如果某个维度上长度不同，且都不为 1，则报错
""")

# ── 4.1 标量与数组（最简单的广播）──
print("── 4.1 标量广播 ──")
arr = np.array([1, 2, 3, 4, 5])
print(f"arr = {arr}")
print(f"arr + 100 = {arr + 100}")   # 100 被"广播"到每个元素: [100,100,100,100,100]

# ── 4.2 二维数组 + 一维行向量 ──
print()
print("── 4.2 矩阵 + 行向量 ──")
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
row_vec = np.array([10, 20, 30])      # shape=(3,)
print(f"matrix ({matrix.shape}):")
print(matrix)
print(f"row_vec ({row_vec.shape}): {row_vec}")
print(f"matrix + row_vec:")
print(matrix + row_vec)
# 原理：(3,3) + (3,) → 补为 (3,3) + (1,3) → 复制为 (3,3)
print()

# ── 4.3 二维数组 + 列向量 ──
print("── 4.3 矩阵 + 列向量 ──")
col_vec = np.array([[10], [20], [30]])   # shape=(3,1)
print(f"col_vec ({col_vec.shape}):")
print(col_vec)
print(f"matrix + col_vec:")
print(matrix + col_vec)
# 原理：(3,3) + (3,1) → (3,1) 复制为 (3,3)
print()

# ── 4.4 实用案例：用广播生成坐标网格 ──
print("── 4.4 广播实用案例 ──")
# 不用 meshgrid，直接用广播生成网格
x = np.array([1, 2, 3, 4])      # shape (4,)
y = np.array([10, 20, 30])      # shape (3,)

# 使用 newaxis 把 x 变成列向量 (4,1)，然后 + y 变成 (4,3)
# (4,1) + (3,) → (4,3) + (1,3) → 广播为 (4,3)
grid = x[:, np.newaxis] + y
print(f"x={x}, y={y}")
print(f"x[:, None] + y (广播网格):")
print(grid)

# ── 4.5 广播失败的例子 ──
print()
print("── 4.5 广播失败的例子 ──")
print("如果两个维度都不为 1 且不相等，广播会失败:")
# arr1 = np.ones((3, 4))
# arr2 = np.ones((2, 4))
# arr1 + arr2  # 报错！(3,4) + (2,4) → 第0维 3≠2 且都≠1
print("  (3,4) + (2,4) → 错误！第0维 3≠2 且都不为1")


# ═══════════════════════════════════════════════════════════════════════
#  第 5 节  聚合函数（统计运算）
# ═══════════════════════════════════════════════════════════════════════
# 聚合函数将整个数组（或某个轴上的数据）压缩为一个单一值

print()
print("=" * 70)
print("第 5 节  聚合函数")
print("=" * 70)

arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
print(f"数组 ({arr.shape}):")
print(arr)
print()

# ── 5.1 基本聚合 ──
print("── 5.1 基本聚合 ──")
print(f"sum()   总和: {arr.sum()}")
print(f"mean()  均值: {arr.mean():.2f}")
print(f"std()   标准差: {arr.std():.4f}")
print(f"var()   方差: {arr.var():.4f}")
print(f"min()   最小值: {arr.min()}")
print(f"max()   最大值: {arr.max()}")
print(f"prod()  乘积: {arr.prod()}")      # 所有元素相乘
print()

# ── 5.2 按轴（axis）聚合 —— 最重要！──
print("── 5.2 按轴聚合 ──")
print("""
axis 参数的理解（最常见的困惑来源）：
  axis=0 → 沿"行"方向操作 → 对每一"列"求结果 → 结果压缩了行
  axis=1 → 沿"列"方向操作 → 对每一"行"求结果 → 结果压缩了列
  记忆技巧：axis=几，结果中第几维就没了
""")

print(f"arr.sum(axis=0) 对每列求和（压缩行）: {arr.sum(axis=0)}")
# 结果形状: (4,) —— 原来的(3,4)的第0维(3)消失了

print(f"arr.sum(axis=1) 对每行求和（压缩列）: {arr.sum(axis=1)}")
# 结果形状: (3,) —— 原来的(3,4)的第1维(4)消失了

# 二维数组的 axis 图示：
#       列0  列1  列2  列3
# 行0 [  1    2    3    4  ]   axis=1 → 对每行求和 → [10]
# 行1 [  5    6    7    8  ]   axis=1 → 对每行求和 → [26]
# 行2 [  9   10   11   12  ]   axis=1 → 对每行求和 → [42]
#   ↓   ↓    ↓    ↓    ↓
# axis=0: 对每列求和 → [15, 18, 21, 24]

print()
# 更多按轴聚合
arr_3d = np.arange(24).reshape(2, 3, 4)      # 2块，每块3行4列
print(f"三维数组 ({arr_3d.shape}):")
print(arr_3d)
print(f"\naxis=0 sum (对块求和，shape→{arr_3d.sum(axis=0).shape}):\n{arr_3d.sum(axis=0)}")
print(f"\naxis=1 sum (对行求和，shape→{arr_3d.sum(axis=1).shape}):\n{arr_3d.sum(axis=1)}")
print(f"\naxis=2 sum (对列求和，shape→{arr_3d.sum(axis=2).shape}):\n{arr_3d.sum(axis=2)}")

# ── 5.3 索引函数 ──
print()
print("── 5.3 索引函数 ──")
arr = np.array([3, 1, 4, 1, 5, 9, 2, 6])
print(f"arr: {arr}")

# argmin / argmax —— 返回最小值/最大值的索引（位置）
print(f"argmin() 最小值的索引: {arr.argmin()}")  # 1（值为1，位置1）
print(f"argmax() 最大值的索引: {arr.argmax()}")  # 5（值为9，位置5）

# argsort —— 返回排序后的索引（间接排序）
print(f"argsort() 排序索引（按值升序取索引）: {arr.argsort()}")
# argsort()[0] 是最小值的索引，argsort()[-1]是最大值的索引

# ── 5.4 累积运算 ──
print()
print("── 5.4 累积运算 ──")
print(f"cumsum() 累积和: {arr.cumsum()}")       # [3,4,8,9,14,23,25,31]
print(f"cumprod() 累积积: {arr.cumprod()}")


# ═══════════════════════════════════════════════════════════════════════
#  第 6 节  线性代数 —— 矩阵运算
# ═══════════════════════════════════════════════════════════════════════
# NumPy 的 linalg 子模块提供了完整的线性代数功能
# 从机器学习到计算机图形学，矩阵运算无处不在

print()
print("=" * 70)
print("第 6 节  线性代数")
print("=" * 70)

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
v = np.array([1, 2])

print(f"A (2x2):")
print(A)
print(f"\nB (2x2):")
print(B)
print(f"\nv (2,) : {v}")

# 矩阵乘法的三种写法
print()
print("── 6.1 矩阵乘法 ──")
# 关键区别：
#   A * B  → 逐元素乘法 (element-wise)
#   A @ B  → 矩阵乘法 (matrix product)，Python 3.5+，推荐！
#   np.dot(A, B) → 矩阵乘法，传统写法

print(f"A * B (逐元素乘):")
print(A * B)
print(f"\nA @ B (矩阵乘法):")
print(A @ B)                             # 推荐写法，直观！
print(f"\nnp.dot(A, B) (传统矩阵乘法):")
print(np.dot(A, B))

# 矩阵乘以向量
print(f"\nA @ v = {A @ v}")             # (2,2) @ (2,) → (2,)

# 向量点积（内积）
print(f"\nnp.dot(v, v) 点积: {np.dot(v, v)}")  # 1*1 + 2*2 = 5
print(f"v @ v 点积: {v @ v}")                   # 同上

# ── 6.2 矩阵运算函数 ──
print()
print("── 6.2 矩阵运算 ──")

print(f"np.linalg.inv(A) 逆矩阵 A^-1:")
print(np.linalg.inv(A))

# 验证：A @ A^-1 = I（单位矩阵）
print(f"\nA @ A^-1 (应等于单位矩阵):")
print(A @ np.linalg.inv(A))

print(f"\nnp.linalg.det(A) 行列式: {np.linalg.det(A)}")

# 求解线性方程组 Ax = b
# 例如：x + 2y = 5, 3x + 4y = 11
b_vec = np.array([5, 11])
x_solution = np.linalg.solve(A, b_vec)
print(f"\n解 Ax=b（x + 2y = 5, 3x + 4y = 11）:")
print(f"  x = {x_solution}")                  # [1, 2]，即 x=1, y=2
print(f"  验证 A @ x = {A @ x_solution}")      # [5, 11] ✓

# 特征值和特征向量 —— 机器学习的数学基础
eigenvalues, eigenvectors = np.linalg.eig(A)
print(f"\n特征值: {eigenvalues}")
print(f"特征向量（每列是一个特征向量）:")
print(eigenvectors)


# ═══════════════════════════════════════════════════════════════════════
#  第 7 节  条件逻辑 —— np.where 和 np.select
# ═══════════════════════════════════════════════════════════════════════
# 这些函数可以在数组层面实现条件分支，避免 Python 的 for 循环
# 类比：
#   np.where(condition, x, y)  ←→  x if condition else y（向量化版本）
#   np.select(conditions, choices)  ←→  if-elif-else 链（向量化版本）

print()
print("=" * 70)
print("第 7 节  条件逻辑")
print("=" * 70)

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(f"arr: {arr}")

# ── 7.1 np.where() ──
print()
print("── 7.1 np.where() ──")

# 用法1：条件替换（相当于向量化的 if-else）
result = np.where(arr % 2 == 0, "偶数", "奇数")
print(f"np.where(arr%2==0, '偶数', '奇数'): {result}")

# 用法2：返回满足条件的索引（不提供 x 和 y 时）
indices = np.where(arr > 5)
print(f"np.where(arr > 5) 返回满足条件的索引: {indices}")   # 数组中第5~9号元素
print(f"arr[indices] 取出满足条件的值: {arr[indices]}")

# 用法3：嵌套使用（复杂条件）
# 例如：<4 是"低"，4-7 是"中"，>7 是"高"
result = np.where(arr < 4, "低",
                  np.where(arr <= 7, "中", "高"))
print(f"嵌套 np.where 三级分类: {result}")

# ── 7.2 np.select() —— 多条件分叉 ──
print()
print("── 7.2 np.select() 多条件 ──")
conditions = [arr < 4, (arr >= 4) & (arr <= 7), arr > 7]
choices = ["低", "中", "高"]
result = np.select(conditions, choices, default="未知")
print(f"np.select() 三级分类: {result}")

# ── 7.3 np.clip() —— 截断 ──
print()
print("── 7.3 np.clip() ──")
print(f"np.clip(arr, 3, 7) 限制在 [3,7] 区间: {np.clip(arr, 3, 7)}")

# ── 7.4 np.any() / np.all() ──
print()
print("── 7.4 any / all ──")
print(f"np.any(arr > 5)  是否存在 >5 的元素: {np.any(arr > 5)}")  # True
print(f"np.all(arr > 0)  是否全部 >0: {np.all(arr > 0)}")          # True
print(f"np.all(arr > 5)  是否全部 >5: {np.all(arr > 5)}")          # False


# ═══════════════════════════════════════════════════════════════════════
#  第 8 节  视图（View）vs 副本（Copy）—— 最容易踩的坑
# ═══════════════════════════════════════════════════════════════════════

print()
print("=" * 70)
print("第 8 节  视图（View）vs 副本（Copy）")
print("=" * 70)

print("""
这是 NumPy 中最让人困惑的概念之一。

  【视图（View）】—— 就像一个"窗口"，透过它能看到原数组
    - 不拥有自己的数据，直接引用原数组的内存
    - 修改视图会影响原数组！
    - 优点：创建速度快，不消耗额外内存
    - 常见操作：切片、reshape、ravel()

  【副本（Copy）】—— 完全独立的数据拷贝
    - 拥有自己的内存空间
    - 修改副本不影响原数组
    - 缺点：创建慢，消耗额外内存
    - 常见操作：flatten()、显式 .copy()、花式索引
""")

# ── 8.1 切片是视图 ──
print("── 8.1 切片返回视图 ──")
arr = np.array([10, 20, 30, 40, 50])
print(f"原始 arr: {arr}")

# 切片得到的是视图！
slice_arr = arr[1:4]          # [20, 30, 40]
slice_arr[0] = 999            # 修改视图...
print(f"修改切片后 arr: {arr}") # [10, 999, 30, 40, 50] —— 原数组也被修改了！

# 如何避免？显式调用 .copy()
arr = np.array([10, 20, 30, 40, 50])
copy_arr = arr[1:4].copy()    # 明确创建副本
copy_arr[0] = 999
print(f"修改副本后 arr: {arr}") # [10, 20, 30, 40, 50] —— 不受影响

# ── 8.2 哪些操作返回视图，哪些返回副本？──
print()
print("── 8.2 返回视图 vs 副本的操作 ──")
print("""
  返回视图（修改会影响原数组）：
    - 切片 arr[1:4]
    - reshape()（大多数情况）
    - ravel()
    - transpose() / .T

  返回副本（修改不影响原数组）：
    - flatten()
    - 花式索引 arr[[0, 2]]
    - 布尔索引 arr[arr > 0]
    - 显式 .copy()
    - 任何涉及数据类型转换的操作（如 astype()）
""")

# 判断方法：base 属性
arr = np.array([1, 2, 3, 4, 5])
v = arr[1:4]                     # 切片——视图
c = arr[1:4].copy()              # copy——副本
print(f"v.base is arr (切片是视图): {v.base is arr}")    # True
print(f"c.base is None (副本无base): {c.base is None}")   # True


# ═══════════════════════════════════════════════════════════════════════
#  第 9 节  数据类型和内存优化
# ═══════════════════════════════════════════════════════════════════════

print()
print("=" * 70)
print("第 9 节  数据类型和内存优化")
print("=" * 70)

# 选择合适的数据类型可以大幅减少内存占用
print("dtype 内存对照表:")
print("  int8   = 1 字节 | uint8  = 1 字节（0-255）")
print("  int16  = 2 字节 | int32  = 4 字节")
print("  int64  = 8 字节（默认整数类型）")
print("  float16 = 2 字节 | float32 = 4 字节")
print("  float64 = 8 字节（默认浮点类型）")
print("  bool   = 1 字节 | complex128 = 16 字节")

# 内存对比
size = 1000000
arr_default = np.ones(size, dtype="int64")
arr_small = np.ones(size, dtype="int8")
print(f"\n{size:,} 个元素的数组:")
print(f"  int64: {arr_default.nbytes / 1024 / 1024:.1f} MB")
print(f"  int8:  {arr_small.nbytes / 1024 / 1024:.1f} MB  ← 节省 87.5% 内存！")

# astype() —— 转换数据类型
arr = np.array([1.7, 2.3, 3.9])
print(f"\n原始 float: {arr}")
print(f"astype(int) 截断小数: {arr.astype(int)}")        # [1, 2, 3]


# ═══════════════════════════════════════════════════════════════════════
#  第 10 节  性能对比：NumPy vs Python 原生
# ═══════════════════════════════════════════════════════════════════════

print()
print("=" * 70)
print("第 10 节  性能对比：NumPy vs Python")
print("=" * 70)
print("用事实说话——在 100 万个数字上计算平方和\n")

size = 1000000
py_list = list(range(size))
np_arr = np.arange(size)

# Python 列表推导
start = time.time()
py_result = sum(x ** 2 for x in py_list)
py_time = time.time() - start
print(f"Python 列表推导 + sum(): {py_time:.4f} 秒")

# NumPy 向量化
start = time.time()
np_result = np.sum(np_arr ** 2)
np_time = time.time() - start
print(f"NumPy 向量化运算:        {np_time:.4f} 秒")
print(f"NumPy 快了约 {py_time / np_time:.1f} 倍！")

# 内存对比
py_mem_kb = py_list.__sizeof__() / 1024
np_mem_kb = np_arr.nbytes / 1024
print(f"\nPython 列表占用: {py_mem_kb:.0f} KB（仅对象引用，实际值另占内存）")
print(f"NumPy 数组占用:  {np_mem_kb:.0f} KB（连续内存，包含所有数据）")

print()
print("=" * 70)
print("                     NumPy 教程结束")
print("=" * 70)
print("""
【NumPy 核心知识图谱】

  ★ 数组创建：np.array / zeros / ones / linspace / arange / random
  ★ 数组属性：shape / ndim / size / dtype / itemsize / nbytes
  ★ 索引切片：arr[i,j] / arr[i:j] / 花式索引 / 布尔索引
  ★ 形状操作：reshape / ravel / transpose / newaxis
  ★ 向量化运算：arr + 1 / arr * 2 / arr @ B / np.sin(arr)
  ★ 广播机制：(N,) + (M,N) 的自动扩展规则
  ★ 聚合统计：sum / mean / std / axis=0 / axis=1
  ★ 线性代数：np.linalg.inv / det / solve / eig
  ★ 条件逻辑：np.where / np.select / np.clip / any / all
  ★ 视图副本：切片是视图 / .copy() 是副本 / base 属性判断

【学习建议】
  1. 先理解向量化思维：忘掉 for 循环，用数组整体操作
  2. 重点攻克广播机制：理解 axis 参数和广播规则（3条规则）
  3. 牢记视图与副本的区别：这个 bug 最难排查
  4. 选择合适的 dtype：用 int8/float32 节省内存
  5. NumPy 官网文档：numpy.org/doc/（非常详尽）
  6. 日常练习：用 NumPy 实现数学公式，替代 Python 循环
""")
