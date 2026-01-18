import numpy as np
import matplotlib.pyplot as plt

# 1. 提取表4中二极管反向的伏安原始数据（电压U & 电流I）
voltage = np.array([
    -0.001933, 0.098559, 0.198406, 0.298575, 0.398422, 0.498592, 0.599405,
    0.698608, 0.798456, 0.898625, 0.998472
])
current = np.array([
    7.03E-06, 3.81E-06, 3.81E-06, 3.81E-06, 3.81E-06, 7.03E-06, 3.81E-06,
    5.90E-07, 3.81E-06, 3.81E-06, 3.81E-06
])

# 2. 绘制I-U图（横坐标=电压U，纵坐标=电流I，仅连接数据点）
plt.figure(figsize=(10, 6))
# 绘制带数据点的连线（x=电压，y=电流，marker显示实测点）
plt.plot(voltage, current, color='#1f77b4', marker='s', markersize=5, linewidth=2,
          alpha=0.8)

# 3. 图表样式优化
plt.xlabel('$U$ (V)', fontsize=12)  # 横坐标：电压U
plt.ylabel('$I$ (A)', fontsize=12)  # 纵坐标：电流I
plt.legend(fontsize=11)
plt.grid(True, linestyle='--', alpha=0.7)

# 4. 保存高清图片
plt.savefig('diode_reverse_iu_curve.png', dpi=300, bbox_inches='tight')
plt.close()

print("二极管反向I-U图绘制完成！图片已保存为 'diode_reverse_iu_curve.png'")