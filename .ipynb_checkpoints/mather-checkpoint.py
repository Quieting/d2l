import math
import numpy as np
import torch
import random

def normal(x, mu, sigma):
    """
    计算x的正太分布函数值: $f(x) = \\frac{1}{\\sigma \\sqrt{2\\pi } } e^{-\\frac{(x-u)^2}{2\\sigma ^2}}$
    :param x: 自变量数据
    :param mu: 均值
    :param sigma:标准差
    """
    p = 1 /(sigma * math.sqrt(2 * math.pi))
    return p * np.exp(-((x-mu)**2 / (2*sigma**2 )))


def synthetic_data(w, b, num_examples):
    """
    返回符合线性函数 y = Xw+b+噪声的 样本数据
    X 分布符合均值为1，标准差为1的正太分布
    :param w:样本权重
    :param b:偏置
    :param num_examples:样本数量
    """
    # torch.normal(mean, std, size, *, out=None) → Tensor
    # torch.normal(2, 3, size=(1, 4))
    X = torch.normal(0, 1, (num_examples, len(w)))
    y = torch.matmul(X, w) + b
    print(f'y.shape:{y.shape}')
    y += torch.normal(0, 0.01, y.shape)
    return X, y.reshape((-1, 1))


def data_iter(batch_size, features, labels, is_shuffle=True):
    """
    数据迭代器，将样本和目标值按batch_size
    大小分批次返回，支持随机获取数据
    """
    num_examples = len(features)
    indices = list(range(num_examples))

    if is_shuffle:
        random.shuffle(indices)
    for i in range(0, num_examples, batch_size):
        batch_indices = torch.tensor(indices[i:min(i+batch_size, num_examples)])
        yield features[batch_indices], labels[batch_indices]


def linreg(X, w, b):
    return torch.matmul(X, w) + b

def squared_loss(y_hat, y):
    return (y_hat - y.reshape(y_hat.shape)) ** 2 / 2

def sgd(params, lr, batch_size):
    with torch.no_grad():
        for param in params:
            param -= lr*param.grad/batch_size
            param.grad.zero_()

