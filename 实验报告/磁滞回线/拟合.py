import matplotlib.pyplot as plt
import numpy as np
from scipy.ndimage import gaussian_filter1d

# 1. 按磁滞回线物理路径整理数据（下降沿+上升沿，形成闭合环）
# 下降沿：正饱和 → 负饱和（H从大到小，B从大到小）
down_points = [
    (45.9, 0.56),    # 正饱和 S
    (16.8, 0.42),    # 下降沿点1
    (3.2, 0.24),     # 下降沿点2
    (0, 0.09),       # 下降沿剩磁区
    (-8.4, 0),       # 下降沿Hc附近
    (-14.9, -0.15),  # 下降沿点3
    (-47.8, -0.49)   # 负饱和 S'
]

# 上升沿：负饱和 → 正饱和（H从小到大，B从小到大）
up_points = [
    (-47.8, -0.49),  # 负饱和 S'（与下降沿终点重合）
    (-14.9, -0.27),  # 上升沿点4
    (-8.4, -0.18),   # 上升沿Hc附近
    (0, -0.13),      # 上升沿剩磁区
    (3.2, 0),        # 上升沿Hc附近
    (16.8, 0.31),    # 上升沿点2
    (45.9, 0.56)     # 正饱和 S（与下降沿起点重合，闭合曲线）
]

# 2. 提取下降沿和上升沿的H、B
x_down, y_down = zip(*down_points)
x_up, y_up = zip(*up_points)

# 3. 生成密集插值点 + 高斯平滑（确保曲线闭合）
def generate_smooth_curve(x, y, num_points=500, sigma=2):
    """生成密集点并高斯平滑，支持非单调x（磁滞回线场景）"""
    # 线性插值生成密集点（x按原始顺序，无需强制单调）
    x_dense = np.linspace(min(x), max(x), num_points)
    y_dense = np.interp(x_dense, x, y)
    # 高斯平滑
    y_smooth = gaussian_filter1d(y_dense, sigma=sigma)
    return x_dense, y_smooth

# 处理下降沿（保持H从大到小的顺序）
x_down_dense = np.linspace(max(x_down), min(x_down), 500)  # 从大到小
y_down_dense = np.interp(x_down_dense, x_down, y_down)
y_down_smooth = gaussian_filter1d(y_down_dense, sigma=2)

# 处理上升沿（H从小到大）
x_up_dense = np.linspace(min(x_up), max(x_up), 500)
y_up_dense = np.interp(x_up_dense, x_up, y_up)
y_up_smooth = gaussian_filter1d(y_up_dense, sigma=2)

# 4. 绘图（平滑闭合曲线 + 原始点 + 坐标标注）
plt.figure(figsize=(10, 8))

# 绘制平滑磁滞回线（下降沿+上升沿，形成闭合环）
plt.plot(x_down_dense, y_down_smooth, color='blue', linewidth=2, label='下降沿（平滑）')
plt.plot(x_up_dense, y_up_smooth, color='blue', linewidth=2, label='上升沿（平滑）')  # 同色闭合

# 标记原始数据点
all_points = down_points + up_points[1:-1]  # 去重（排除首尾重复点）
x_all = [p[0] for p in all_points]
y_all = [p[1] for p in all_points]
plt.scatter(x_all, y_all, color='red', s=60, zorder=5, label='原始数据点')

# 标注坐标（动态偏移避免重叠）
for (xi, yi) in all_points:
    x_offset = 1.0 if xi >= 0 else -4.0
    y_offset = 0.03 if yi >= 0 else -0.07
    plt.text(
        xi + x_offset, yi + y_offset,
        f'({xi:.1f}, {yi:.2f})',
        fontsize=8, color='black', zorder=6
    )

# 坐标轴设置（纵轴-0.6~0.6，分度0.05）
plt.ylim(-0.6, 0.6)
plt.yticks(np.arange(-0.6, 0.61, 0.05))
plt.xlim(min(x_all) - 5, max(x_all) + 5)

# 格式与图例
plt.xlabel('磁场强度 $H$', fontsize=12)
plt.ylabel('磁感应强度 $B$', fontsize=12)
plt.title('铁磁材料饱和磁滞回线（平滑闭合）', fontsize=14)
plt.grid(True, linestyle='--', alpha=0.7)
plt.axhline(y=0, color='black', linestyle='--', alpha=0.5)
plt.axvline(x=0, color='black', linestyle='--', alpha=0.5)
plt.legend(fontsize=10)
plt.tight_layout()

# 保存并显示
plt.savefig('correct_hysteresis_loop_final.png', dpi=300, bbox_inches='tight')
