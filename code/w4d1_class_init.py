# -*- coding: utf-8 -*-
"""
W4D1 · class / __init__ / self
============================================================
【这课干什么】
把"数据"和"操作数据的方法"打包成一个 class（类）。
MediaFile 代表一个媒体文件，每个文件都有 name（文件名）和 size（字节数）。

【核心概念】
- class MediaFile:        造一个"模板"，不是具体文件
- __init__(self, ...):    造对象时自动调用，用来初始化属性
- self.NAME = 值:         给这个对象贴一个属性
- self = 对象自己          谁调用这个方法，self 就是谁

【为什么要 class】
之前你用字典 {"name": "a.jpg", "size": 100} 存数据，也能用。
但字典没有"专属方法"，谁都能乱改。class 把数据和方法绑在一起，
对象只暴露该有的行为——这是后面继承、property 的地基。

【过关标准】
实例化 2 个 MediaFile 对象，打印出各自的 name 和 size。
"""
# ============================================================

# TODO 25：定义 MediaFile 类
# 要求：
class MediaFile:
 def __init__(self, name, size):
    self.name = name 
    self.size = size

#   1. class MediaFile:
#   2. 写 __init__(self, name, size) 方法
#   3. 方法体里贴两个属性：self.name = name、self.size = size
# 提示：__init__ 前后各两个下划线，别写成一个。


# TODO 26：在下面造两个对象，打印属性
# 要求：
#   1. f1 = MediaFile("旅行.jpg", 2048)
#   2. f2 = MediaFile("片段.mp4", 4096)
#   3. 分别 print(f1.name, f1.size) 和 f2 的
# 观察：两个对象各有各的 name/size，互不干扰——这就是 self 的作用。


# ============================================================
if __name__ == "__main__":
    
    f1 = MediaFile("旅行.jpg", 2048)
    f2 = MediaFile("片段.mp4", 4096)
print(f1.name,f2.size)