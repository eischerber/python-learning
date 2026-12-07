# -*- coding: utf-8 -*-
"""
⚠️ W3 完整答案 —— 只有做完练习、跑通、写完变式挑战，才准打开本文件。
============================================================
如果你是"还没做就先打开"，现在关掉它，回到 w3d2/w3d3。
看答案会给你一种"我懂了"的错觉，但那种懂在合上文件后就消失了。

下面把 W3D2 / W3D3 / W3D5 的答案按函数拆开，
每个答案都附【为什么这么写】——不是让你抄，是让你做完之后对答案用。
"""
import os
import shutil

folder = r"E:\06-代码\py\py学习\测试文件夹"

CATEGORY = {
    ".jpg": "图片", ".jpeg": "图片", ".png": "图片", ".gif": "图片",
    ".txt": "文档", ".docx": "文档", ".pdf": "文档",
    ".mp4": "视频", ".mov": "视频",
}

# ============================================================
# W3D2 答案
# ============================================================

def w3d2_get_category(filename):
    stem, ext = os.path.splitext(filename)     # ① 拆出扩展名 ".jpg"
    return CATEGORY.get(ext.lower(), "其他")   # ② lower 处理大小写；③ get 给默认值
# 【为什么】直接 CATEGORY[ext] 遇到没登记的扩展名会 KeyError 崩掉；
#   .get(ext, "其他") 查不到就返回"其他"，一行代码消灭一整类 bug。


def w3d2_main():
    for name in os.listdir(folder):
        src = os.path.join(folder, name)          # listdir 只给名字，必须拼完整路径
        if not os.path.isfile(src):               # 跳过文件夹，否则 move 会搬走整个目录
            continue
        category = w3d2_get_category(name)
        target_dir = os.path.join(folder, category)
        os.makedirs(target_dir, exist_ok=True)    # 重复运行不报错的关键
        shutil.move(src, os.path.join(target_dir, name))
        print(f"{name} → {category}/")
# 【为什么 os.listdir 里的文件夹要跳过】它把子文件夹也列进来了，
#   os.path.isfile 是"只处理文件"的守门员。


# ============================================================
# W3D3 答案
# ============================================================

def w3d3_safe_name(target_dir, name):
    if not os.path.exists(os.path.join(target_dir, name)):
        return name                               # 不冲突，原名直接用（提前返回）
    stem, ext = os.path.splitext(name)           # 拆成 ("旅行", ".jpg")
    i = 1
    while os.path.exists(os.path.join(target_dir, f"{stem}_{i}{ext}")):
        i += 1                                    # 旅行_1 占用了就试 _2、_3…
    return f"{stem}_{i}{ext}"
# 【为什么用 while 不用 if】可能 _1 _2 _3 都被占了，要一直找到空位为止。


def w3d3_main(dry_run=True):
    for name in os.listdir(folder):
        src = os.path.join(folder, name)
        if not os.path.isfile(src):
            continue
        category = w3d2_get_category(name)
        target_dir = os.path.join(folder, category)
        new_name = w3d3_safe_name(target_dir, name)
        dst = os.path.join(target_dir, new_name)

        if dry_run:
            print(f"[干跑] {name} → {category}/{new_name}")
            continue                              # ← 关键：跳过后面的移动
        os.makedirs(target_dir, exist_ok=True)
        shutil.move(src, dst)
        print(f"[实跑] {name} → {category}/{new_name}")
# 【为什么干跑是标配】真移动不可逆；先看计划，确认无误再真跑，
#   这是专业工具和学生作业的分界线。


# ============================================================
# W3D5 答案（整合版 = D2 的循环 + D3 的查重名/干跑）
# ============================================================

def w3d5_organize(root, dry_run=True):
    for name in sorted(os.listdir(root)):         # sorted 让打印顺序稳定，好看
        src = os.path.join(root, name)
        if not os.path.isfile(src):
            continue
        category = w3d2_get_category(name)
        target_dir = os.path.join(root, category)
        new_name = w3d3_safe_name(target_dir, name)
        dst = os.path.join(target_dir, new_name)
        if dry_run:
            print(f"[干跑] {name} → {category}/{new_name}")
            continue
        os.makedirs(target_dir, exist_ok=True)
        shutil.move(src, dst)
        print(f"[实跑] {name} → {category}/{new_name}")
# 【为什么整合这么简单】D2 和 D3 的每个函数都只干一件事、边界清晰，
#   整合就是按顺序拼起来。这就是"把函数拆小"的回报——
#   你之前 W1 写的那种一整块 80 行主程序，就没法这么拼。


# ============================================================
# 变式挑战答案（对完再看）
# ============================================================
# W3D2 变式：只改 CATEGORY 字典 + 默认值，函数体一行不动：
#   CATEGORY = {".py": "代码", ".js": "代码", ".html": "代码",
#               ".csv": "数据", ".json": "数据", ".xlsx": "数据"}
#   return CATEGORY.get(ext.lower(), "归档")   ← 只换第二个参数
#   看懂了吗？分类规则全在"数据"（字典）里，逻辑代码完全不用改——
#   这就是"数据驱动"，以后加一百种扩展名也只改字典。
#
# W3D3 变式：把 f"{stem}_{i}{ext}" 改成 f"{stem}({i}){ext}" 即可。
