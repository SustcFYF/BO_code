import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# 数据组数
num = 96

# _font = 'Arial'
_font = 'Times New Roman'

font = {'fontsize':22.5,
    'fontname':_font,
    'fontweight':'bold'
}
legendfont = {'family': _font,  # 字体
    'style': 'normal',
    'size': 12,  # 字号
    'weight': 'bold'  # 是否加粗，不加粗
}
ticksfont = {'labelsize': 14
}
plt.rcParams['font.sans-serif'] = _font

# 读取已有数据
df = pd.read_excel(r'data.xlsx')
x1 = np.mat(df['Ni'].iloc[:num])
x2 = np.mat(df['Fe'].iloc[:num])
x3 = np.mat(df['Co'].iloc[:num])
x4 = np.mat(df['Mn'].iloc[:num])
x5 = np.mat(df['Mo'].iloc[:num])
y = np.mat(df['OverPotential (mV)'].iloc[:num]).T
X = np.concatenate((x1,x2,x3,x4,x5),axis=0).T

import numpy as np
import matplotlib.pyplot as plt

# 创建一个极坐标图
fig = plt.figure(figsize=(6, 6))
ax = fig.add_subplot(111, polar=True)

# 角度
angles = np.linspace(0, 2*np.pi, 5, endpoint=False)
angles = np.concatenate((angles, [angles[0]]))

# 绘制五个点，根据输出数据大小来设定点的颜色
vmin=230
vmax=290
norm = plt.Normalize(vmin=230, vmax=290)
cmap = plt.cm.coolwarm_r
isp=True

# 将数据转化半径
for i in range(0, 11):
    x_ = X[i].tolist()[0]
    y_ = y[i].tolist()[0]
    values = np.concatenate((x_, [x_[0]]))
    color_ = (y_[0] - vmin) / (vmax - vmin)

    # 绘制雷达图
    if isp:
        ax.plot(angles, values, color=cmap(color_), marker='o', linestyle='-', linewidth=2)
    # isp = not isp
    ax.plot(angles, values, color='gray', marker='o', linestyle='-', linewidth=2)
    # ax.fill(angles, values, alpha=0.25)

# x_=[]
# y_=[]
# cnt = 0
# # 将数据转化半径
# for i in range(36,num):
#     # if y[i]>269 and cnt<12:
#     # if y[i]<252 and cnt<12:
#         x_ = X[i].tolist()[0]
#         y_ = y[i].tolist()[0]
#         values = np.concatenate((x_, [x_[0]]))
#         color_ = (y_[0] - vmin) / (vmax - vmin)

#         # 绘制雷达图
#         ax.plot(angles, values, color=cmap(color_), marker='o', linestyle='-', linewidth=2)
#         cnt+=1
#         print(cnt)
#         # ax.fill(angles, values, alpha=0.25)

# 添加colorbar
cbar = fig.colorbar(plt.cm.ScalarMappable(cmap=cmap, norm=norm), shrink=0.5)
cbar.set_label('Over potential (mV)', **font)
cbar.ax.set_position([0.82, 0.15, 0.05, 0.7])
cbar.ax.tick_params(axis='x', **ticksfont)
cbar.ax.tick_params(axis='y', **ticksfont)

# 设置轴标签和范围
ax.set_thetagrids(angles[:-1] * 180/np.pi, ['Ni', 'Fe', 'Co', 'Mn', 'Mo'])
ax.tick_params(axis='x', labelsize=18)
ax.tick_params(axis='y', **ticksfont)
ax.set_ylim(0, 60)
# plt.savefig('D:/Desktop/all.png', dpi=300)

labels = ax.get_xticklabels() + ax.get_yticklabels() + cbar.ax.get_xticklabels() + cbar.ax.get_yticklabels()
[label.set_fontweight('bold') for label in labels]
plt.savefig('./plot/a1.png')
plt.show()