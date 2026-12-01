# -*- coding: utf-8 -*-
"""
W3D2（练习版）：按扩展名分类移动文件 —— shutil + splitext
============================================================
【今天这步的原理】
D1 你只是"看见"文件。D2 要"动手整理"：把一个乱文件夹里的文件，
按扩展名自动分到 图片/文档/视频/其他 四个子文件夹里。

三个新工具：
1. os.path.splitext("旅行.jpg") → ("旅行", ".jpg")
   把文件名和扩展名拆开。注意返回的是元组，用两个变量接：
   stem, ext = os.path.splitext(name)
2. shutil.move(源完整路径, 目标完整路径) —— 移动文件（不是复制）
3. os.makedirs(文件夹路径, exist_ok=True) —— 建文件夹，
   exist_ok=True 表示"已存在就不报错"（否则重复运行会崩）

【大小写坑】".JPG" 和 ".jpg" 是两种字符串！判断前先 ext.lower()，
否则大写扩展名的文件会被误分到"其他"。

【安全铁律】folder 只能是沙盒路径（测试文件夹），
            绝不指向真实资料目录。先跑 造测试数据.py 造文件。

【怎么用这份练习】★
函数体已挖空。先自己写 → 卡住看注释提示 → 实在写不出再打开
答案_W3_完成后再打开.py（路径见文件末尾）。直接看答案＝白做。
"""
import os
import shutil

folder = r"E:\06-代码\py\py学习\测试文件夹"

# 扩展名 → 类别文件夹名。用字典，比一串 if/elif 好维护。
CATEGORY = {
     ".py": "代码", ".js": "代码", ".html": "代码",
    ".csv": "数据", ".json": "数据", ".xlsx": "数据",
}


def get_category(filename):
    """输入文件名，返回它该去的类别文件夹名。查不到 → "其他"。"""
    stem, ext = os.path.splitext(filename)
    ext = ext.lower()
    return CATEGORY.get(ext,"归档")

    # TODO 17：写 3 行代码
    #   ① stem, ext = os.path.splitext(filename)   ← 拆文件名和扩展名
    #   ② ext = ext.lower()                        ← 大小写归一化（想为什么）
    #   ③ return CATEGORY.get(ext, "其他")          ← get 第二参数=查不到的默认值
  


def main():
    for name in os.listdir(folder):
     src = os.path.join(folder,name)
     if not  os.path.isfile(src):

        continue
    category = get_category(name)
    target_dir = os.path.join(folder,category)
    os.makedirs(target_dir, exist_ok=True)
    shutil.move(src,os.path.join(target_dir  ,name))
    print(f"{name} → {category}/")
    # TODO 18：照着下面的步骤写主流程（每步一行）
    #   ① for name in os.listdir(folder): 遍历文件名
    #   ② src = 用 os.path.join 拼出源的完整路径
    #   ③ 用 os.path.isfile(src) 跳过文件夹（不是文件就 continue）
    #   ④ category = get_category(name)
    #   ⑤ target_dir = 用 os.path.join 拼出类别文件夹路径
    #   ⑥ os.makedirs(target_dir, exist_ok=True) 建文件夹
    #   ⑦ shutil.move(src, 目标文件的完整路径)
    #   ⑧ print 一行确认
  


if __name__ == "__main__":
    main()

# 【过关标准】跑一遍后再跑 造测试数据.py 重建，然后：
#   沙盒里出现 图片/文档/视频/其他 四个子文件夹，
#   "头像.PNG" 在"图片/"里（证明 lower 生效），文件总数零丢失。

# 【变式挑战】★ 做完原题再做，这是检验你有没有真懂的关键
# 把分类规则改成：.py/.js/.html → "代码"，.csv/.json/.xlsx → "数据"，
# 其余 → "归档"。要求：只改 CATEGORY 字典和一个默认值，函数体一行都不许动。
# 如果你发现确实不用改函数体——恭喜，你理解了"数据驱动"的写法。

# 【答案位置】E:\06-代码\py\py学习\code\答案_W3_完成后再打开.py
#            做完 + 跑通 + 变式挑战都写了，才准打开。
