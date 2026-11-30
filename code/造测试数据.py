# -*- coding: utf-8 -*-
"""
造测试数据 —— 在安全沙盒里生成一堆假文件
============================================================
【为什么需要它】
W3 项目要"移动文件"，绝对不能拿真文件夹练手（误移就找不回来）。
所以先造一个全是假文件的沙盒，专门用来测试整理器。

【它做了什么】
在 测试文件夹 里生成：
  - 图片组：旅行.jpg、头像.PNG（大写扩展名，测大小写）、截图.png
  - 文档组：笔记.txt、简历.docx
  - 视频组：片段.mp4
  - 边界组：README（无扩展名）、data.tar.gz（双扩展名）、音乐.mp3（不在分类表）
  - 一个真的子文件夹（测"只处理文件不处理文件夹"）

【安全】只在固定沙盒路径下写，碰不到别的地方。
         重复运行会清空沙盒重建——注意：只删这个我们自己建的沙盒。
"""
import os
import shutil

SANDBOX = r"E:\06-代码\py\py学习\测试文件夹"

FAKE_FILES = [
    "旅行.jpg",
    "头像.PNG",        # 大写扩展名 —— 测大小写归一化
    "截图.png",
    "笔记.txt",
    "简历.docx",
    "片段.mp4",
    "README",          # 无扩展名 —— 边界测试
    "data.tar.gz",     # 双扩展名 —— splitext 只认最后一个（.gz）
    "音乐.mp3",        # 不在分类表 —— 归"其他"
]


def main():
    # 沙盒已存在就整个删掉重建，保证每次测试数据干净
    if os.path.exists(SANDBOX):
        shutil.rmtree(SANDBOX)
    os.makedirs(SANDBOX)

    for name in FAKE_FILES:
        path = os.path.join(SANDBOX, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"这是假文件：{name}\n")   # 内容无所谓，整理器只看扩展名

    os.makedirs(os.path.join(SANDBOX, "这是个文件夹"))  # 测"跳过文件夹"

    print(f"已在沙盒生成 {len(FAKE_FILES)} 个假文件 + 1 个子文件夹：")
    print(f"   {SANDBOX}")
    for name in os.listdir(SANDBOX):
        print("   -", name)


if __name__ == "__main__":
    main()
