import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# _font = 'Arial'
_font = 'Times New Roman'

# 数据组数
num = 96
font = {'fontsize':18,
    'fontname':_font,
    'fontweight':'bold'
}
legendfont = {'family': _font,  # 字体
    'style': 'normal',
    'size': 13,  # 字号
    'weight': 'bold'  # 是否加粗，不加粗
}
ticksfont = {'labelsize': 14
}

# 读取已有数据
df = pd.read_excel(r'data.xlsx')
x1 = np.mat(df['Ni'].iloc[:num])
x2 = np.mat(df['Fe'].iloc[:num])
x3 = np.mat(df['Co'].iloc[:num])
x4 = np.mat(df['Mn'].iloc[:num])
x5 = np.mat(df['Mo'].iloc[:num])
y = np.mat(df['OverPotential (mV)'].iloc[:num]).T
X = np.concatenate((x1,x2,x3,x4,x5),axis=0).T

# visualization

import matplotlib.pyplot as plt

# 第1张图
fig, ax1 = plt.subplots(figsize=(7.2, 4.8), dpi=150)

# 创建第1个y轴
x = []
for i in range(num-36):
    x.append(i+1)

ax1.plot(x, x1[:, 36:num].tolist()[0], '.',color='red')
ax1.plot(x, x2[:, 36:num].tolist()[0], '.',color='yellow')
ax1.plot(x, x3[:, 36:num].tolist()[0], '.',color='green')
ax1.plot(x, x4[:, 36:num].tolist()[0], '.',color='blue')
ax1.plot(x, x5[:, 36:num].tolist()[0], '.',color='orange')

ax1.set_xlabel('Iteration',**font)
ax1.set_ylabel('Percentage of element (%)',**font)

ax1.legend(['Ni','Fe','Co','Mn','Mo'], loc='upper left', frameon=False, prop=legendfont,ncol=5)
ax1.set_ylim([0,100])

ax1.tick_params(axis='x', **ticksfont)
ax1.tick_params(axis='y', **ticksfont)

# 创建第2个y轴
ax2 = ax1.twinx()
ax2.set_ylabel('Over potential (mV)',**font)
ax2.set_ylim([200,290])
ax2.set_yticks([200,220,240,260,280,300])
ax2.plot(x, y.T[:, 36:num].tolist()[0],'k--o',)

ax2.tick_params(axis='y', **ticksfont)

labels = ax1.get_xticklabels() + ax1.get_yticklabels() + ax2.get_yticklabels()
[label.set_fontweight('bold') for label in labels]

# 第2张图
plt.figure(figsize=(7.2, 4.8), dpi=150)
ymin = []
for i in range(num-36):
    if ymin == [] or y.T[:, 36+i] <= np.min(ymin):
        ymin.append(y.T[:, 36+i])
    else:
        ymin.append(np.min(ymin))
plt.plot(x,ymin,'--')
plt.plot(x, y.T[:, 36:num].tolist()[0], '*',color='black')

plt.xlabel('Iteration',**font)
plt.ylabel('Over potential (mV)',**font)

plt.legend(['Optimum found'], frameon=False,  prop=legendfont)

plt.yticks([230,240,250,260,270,280,290], size=14, weight='bold')
plt.xticks(size=14, weight='bold')

plt.rcParams['font.sans-serif'] = _font
plt.show()
