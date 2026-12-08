# -*- coding: utf-8 -*-
"""
W4D2 · 实例方法 describe()
============================================================
【这课干什么】
给 MediaFile 加一个"属于对象自己的函数"——方法（method）。

【方法 vs 函数（本课的口头考点）】
- 函数：独立存在，参数传什么就用什么。例：len(x)、find_range(lst)
- 方法：挂在对象上，第一个参数 self 自动收到"调用它的那个对象"。
        例：f1.describe() —— f1 会自动传给 describe 的 self。

【为什么第一个参数必须是 self】
f1.describe() 等价于 MediaFile.describe(f1)。
Python 把 f1 偷偷塞进第一个参数，所以方法定义必须有 self 接住
否则参数对不上，报错。

【过关标准】
f.describe() 打印出这个文件的信息，并能口头说清"方法 vs 函数"的区别。
"""
# ============================================================

class MediaFile:
    def __init__(self, name, size):
        self.name = name
        self.size = size

    # TODO 27：加实例方法 describe(self)
    def describe(self):
        return f"文件：{self.name}，大小：{self.size} 字节"
    # 要求：
    #   1. def describe(self):   ← 参数必须写 self
    #   2. 里面 return 或 print 一句话，用到 self.name 和 self.size
    #      例：f"文件：{self.name}，大小：{self.size} 字节"
    # 关键：这里用 self.name，不是 name —— name 是局部变量，出了 __init__ 就没了。
  

# ============================================================
if __name__ == "__main__":
    f = MediaFile("旅行.jpg", 2048)
    g = MediaFile("片段.mp4", 4096)
    # TODO 28：调用 f.describe()，看输出
    # 然后再造一个对象 g 调 describe()，确认两个文件信息不同。
    print(f.describe())
    print(g.describe())

