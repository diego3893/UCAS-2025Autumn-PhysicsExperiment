import numpy as np
import matplotlib.pyplot as plt

# 原始数据
mu = np.array([3.2e-3, 2.1e-3, 5.5e-3, 3.5e-3, 5.5e-3])
f1 = np.array([50.8, 60.2, 39.8, 53.44, 40.7])

# 计算自然对数
ln_mu = np.log(mu)
ln_f = np.log(f1)

# 线性拟合（lnf = k·lnμ + b）
k, b = np.polyfit(ln_mu, ln_f, deg=1)

# 生成拟合线数据
x_fit = np.linspace(min(ln_mu), max(ln_mu), 100)
y_fit = k * x_fit + b

# 绘图
plt.figure(figsize=(8, 6))
# 数据点
plt.scatter(ln_mu, ln_f, color='darkblue')
# 拟合线
plt.plot(x_fit, y_fit, color='crimson', linestyle='-')
# 拟合函数式
plt.text(0.1, 0.9, f'lnf = {k:.2f}·lnμ + {b:.2f}', 
         transform=plt.gca().transAxes, fontsize=12)

# 图表装饰
plt.xlabel('lnμ')
plt.ylabel('lnf')
plt.legend()
plt.grid(alpha=0.3)

# 保存图片
plt.savefig('lnf_lnmu_fit.png', dpi=300, bbox_inches='tight')
plt.show()

# 输出拟合参数
print(f"拟合斜率k ≈ {k:.2f}，截距b ≈ {b:.2f}")