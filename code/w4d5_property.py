# -*- coding: utf-8 -*-
"""
W4D5 · @property 与类变量
============================================================
【这课干什么】
把一个"算出来的值"伪装成属性来用，再认识类变量。

【@property 是什么】
- 普通方法：要加括号调用 f.size_mb()
- property：  像属性一样直接访问 f.size_mb（无括号）
但背后其实是函数在算——"取值时自动算一次"。

【为什么要用它】
size 是字节数（2048），想显示 MB。
写成 property 后，改了 f.size，f.size_mb 自动跟着变；
不用手动同步一个"缓存的 MB 值"——这就是"计算属性"的价值。

【类变量 vs 实例属性】
- 类变量：写在 class 里、方法外，所有对象共享一份（如 UNIT = "MB"）
- 实例属性：self.xxx，每个对象各自一份
【过关标准】
改 size 后 size_mb 跟着变。
"""
# ============================================================

class MediaFile:
    UNIT = "MB"

    # TODO 35：定义类变量 UNIT = "MB"（写在 class 里、__init__ 外，不缩进进方法）
    # 它是全类共享的单位名，所有对象都能用 self.UNIT 访问到
    def __init__(self, name, size):
        self.name = name
        self.size = size

    @property
    def size_mb(self):
        return round(self.size / 1024 /1024, 2)
    
    # TODO 36：写 @property 装饰的计算属性 size_mb
    # 要求：
    #   1. 上面一行写 @property
    #   2. def size_mb(self):
    #   3. return round(self.size / 1024 / 1024, 2)
    # 关键：调用时不加括号 → f.size_mb（不是 f.size_mb()）
    


# ============================================================
if __name__ == "__main__":
    f = MediaFile("旅行.jpg", 2 * 1024 * 1024)
    # TODO 37：打印 f.size_mb（应为 2.0），再改 f.size = 5 * 1024 * 1024，
    #         重新打印，确认变成 5.0 —— 证明 property 每次现算。
    f.size = 5*1024*1024
    print(f.size_mb)
   
