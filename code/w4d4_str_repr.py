# -*- coding: utf-8 -*-
"""
W4D4 · __str__ / __repr__
============================================================
【这课干什么】
控制 print(对象) 时显示什么，把 <__main__.MediaFile object at 0x...> 换成人话。

【两个魔法方法】
- __str__ :  给普通用户看。print(对象)、str(对象) 调用它。
- __repr__:  给程序员看。直接敲对象名、调试时调用它，要尽量能"复现对象"。

【为什么要有它】
不做这课，print(f1) 出来一串内存地址，没人看得懂。
做了之后 print(f1) 直接显示"文件：旅行.jpg，大小：2048 字节"——
调试时一眼看出对象里是什么，这是最基本的开发体验。

【过关标准】
print(对象) 输出人话，不再是 <__main__.xxx object at 0x...>。
"""
# ============================================================

class MediaFile:
    def __init__(self, name, size):
        self.name = name
        self.size = size
    def __repr__(self):
        return self.__str__()
    def __str__(self):
        return f"MediaFile({self.name},{self.size}B)"
   
        
    # TODO 32：写 __str__(self)
    # 要求：return 一句人话，例：f"MediaFile({self.name}, {self.size}B)"
    # 注意：魔法方法必须 return 字符串，不能 print！
 

    # TODO 33：写 __repr__(self)
    # 省事写法：先让 __repr__ 调用 __str__ 即可 → return self.__str__()
    # （标准做法应返回能重建对象的形式，入门阶段先这样，能跑就行）
    


# ============================================================
if __name__ == "__main__":
    f = MediaFile("旅行.jpg", 2048)
    # TODO 34：分别 print(f) 和 print(repr(f))，确认都输出人话
    print(f)
    print(repr(f))
