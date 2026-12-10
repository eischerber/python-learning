# -*- coding: utf-8 -*-
"""
W4 机动题 · 白纸默写（检验是不是真懂）
============================================================
【规则】合上答案文件、合上 w4d1–w4d5，凭记忆写完再对照。
        写不出来的地方 = 没真懂的点，那才是要回去补的课。

【任务】写一个完整的类体系：
    1. 父类 MediaFile：属性 name、size；方法 describe()
    2. 子类 VideoFile(MediaFile)：多一个 duration 属性；
       重写 describe()，在父类描述后追加时长
    3. 造两个对象，打印验证

【过关标准】不查资料，一次写对，运行输出合理。
"""
# ============================================================

# TODO 38：写父类 MediaFile
#   - __init__(self, name, size)：贴上 self.name / self.size
#   - describe(self)：return 一句包含 name 和 size 的人话
#   提示：方法第一个参数是 self；函数体里用 self.xxx，不是裸 xxx。
class MediaFile:
    def __init__(self, name, size):
        self.name = name
        self.size = size
    def decribes(self):
        return f"名字{self.name}, 大小{self.size}"
    
class VideoFile(MediaFile):
    def __init__(self, name, size, duration):
        super().__init__(name,size)
        self.duration = duration
    def decribes(self):
        result = super().decribes()
        return result +f"時長{self.duration}"

# TODO 39：写子类 VideoFile，继承 MediaFile
#   - class VideoFile(MediaFile):   ← 括号里写父类名
#   - __init__(self, name, size, duration)：
#       先 super().__init__(name, size)，再 self.duration = duration
#   提示：super() = 让父类先建公共属性，别自己重复写。


# TODO 40：在 VideoFile 里重写 describe(self)
#   - 先拿父类的描述：result = super().describe()
#   - 再 return result + 追加的时长信息
#   提示：这才是"继承"的意义——复用 + 加料，不是复制粘贴。


# ============================================================
if __name__ == "__main__":
   f = MediaFile("旅行.jpg", 2048)
   g = VideoFile("片段.mp4", 4096, 120)
   print(f.decribes())
   print(g.decribes())

    # TODO 41：造两个对象（一个父类、一个子类），打印它们的描述
    #   验证：子类对象能调用父类方法，且输出里有 duration
    
