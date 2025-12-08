from digilock_remote import Digilock_UI
import matplotlib.pyplot as plt

from digilock_remote import Pid_output_enum

dui = Digilock_UI("10.66.192.200", 60002)

analogP = 0.0
dui.set_numeric("analog:proportional", analogP)

analogP = dui.query_numeric("analog:proportional")
pid1_gain = dui.query_numeric("pid1:gain")
print(analogP)
print(pid1_gain)

dui.set_enum("pid2:output",Pid_output_enum.DCC_Iset)

print(dui.query_range("pid2:output"))
print(dui.query_enum("pid2:output"))

dui.set_bool("pid2:limit:enable",True)
print(dui.query_bool("pid2:limit:enable"))

autolock_enable = dui.query_bool("autolock:enable")
print(autolock_enable)

autolock_relock_enable = dui.query_bool("autolock:relock:enable")
print(autolock_relock_enable)

graph1 = dui.query_graph("autolock:display:graph")
print(graph1.shape)

num_channels = graph1.shape[1]  # 获取实际通道数 (这里是 4)

# 计算合适的子图布局 (例如 2x2 对于 4 个通道)
rows = (num_channels + 1) // 2  # 向上取整除以 2，尽量排成 2 列
cols = 2 if num_channels > 1 else 1
if num_channels == 1:
    rows, cols = 1, 1
    
figsize = (5 * cols, 4 * rows)  # 根据子图数量调整画布大小
fig1, axs = plt.subplots(rows, cols, figsize=figsize, constrained_layout=True)

# 如果只有一个子图，axs 可能不是数组，需要特殊处理
if num_channels == 1:
    axs = [axs]  # 转成列表
else:
    axs = axs.flatten()  # 展平，便于遍历

# 绘制每个通道
for i in range(num_channels):
    axs[i].plot(graph1[:, i])
    axs[i].set_title(f'Channel {i}')  # 可选：添加标题

# 如果子图数量少于布局格子数，隐藏多余的子图
total_subplots = rows * cols
for j in range(num_channels, total_subplots):
    fig1.delaxes(axs[j])

for count, ax in enumerate(axs.flatten()):
    ax.plot(graph1[:,count])
dui.close()
plt.show()
