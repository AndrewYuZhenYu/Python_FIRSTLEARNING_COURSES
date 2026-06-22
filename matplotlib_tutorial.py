# -*- coding: utf-8 -*-
"""
======================================================================
    Python 常用库教程 —— Matplotlib 数据可视化库详解（完整自学版）
    涵盖 Matplotlib 核心功能，包含大量中文注释和丰富的示例代码
    安装：pip install matplotlib

【Matplotlib 是什么？】
Matplotlib 是 Python 中最经典、最强大的数据可视化库。
它的 API 设计参考了 MATLAB，所以熟悉 MATLAB 的人可以很快上手。
但它不只是 MATLAB 的模仿品——它提供了面向对象的绘图架构，非常灵活。

【Matplotlib 能画什么？】
  折线图、柱状图、散点图、直方图、饼图、箱线图、热力图、
  等高线图、3D 图、雷达图... 基本上你能想到的图表类型都能画。

【两种 API 风格】
  1. pyplot API（plt.plot, plt.bar 等）
     简单直接，适合快速画图和交互式探索
     底层维护一个"当前 figure"和"当前 axes"的全局状态
     缺点是画复杂图时容易混乱

  2. 面向对象 API（fig, ax = plt.subplots(); ax.plot()）
     需要显式创建 Figure 和 Axes 对象
     更灵活、更可控，适合复杂布局和多子图场景
     推荐在日常开发中使用此风格

【核心概念：Figure、Axes、Axis 的区别】
  Figure（画布）—— 整张图，可以包含多个子图
    └── Axes（子图/坐标系）—— 一个具体的绘图区域，有 x、y 轴
          ├── Axis（坐标轴）—— x 轴或 y 轴
          ├── Artist（图形元素）—— 线条、散点、柱状等
          └── Title/Label（标题/标签）
======================================================================
"""

import matplotlib
matplotlib.use("Agg")    # 使用非交互式后端（适合脚本环境和服务器）

import matplotlib.pyplot as plt
import numpy as np
import os

# ── 中文字体配置（必须放在最前面！）──
# 这一步解决 matplotlib 画图时中文显示为方框的经典问题
# macOS: 'Arial Unicode MS' 或 'Heiti SC'
# Windows: 'Microsoft YaHei' 或 'SimHei'
# Linux: 'WenQuanYi Micro Hei' 或 'Noto Sans CJK SC'
plt.rcParams["font.sans-serif"] = [
    "Arial Unicode MS", "Heiti SC", "SimHei", "Microsoft YaHei"
]
plt.rcParams["axes.unicode_minus"] = False  # 解决负号 '-' 显示为方块

os.makedirs("charts", exist_ok=True)

# ═══════════════════════════════════════════════════════════════════════
#  第 1 节  折线图（plot）—— 最基础、最常用的图表类型
# ═══════════════════════════════════════════════════════════════════════
# 折线图用于展示数据随时间或其他连续变量的变化趋势
# 使用场景：股票价格走势、气温变化、网站访问量趋势等

print("=" * 70)
print("第 1 节  折线图（plot）")
print("=" * 70)
print("图表将保存到 charts/ 目录\n")

# ── 1.1 最简单的折线图 ──
# 先看 pyplot 风格（适合快速上手）：

x = np.linspace(0, 10, 100)     # 100 个等距点，从 0 到 10
y = np.sin(x)                     # 对每个 x 计算 sin(x)

# 创建画布 figure(figsize)，其中：
#   figsize=(宽, 高)，单位是英寸，dpi 默认 100
#   所以 (8,4) 的图在保存时是 800x400 像素（dpi=100 时）
plt.figure(figsize=(8, 4))
plt.plot(x, y)                     # 核心命令：以 x 为横轴、y 为纵轴画折线
plt.title("简单正弦曲线")          # 图的标题
plt.xlabel("x 轴")                # x 轴标签
plt.ylabel("y 轴 = sin(x)")       # y 轴标签
plt.grid(True, alpha=0.3)         # 添加网格线，alpha 设透明度让网格不喧宾夺主
# bbox_inches='tight' 让保存的图去掉多余白边
plt.savefig("charts/01_simple_line.png", dpi=150, bbox_inches="tight")
plt.close()                        # 关闭当前图，释放内存（脚本中很重要）
print("已生成 charts/01_simple_line.png")

# ── 1.2 多条曲线 + 图例 + 参考线 ──
# 再看面向对象风格（推荐在实际项目中使用）：

x = np.linspace(0, 2 * np.pi, 200)
# 创建 Figure 和 Axes 对象（面向对象 API）
fig, ax = plt.subplots(figsize=(8, 4))

# 在 ax 上画画
ax.plot(x, np.sin(x), label="sin(x)", color="blue", linewidth=2, linestyle="-")
ax.plot(x, np.cos(x), label="cos(x)", color="red", linewidth=2, linestyle="--")
ax.plot(x, np.sin(x) * np.cos(x), label="sin(x)×cos(x)",
        color="green", linewidth=1.5, linestyle=":")

# 设置各种属性
ax.set_title("三角函数曲线")
ax.set_xlabel("x（弧度）")
ax.set_ylabel("y")
ax.legend(loc="upper right")       # 显示图例，loc 指定位置
ax.grid(True, alpha=0.3)
ax.axhline(y=0, color="black", linewidth=0.5)  # 添加水平参考线 y=0
ax.axvline(x=np.pi, color="gray", linewidth=0.5, linestyle="--")  # x=π 处竖线

fig.savefig("charts/02_multi_lines.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/02_multi_lines.png")

# ── 1.3 线型、颜色、标记的格式速查 ──
x = np.linspace(0, 5, 10)
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

# 子图1：不同线型
axes[0].plot(x, x, "r-", label="实线 (solid)")
axes[0].plot(x, x * 1.5, "b--", label="虚线 (dashed)")
axes[0].plot(x, x * 2, "g:", label="点线 (dotted)")
axes[0].plot(x, x * 2.5, "m-.", label="点划线 (dash-dot)")
axes[0].set_title("线型 (linestyle)")
axes[0].legend(fontsize=8)
axes[0].grid(True, alpha=0.3)

# 子图2：不同标记
axes[1].plot(x, x, "o-", markersize=5, label="圆圈 (o)")
axes[1].plot(x, x * 1.5, "s-", markersize=5, label="方块 (s)")
axes[1].plot(x, x * 2, "^-", markersize=5, label="三角 (^)")
axes[1].plot(x, x * 2.5, "d-", markersize=5, label="菱形 (d)")
axes[1].plot(x, x * 3, "*-", markersize=5, label="星号 (*)")
axes[1].set_title("标记 (marker)")
axes[1].legend(fontsize=8)
axes[1].grid(True, alpha=0.3)

# 子图3：格式字符串速记法
# "颜色标记线型" 这种三合一格式字符串是 MATLAB 式写法
axes[2].plot(x, np.sin(x), "r-o", markersize=6, label='"r-o" 速记')
axes[2].plot(x, np.cos(x), "b--s", markersize=6, label='"b--s" 速记')
axes[2].plot(x, np.sin(2 * x), "g:^", markersize=6, label='"g:\^" 速记')
axes[2].set_title("格式字符串 = '颜色标记线型'")
axes[2].legend(fontsize=8)
axes[2].grid(True, alpha=0.3)

plt.tight_layout()  # 自动调整子图间距
fig.savefig("charts/03_line_styles.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/03_line_styles.png")

# 格式速查卡片
print("""
  常用颜色：r(红) g(绿) b(蓝) c(青) m(紫) y(黄) k(黑) w(白)
  常用线型：- (实线) -- (虚线) : (点线) -. (点划线)
  常用标记：o(圆) s(方) ^(上三角) v(下三角) d(菱形) *(星) +(加) x(叉)
  例：'r--o' = 红色 + 虚线 + 圆圈标记
""")


# ═══════════════════════════════════════════════════════════════════════
#  第 2 节  柱状图（bar / barh）
# ═══════════════════════════════════════════════════════════════════════
# 柱状图用于比较不同类别的数值大小
# 使用场景：各部门业绩对比、每月销售数据、问卷调查统计

print()
print("=" * 70)
print("第 2 节  柱状图（bar / barh）")
print("=" * 70)

# ── 2.1 基本柱状图 ──
categories = ["苹果", "香蕉", "橘子", "葡萄", "西瓜"]
sales = [150, 230, 180, 120, 200]

fig, ax = plt.subplots(figsize=(8, 5))
# bar(x, height) —— x 是柱子位置，height 是柱子高度
bars = ax.bar(
    categories, sales,
    color=["#FF6B6B", "#FFD93D", "#6BCB77", "#4D96FF", "#FF6F91"],
    edgecolor="white",              # 柱子边框颜色
    linewidth=1,                    # 边框粗细
)
ax.set_title("水果销量统计")
ax.set_xlabel("水果种类")
ax.set_ylabel("销量（箱）")

# 在柱子上方标注数值 —— 常用的美化技巧
for bar, value in zip(bars, sales):
    ax.text(
        bar.get_x() + bar.get_width() / 2,  # x 坐标：柱子中心
        bar.get_height() + 3,               # y 坐标：柱子顶部偏上
        str(value),                         # 文本内容
        ha="center",                        # 水平对齐：居中
        va="bottom",                        # 垂直对齐：底部
        fontsize=10,
        fontweight="bold",
    )

fig.savefig("charts/04_bar_basic.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/04_bar_basic.png")

# ── 2.2 分组柱状图（多组对比）──
# 这是实践中需求量最大的柱状图类型
categories = ["Q1", "Q2", "Q3", "Q4"]
product_a = [100, 120, 140, 160]
product_b = [80, 110, 130, 150]
product_c = [90, 100, 120, 130]

x = np.arange(len(categories))     # [0, 1, 2, 3] —— 每个类别的基准位置
width = 0.25                        # 每个柱子的宽度
# 分组条件：柱子总数 * width < 1.0（类别间距），否则柱子会重叠

fig, ax = plt.subplots(figsize=(8, 5))
# 每组在基准 x 的左右偏移，形成簇状
rects1 = ax.bar(x - width, product_a, width, label="产品 A", color="#FF6B6B")
rects2 = ax.bar(x,        product_b, width, label="产品 B", color="#4D96FF")
rects3 = ax.bar(x + width, product_c, width, label="产品 C", color="#6BCB77")

ax.set_title("季度产品销量对比")
ax.set_xlabel("季度")
ax.set_ylabel("销量")
ax.set_xticks(x)                    # 刻度放在每个类别的中心
ax.set_xticklabels(categories)      # 每个刻度的标签
ax.legend()
ax.grid(True, axis="y", alpha=0.3)  # 只显示水平网格线（y 轴方向）

fig.savefig("charts/05_grouped_bar.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/05_grouped_bar.png")

# ── 2.3 横向柱状图（barh）—— 适合类别名称较长的情况 ──
# 当类别标签很长时（如国家名、产品全名），横向图比纵向图更易读
categories = ["Python", "JavaScript", "Java", "C++", "Go", "Rust", "TypeScript"]
usage = [67, 63, 58, 43, 35, 28, 25]

# 按值排序（让图更美观）
sorted_idx = np.argsort(usage)
sorted_cats = [categories[i] for i in sorted_idx]
sorted_vals = [usage[i] for i in sorted_idx]

fig, ax = plt.subplots(figsize=(8, 5))
colors = plt.cm.viridis(np.linspace(0.2, 0.9, len(sorted_cats)))
ax.barh(sorted_cats, sorted_vals, color=colors, edgecolor="white")
ax.set_title("编程语言使用率（% 受访者）")
ax.set_xlabel("使用率 (%)")

# 在柱子末端标注数值
for i, (val, cat) in enumerate(zip(sorted_vals, sorted_cats)):
    ax.text(val + 0.5, i, f"{val}%", va="center", fontsize=10)

fig.savefig("charts/06_horizontal_bar.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/06_horizontal_bar.png")


# ═══════════════════════════════════════════════════════════════════════
#  第 3 节  散点图（scatter）—— 展示变量间关系
# ═══════════════════════════════════════════════════════════════════════
# 散点图用于展示两个变量之间的相关性
# 使用场景：身高与体重的关系、广告投入与销售额、PCA 降维后的数据点

print()
print("=" * 70)
print("第 3 节  散点图（scatter）")
print("=" * 70)

# ── 3.1 基本散点图 ──
np.random.seed(42)
n = 100
x = np.random.randn(n) * 2           # 100 个正态随机数，标准差 2
y = 1.5 * x + np.random.randn(n) * 1.0  # 与 x 呈线性关系 + 噪声

fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(
    x, y,
    alpha=0.6,                       # 透明度——点越多 alpha 越小，防止重叠看不清
    c="steelblue",                   # 所有点统一颜色
    edgecolors="white",              # 点的描边颜色
    s=50,                            # 点的大小（面积，单位是点数的平方）
)
ax.set_title("散点图：存在线性关系的两个变量")
ax.set_xlabel("X 变量（自变量）")
ax.set_ylabel("Y 变量（因变量）")
ax.axhline(y=0, color="gray", linewidth=0.5, linestyle="--")
ax.axvline(x=0, color="gray", linewidth=0.5, linestyle="--")
ax.grid(True, alpha=0.3)

fig.savefig("charts/07_scatter_basic.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/07_scatter_basic.png")

# ── 3.2 气泡图（点的颜色和大小代表额外维度）──
# 散点图中，x、y 各占一个维度，颜色代表第三个维度，大小代表第四个维度
np.random.seed(42)
n = 80
x = np.random.randn(n)
y = np.random.randn(n)
dist_from_origin = np.sqrt(x**2 + y**2)  # 颜色：到原点的距离
bubble_size = np.abs(x + y) * 100 + 20   # 大小：|x+y| 的值

fig, ax = plt.subplots(figsize=(8, 6))
sc = ax.scatter(
    x, y,
    c=dist_from_origin,              # 颜色由距离决定
    s=bubble_size,                   # 大小由 |x+y| 决定
    alpha=0.6,
    cmap="viridis",                  # 颜色映射（colormap）
    edgecolors="white",
    linewidth=0.5,
)
cbar = fig.colorbar(sc, label="到原点的距离")   # colorbar 说明颜色含义
cbar.set_label("到原点的距离", fontsize=11)

ax.set_title("气泡图：4维信息 ×(x) y 颜色(距离原点) 大小(|x+y|)")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.grid(True, alpha=0.3)

fig.savefig("charts/08_scatter_bubble.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/08_scatter_bubble.png")


# ═══════════════════════════════════════════════════════════════════════
#  第 4 节  直方图（hist）—— 查看数据分布
# ═══════════════════════════════════════════════════════════════════════
# 直方图展示数据在各个区间的频率分布
# 使用场景：考试成绩分布、用户年龄分布、响应时间分布

print()
print("=" * 70)
print("第 4 节  直方图（hist）")
print("=" * 70)

np.random.seed(42)
data1 = np.random.normal(60, 15, 1000)   # 均值60，标准差15，1000个样本
data2 = np.random.normal(75, 10, 800)    # 均值75，标准差10，800个样本

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# 单组直方图
axes[0].hist(
    data1,
    bins=30,                         # 分成 30 个区间（柱子数量）
    color="steelblue",
    edgecolor="white",
    alpha=0.8,
    density=False,                   # False=频次，True=概率密度（面积和为1）
)
axes[0].set_title("单个正态分布直方图 (μ≈60, σ≈15)")
axes[0].set_xlabel("数值")
axes[0].set_ylabel("频次")
axes[0].axvline(data1.mean(), color="red", linestyle="--",
                linewidth=1.5, label=f"均值={data1.mean():.1f}")
axes[0].legend()

# 两组数据叠加对比
axes[1].hist(data1, bins=30, alpha=0.6, label="数据组1 (μ≈60)",
             color="steelblue", edgecolor="white")
axes[1].hist(data2, bins=30, alpha=0.6, label="数据组2 (μ≈75)",
             color="coral", edgecolor="white")
axes[1].set_title("两组数据直方图叠加对比")
axes[1].set_xlabel("数值")
axes[1].set_ylabel("频次")
axes[1].legend()

plt.tight_layout()
fig.savefig("charts/09_histogram.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/09_histogram.png")


# ═══════════════════════════════════════════════════════════════════════
#  第 5 节  饼图（pie）—— 展示各部分占比
# ═══════════════════════════════════════════════════════════════════════
# 饼图用于展示各部分在整体中的占比
# 适合：市场份额分布、预算分配、调查问卷单选题结果
# 不适合：类别过多（>7个）、需要精确比较数值

print()
print("=" * 70)
print("第 5 节  饼图 / 环形图（pie）")
print("=" * 70)

labels = ["Python", "JavaScript", "Java", "C/C++", "Go", "其他"]
sizes = [35, 25, 18, 10, 7, 5]
colors = plt.cm.Set3(np.linspace(0, 1, len(labels)))

# ── 5.1 基本饼图 ──
fig, ax = plt.subplots(figsize=(8, 6))
explode = (0.05, 0, 0, 0, 0, 0)      # 让第一个扇区"爆炸"出来，强调重点

wedges, texts, autotexts = ax.pie(
    sizes,
    explode=explode,
    labels=labels,
    autopct="%1.1f%%",              # 显示百分比（保留1位小数）
    startangle=90,                   # 起始角度 90°（从顶部开始）
    colors=colors,
    textprops={"fontsize": 11},
)
# autotexts 是百分比标签，可以单独设置样式
for t in autotexts:
    t.set_fontweight("bold")

ax.set_title("编程语言使用分布")
ax.axis("equal")                     # 确保饼图是正圆（而不是椭圆）

fig.savefig("charts/10_pie_chart.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/10_pie_chart.png")

# ── 5.2 环形图（Donut Chart）──
fig, ax = plt.subplots(figsize=(8, 6))
wedges, texts, autotexts = ax.pie(
    sizes, labels=labels, autopct="%1.1f%%",
    startangle=90, pctdistance=0.82,
    colors=colors,
)
# 环形图的核心：在饼图中心添加一个白色圆形
centre_circle = plt.Circle((0, 0), 0.60, fc="white", ec="gray", linewidth=0.5)
ax.add_artist(centre_circle)
ax.set_title("环形图：编程语言使用分布")
ax.axis("equal")

fig.savefig("charts/11_donut_chart.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/11_donut_chart.png")


# ═══════════════════════════════════════════════════════════════════════
#  第 6 节  子图布局 —— 一张图上放多个图
# ═══════════════════════════════════════════════════════════════════════

print()
print("=" * 70)
print("第 6 节  子图布局")
print("=" * 70)

# ── 6.1 subplots —— 创建规整的网格布局 ──
# 这是最常用的子图创建方式
x = np.linspace(0, 2 * np.pi, 200)
fig, axes = plt.subplots(2, 2, figsize=(12, 9))
# axes 是 2x2 的 numpy 数组，可以用 axes[i, j] 定位

# [0,0] sin
axes[0, 0].plot(x, np.sin(x), "b-", linewidth=2)
axes[0, 0].set_title("sin(x)", fontsize=12)
axes[0, 0].set_ylabel("值")
axes[0, 0].grid(True, alpha=0.3)
axes[0, 0].axhline(y=0, color="gray", linewidth=0.5)

# [0,1] cos
axes[0, 1].plot(x, np.cos(x), "r-", linewidth=2)
axes[0, 1].set_title("cos(x)", fontsize=12)
axes[0, 1].grid(True, alpha=0.3)
axes[0, 1].axhline(y=0, color="gray", linewidth=0.5)

# [1,0] tan（截断到 [-5,5] 避免无穷）
axes[1, 0].plot(x, np.tan(x).clip(-5, 5), "g-", linewidth=2)
axes[1, 0].set_title("tan(x)（截断到[-5,5]）", fontsize=12)
axes[1, 0].set_xlabel("x（弧度）")
axes[1, 0].set_ylabel("值")
axes[1, 0].set_ylim(-5, 5)
axes[1, 0].grid(True, alpha=0.3)

# [1,1] sin+cos
axes[1, 1].plot(x, np.sin(x) + np.cos(x), "purple", linewidth=2)
axes[1, 1].set_title("sin(x) + cos(x)", fontsize=12)
axes[1, 1].set_xlabel("x（弧度）")
axes[1, 1].grid(True, alpha=0.3)

fig.suptitle("三角函数一览", fontsize=16, fontweight="bold", y=1.01)
plt.tight_layout()
fig.savefig("charts/12_subplots.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/12_subplots.png")

# ── 6.2 subplot2grid —— 不规则布局 ──
# 当子图需要不同大小时使用
fig = plt.figure(figsize=(12, 8))
# subplot2grid(网格形状, 起始位置, colspan=跨列数, rowspan=跨行数)
ax1 = plt.subplot2grid((3, 3), (0, 0), colspan=3)   # 第1行占满3列
ax2 = plt.subplot2grid((3, 3), (1, 0), colspan=2)   # 第2行占2列
ax3 = plt.subplot2grid((3, 3), (1, 2), rowspan=2)    # 右侧占2行
ax4 = plt.subplot2grid((3, 3), (2, 0))
ax5 = plt.subplot2grid((3, 3), (2, 1))

for ax in [ax1, ax2, ax3, ax4, ax5]:
    ax.set_xticks([])
    ax.set_yticks([])
ax1.text(0.5, 0.5, "顶栏：占满整行 (colspan=3)", ha="center", va="center", fontsize=12)
ax2.text(0.5, 0.5, "主体：占2列 (colspan=2)", ha="center", va="center", fontsize=12)
ax3.text(0.5, 0.5, "侧栏\n占2行\n(rowspan=2)", ha="center", va="center", fontsize=12)
ax4.text(0.5, 0.5, "小格1", ha="center", va="center")
ax5.text(0.5, 0.5, "小格2", ha="center", va="center")

fig.suptitle("subplot2grid 不规则布局示例", fontsize=14)
plt.tight_layout()
fig.savefig("charts/13_irregular_layout.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/13_irregular_layout.png")


# ═══════════════════════════════════════════════════════════════════════
#  第 7 节  其他常用图表类型
# ═══════════════════════════════════════════════════════════════════════

print()
print("=" * 70)
print("第 7 节  其他常用图表")
print("=" * 70)

# ── 7.1 箱线图（boxplot）──
print("── 7.1 箱线图 ──")
# 箱线图用 5 个数字概括数据的分布：
#   最小值、Q1(25%)、中位数(50%)、Q3(75%)、最大值
# 以及离群值（超出 1.5 倍 IQR 的点）
# 使用场景：比较多个组的数据分布、发现异常值

np.random.seed(42)
data = [
    np.random.normal(70, 10, 200),   # 语文：均值70，标准差10
    np.random.normal(65, 15, 200),   # 数学：均值65，标准差15（更分散）
    np.random.normal(75, 12, 200),   # 英语
    np.random.normal(60, 18, 200),   # 物理：标准差18（最分散）
]
fig, ax = plt.subplots(figsize=(8, 5))
bp = ax.boxplot(
    data,
    tick_labels=["语文", "数学", "英语", "物理"],
    patch_artist=True,               # 填充盒体颜色
    showmeans=True,                  # 显示均值（绿色三角）
    meanprops={"marker": "D", "markerfacecolor": "limegreen", "markersize": 7},
    boxprops={"edgecolor": "black", "linewidth": 1.2},
    whiskerprops={"linewidth": 1.2},
    medianprops={"color": "red", "linewidth": 2},  # 中位数线红色
)

# 给每个盒子上色
colors = ["#FF6B6B", "#4D96FF", "#6BCB77", "#FFD93D"]
for patch, color in zip(bp["boxes"], colors):
    patch.set_facecolor(color)

ax.set_title("各科成绩分布箱线图")
ax.set_ylabel("分数")
ax.grid(True, axis="y", alpha=0.3)

fig.savefig("charts/14_boxplot.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/14_boxplot.png")

# ── 7.2 热力图（imshow）──
print("── 7.2 热力图 ──")
# 热力图用颜色编码矩阵的值，直观展示二维数据的模式
# 使用场景：相关性矩阵、混淆矩阵、地理热力图

matrix = np.random.rand(8, 10)
fig, ax = plt.subplots(figsize=(10, 7))
im = ax.imshow(matrix, cmap="YlOrRd", aspect="auto")
cbar = fig.colorbar(im, ax=ax, shrink=0.8)
cbar.set_label("数值", fontsize=11)

# 在每个格子标注数值
for i in range(matrix.shape[0]):
    for j in range(matrix.shape[1]):
        color = "white" if matrix[i, j] < 0.6 else "black"
        ax.text(j, i, f"{matrix[i, j]:.2f}",
                ha="center", va="center", fontsize=7, color=color)

ax.set_title("热力图示例（数值+颜色双重编码）")
ax.set_xlabel("列")
ax.set_ylabel("行")
ax.set_xticks(range(matrix.shape[1]))

fig.savefig("charts/15_heatmap.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/15_heatmap.png")

# ── 7.3 堆叠面积图 ──
print("── 7.3 堆叠面积图 ──")
# 展示总量和各组成部分随时间的变化
# 使用场景：市场份额变化、网站流量来源构成变化

x = np.arange(2000, 2011)
y1 = [10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60]
y2 = [5, 8, 12, 15, 18, 20, 22, 24, 26, 28, 30]
y3 = [2, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21]

fig, ax = plt.subplots(figsize=(10, 5))
ax.stackplot(x, y1, y2, y3,
             labels=["产品A", "产品B", "产品C"],
             colors=["#FF6B6B", "#4D96FF", "#6BCB77"],
             alpha=0.8)
ax.set_title("产品销量趋势（堆叠面积图）")
ax.set_xlabel("年份")
ax.set_ylabel("销量")
ax.legend(loc="upper left")
ax.grid(True, axis="y", alpha=0.3)

fig.savefig("charts/16_stackplot.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/16_stackplot.png")


# ═══════════════════════════════════════════════════════════════════════
#  第 8 节  高级技巧 —— 样式、双Y轴、中文
# ═══════════════════════════════════════════════════════════════════════

print()
print("=" * 70)
print("第 8 节  高级技巧")
print("=" * 70)

# ── 8.1 使用内置样式 ──
print()
print("── 8.1 内置样式 ──")
print("Matplotlib 提供多种预设样式，一行代码切换图表风格：")
print(f"  可用样式（部分）: {[s for s in plt.style.available][:8]}...")
print("  用法：plt.style.use('ggplot')  或  with plt.style.context('seaborn-v0_8'):")

# 在不同风格下画同一张图
styles = ["default", "ggplot", "seaborn-v0_8-whitegrid", "bmh"]
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
x = np.linspace(0, 10, 100)

for ax, style in zip(axes.flat, styles):
    with plt.style.context(style):
        ax.plot(x, np.sin(x), label="sin(x)")
        ax.plot(x, np.cos(x), label="cos(x)")
        ax.set_title(f"风格: {style}", fontsize=11)
        ax.legend(fontsize=8)
        ax.grid(True, alpha=0.3)

plt.tight_layout()
fig.savefig("charts/17_styles_comparison.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/17_styles_comparison.png")

# ── 8.2 双Y轴（twinx）—— 不同量纲放一起 ──
print()
print("── 8.2 双Y轴 ──")
# 当两个指标的量纲差异很大（如温度和降雨量），
# 用双Y轴可以让它们共享同一个 x 轴，各用自己的 y 轴刻度

months = np.arange(1, 13)
temperature = np.array([2, 5, 12, 18, 24, 28, 31, 30, 26, 19, 11, 4])
rainfall = np.array([15, 20, 35, 50, 70, 85, 120, 110, 65, 40, 25, 18])

fig, ax1 = plt.subplots(figsize=(10, 5))

# 左Y轴：温度（柱状图）
bars = ax1.bar(months, temperature, width=0.8,
               color="coral", alpha=0.7, label="月均温度 (°C)")
ax1.set_xlabel("月份")
ax1.set_ylabel("温度 (°C)", color="coral")
ax1.tick_params(axis="y", labelcolor="coral")
ax1.set_xticks(months)
ax1.set_xticklabels([f"{m}月" for m in months])

# 创建共享 x 轴的第二个 y 轴
ax2 = ax1.twinx()
ax2.plot(months, rainfall, "b-o", linewidth=2.5, markersize=8,
         label="月降水量 (mm)")
ax2.set_ylabel("降雨量 (mm)", color="blue")
ax2.tick_params(axis="y", labelcolor="blue")

# 合并两个轴的图例
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", fontsize=9)

ax1.set_title("某城市月均温与降水量（双Y轴示例）", fontsize=14)
ax1.grid(True, axis="y", alpha=0.3)

fig.savefig("charts/18_dual_axis.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("已生成 charts/18_dual_axis.png")

# ── 8.3 保存图表的最佳实践 ──
print()
print("── 8.3 保存图表的最佳实践 ──")
print("""
  fig.savefig('chart.png',
      dpi=150,                 # 分辨率，默认100，印刷用300+
      bbox_inches='tight',     # 自动裁剪多余白边
      facecolor='white',       # 背景色
      edgecolor='none',        # 无边框
      transparent=False,       # 是否透明背景
  )
""")


print()
print("=" * 70)
print("                     Matplotlib 教程结束")
print("=" * 70)
print("""
【Matplotlib 学习路线建议】

  第一阶段（基础，1-3天）：
    - 理解 Figure、Axes、Axis 的关系
    - 掌握折线图 plot() 和散点图 scatter()
    - 学会设置标题、标签、图例、网格
    - 学会 savefig 保存图片

  第二阶段（进阶，3-5天）：
    - 各种图表类型的选择和使用场景
    - 子图布局（subplots / subplot2grid）
    - 样式定制（颜色、线型、标记、字体）
    - 双Y轴、颜色条、文本标注

  第三阶段（高级，按需学习）：
    - Seaborn（基于 matplotlib 的统计可视化，更美观）
    - Plotly（交互式图表，适合 Web 展示）
    - 自定义主题和 rcParams 配置

【速查卡片】
  颜色：r g b c m y k w
  线型：-   实线   --  虚线   :   点线   -.  点划线
  标记：o   圆    s   方     ^/\^  三角   d   菱形
        *   星    x   叉     +    加号   |   竖线
  格式速记：'r--o' = 红色虚线+圆标记

  常用 cmap（颜色映射）：viridis plasma inferno magma cividis
                        RdBu coolwarm YlOrRd Blues

  保存格式：png（通用）svg（矢量，可无限放大）pdf（论文常用）

【学习建议】
  1. 从面向对象 API (fig, ax = plt.subplots()) 开始，避免后期习惯难改
  2. 先能把图画出来，再追求美观
  3. 搜索 "matplotlib gallery" 查看官方图表示例库
  4. 日常数据探索用 pandas 的 .plot() 方法（底层仍是 matplotlib）
  5. 出版级需求考虑 Seaborn（统计图）或 Plotly（交互图）
""")

print(f"\n所有图表已保存至 {os.path.abspath('charts/')}/ 目录")
