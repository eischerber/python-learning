# -*- coding: utf-8 -*-
"""
W3D2（项目1核心）：按扩展名分类移动文件 —— shutil + splitext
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
"""
import os
import shutil

folder = r"E:\06-代码\py\py学习\测试文件夹"

# 扩展名 → 类别文件夹名。用字典，比一串 if/elif 好维护。
CATEGORY = {
    ".jpg": "图片", ".jpeg": "图片", ".png": "图片", ".gif": "图片",
    ".txt": "文档", ".docx": "文档", ".pdf": "文档",
    ".mp4": "视频", ".mov": "视频",
}


def get_category(filename):
    """输入文件名，返回它该去的类别文件夹名。查不到 → "其他"。"""
    stem, ext = os.path.splitext(filename)   # 拆出扩展名
    return CATEGORY.get(ext.lower(), "其他")  # lower 处理大小写；get 给默认值


def main():
    for name in os.listdir(folder):
        src = os.path.join(folder, name)         # 源：完整路径（D1 的 skill）
        if not os.path.isfile(src):              # 只处理文件，跳过文件夹
            continue
        category = get_category(name)
        target_dir = os.path.join(folder, category)
        os.makedirs(target_dir, exist_ok=True)   # 类别文件夹不存在就建
        dst = os.path.join(target_dir, name)
        shutil.move(src, dst)                    # 移动！
        print(f"{name} → {category}/")


if __name__ == "__main__":
    main()

# 【过关标准】跑一遍后再跑 造测试数据.py 重建，然后：
#   沙盒里出现 图片/文档/视频/其他 四个子文件夹，
#   "头像.PNG" 在"图片/"里（证明 lower 生效），文件总数零丢失。
