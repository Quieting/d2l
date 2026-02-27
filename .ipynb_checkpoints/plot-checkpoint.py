import torch 
import math
import numpy as np
from matplotlib import pyplot as plt
# from matplotlib import figure, subplot

class axis:
    """
    定义一条坐标轴，包含标签、长度
    """
    def __init__(self, start, end, step,  ticks):
        """
        定义一条坐标轴有两种方式：
         -- 通过start、end、step参数分别控制坐标轴的长度和间隔
         -- 直接输入坐标轴的显示的值
        """
        if ticks:
            self.ticks = ticks
            return 
        if start and end :
            if step is none:
                step = (end-start)/10
            ticks = np.arange(start, end, step)
        self.ticks = ticks

class Figure:
    """
    定义一个直角坐标系，包含原点、坐标轴，默认将原点显示在坐标轴中间
    """
    def __init__(self, x=None, y=None, title=None):
        """
        封装matpotlib 的 figure 对象
        :param y:y轴设置
        :param x:x轴设置
        :param title:坐标轴标题
        """
        self.figure, self.ax = plt.subplots()
        # 设置X轴
        # if x and isinstance(x, axis):

        # # 设置Y轴
        # if y and isinstance(y, axis):

        # 设置标题
        if title:
            self.ax.set_title(title)
        
        #  设置坐标轴在原点
        self.ax.spines['right'].set_color('none')
        self.ax.spines['top'].set_color('none')
        self.ax.xaxis.set_ticks_position('bottom')
        self.ax.spines['bottom'].set_position(('data',0))
        self.ax.yaxis.set_ticks_position('left')
        self.ax.spines['left'].set_position(('data',0))

    def plot(self,Y,X=None,label=None):
        """
        新增函数图像
        :param y:y轴数据
        :param x:x轴数据，如果没有默认从 0 递增
        :param label:x轴数据，如果没有默认从 0 递增
        """
        if X is None:
            X = np.arange(len(Y)) + 1
        self.ax.plot(X,Y, label=label)
        self.ax.legend(loc="upper left")
