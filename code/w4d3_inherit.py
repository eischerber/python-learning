# -*- coding: utf-8 -*-
"""
W4D3 · 继承 ImageFile(MediaFile)
============================================================
【这课干什么】
让一个类"继承"另一个类的属性和方法，少写重复代码。

【核心概念】
- class ImageFile(MediaFile):   ImageFile 是子类，MediaFile 是父类
- 子类自动拥有父类的所有方法（如 describe）
- super().__init__(...)        调用父类的初始化，把公共属性先设好

【为什么要 super()】
ImageFile 既要 name/size（父类有的），又要 resolution（自己多的）。
不写 super()，父类的 name/size 就不会被初始化，对象缺胳膊少腿。
super() = "先让爸爸把他的部分建好，我再补我的"。

【过关标准】
子类对象能调用父类的 describe()，也能打印自己的 resolution。
"""
# ============================================================

class MediaFile:
    def __init__(self, name, size):
        self.name = name
        self.size = size

    def describe(self):
        return f"文件：{self.name}，大小：{self.size} 字节"


class ImageFile(MediaFile):
    # TODO 29：写子类的 __init__(self, name, size, resolution)
    def __init__(self, name, size, resolution):
        super().__init__(name, size)
        self.resolution = resolution
   
    

    # TODO 30：
    def describe(self):
        result = super().describe()
        return result + f", 分辨率：{self.resolution}"
    # 重写 describe(self)，在父类信息后追加分辨率
    # 提示：先 result = super().describe()  拿到父类那句话，
    #       再 return result + f"，分辨率：{self.resolution}"
    # 这样"调用父类方法 + 加自己的料"，正是继承的精髓。
   


# ============================================================
if __name__ == "__main__":
    img = ImageFile("旅行.jpg", 2048, "1920x1080")
    print(img.describe())
    # TODO 31：打印 img.describe()，确认父类的信息和分辨率都在
    pass

