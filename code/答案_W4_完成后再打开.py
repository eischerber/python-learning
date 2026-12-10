# -*- coding: utf-8 -*-
"""
⚠️ W4 完整答案 —— 只有做完练习、跑通、能口头讲清，才准打开本文件。
============================================================
如果你是"还没做就先打开"，现在关掉它，回到 w4d1。
看答案会给你一种"我懂了"的错觉，但那种懂在合上文件后就消失了。

W4 是面向对象（上），你之前明确说 struct/class 的方法概念没学——
这一周节奏放慢，每个答案都附【为什么】。做完一课对一课的答案。
"""
# ============================================================
# W4D1 答案
# ============================================================

class MediaFile:
    def __init__(self, name, size):
        self.name = name       # self = 正在造的那个对象；贴属性
        self.size = size

# 【为什么】class 是模板，__init__ 是"出厂设置"。造对象 f1 = MediaFile(...) 时，
#   Python 自动调 __init__，并把 f1 自己塞进第一个参数 self。
#   self.name = name 的意思是：把这个对象的 name 设成传进来的值。

f1 = MediaFile("旅行.jpg", 2048)
f2 = MediaFile("片段.mp4", 4096)
print(f1.name, f1.size)   # 旅行.jpg 2048
print(f2.name, f2.size)   # 片段.mp4 4096
# 【为什么】两个对象各有各的属性，改 f1.name 不影响 f2 —— self 就是这份隔离的关键。

print("=" * 50)

# ============================================================
# W4D2 答案
# ============================================================

class MediaFile2:
    def __init__(self, name, size):
        self.name = name
        self.size = size

    def describe(self):
        return f"文件：{self.name}，大小：{self.size} 字节"

f = MediaFile2("旅行.jpg", 2048)
print(f.describe())
# 【为什么方法 vs 函数】
#   函数是独立的：describe(f) 手动把 f 传进去。
#   方法是挂在对象上的：f.describe() —— Python 自动把 f 塞进 self。
#   所以定义时第一个参数必须叫 self（名字可换但约定叫 self），用来接住调用者。

print("=" * 50)

# ============================================================
# W4D3 答案
# ============================================================

class MediaFile3:
    def __init__(self, name, size):
        self.name = name
        self.size = size

    def describe(self):
        return f"文件：{self.name}，大小：{self.size} 字节"


class ImageFile(MediaFile3):
    def __init__(self, name, size, resolution):
        super().__init__(name, size)     # 先让父类建好 name/size
        self.resolution = resolution     # 再补自己独有的

    def describe(self):
        result = super().describe()      # 复用父类的描述
        return result + f"，分辨率：{self.resolution}"

img = ImageFile("旅行.jpg", 2048, "1920x1080")
print(img.describe())
# 【为什么 super()】子类继承父类，公共属性（name/size）让父类建，
#   子类只管自己多的（resolution）。super().describe() 同理——
#   先拿父类的方法结果，再追加自己的料，一行不重复。

print("=" * 50)

# ============================================================
# W4D4 答案
# ============================================================

class MediaFile4:
    def __init__(self, name, size):
        self.name = name
        self.size = size

    def __str__(self):
        return f"MediaFile({self.name}, {self.size}B)"

    def __repr__(self):
        return self.__str__()

f = MediaFile4("旅行.jpg", 2048)
print(f)           # MediaFile(旅行.jpg, 2048B)
print(repr(f))     # MediaFile(旅行.jpg, 2048B)
# 【为什么】魔法方法必须 return 字符串，不能 print。
#   print(f) 内部会调 str(f) → 触发 __str__。
#   没定义时显示 <__main__.MediaFile object at 0x...>，那是内存地址，人看不懂。

print("=" * 50)

# ============================================================
# W4D5 答案
# ============================================================

class MediaFile5:
    UNIT = "MB"                          # 类变量：所有对象共享

    def __init__(self, name, size):
        self.name = name
        self.size = size

    @property
    def size_mb(self):
        return round(self.size / 1024 / 1024, 2)

f = MediaFile5("旅行.jpg", 2 * 1024 * 1024)
print(f.size_mb, f.UNIT)       # 2.0 MB —— 注意 size_mb 无括号
f.size = 5 * 1024 * 1024
print(f.size_mb)               # 5.0 —— 改 size 后自动跟着变
# 【为什么 @property】它把方法伪装成属性：访问 f.size_mb 时自动调函数现算。
#   不存缓存值，所以源数据一变，结果立刻对——这正是"计算属性"的意义。
