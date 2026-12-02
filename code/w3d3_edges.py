# -*- coding: utf-8 -*-
"""
W3D3（练习版）：无扩展名 / 重名冲突 / 干跑模式
============================================================
【为什么要处理边界】
D2 在"理想情况"能跑，但真实文件总有三个坑：
1. 无扩展名：splitext("README") → ("README", "")，ext 是空字符串
   → CATEGORY.get("", "其他") 自动归"其他"，其实 D2 已经兼容了。
2. 重名冲突：目标文件夹里已有一个"旅行.jpg"，再移一个同名过去，
   shutil.move 会【直接覆盖】！这是数据丢失隐患。解决：移动前检查，
   存在就改名成"旅行_1.jpg"。
3. 干跑模式（dry run）：先"假装跑一遍"，只打印将要做的操作，不真移动。
   这是专业工具的标配——先看清会发生什么，确认没问题再真跑。

【新工具】
- os.path.exists(path)：路径是否存在 → 用来查重名
- 循环 while 给同名文件加序号，直到找到不冲突的名字

【安全铁律】folder 仍是沙盒路径。

【怎么用这份练习】★
函数体已挖空。先自己写 → 卡住看提示 → 实在写不出再打开答案文件。
"""
import os
import shutil

folder = r"E:\06-代码\py\py学习\测试文件夹"

CATEGORY = {
    ".jpg": "图片", ".jpeg": "图片", ".png": "图片", ".gif": "图片",
    ".txt": "文档", ".docx": "文档", ".pdf": "文档",
    ".mp4": "视频", ".mov": "视频",
}


def get_category(filename):
    """（D2 写过，这里直接给你用，专注练今天的边界）"""
    stem, ext = os.path.splitext(filename)
    return CATEGORY.get(ext.lower(), "其他")


def safe_name(target_dir, name):
    """若目标文件夹已有同名文件，返回带序号的新名（旅行_1.jpg），否则原名。"""
    if not os.path.exists(os.path.join(target_dir, name)):
        return name 
    stem, ext = os.path.splitext(name)
    i = 1 
    while os.path.exists(os.path.join(target_dir, f"{stem}_{i}{ext}")):
        i += 1
    return f"{stem}_{i}{ext}"
    
    # TODO 1：写"查重名"逻辑
    #   提示 ① 先用 os.path.exists(os.path.join(target_dir, name)) 判断
    #          目标文件是否已存在；不存在 → 直接 return name（提前返回）
    #   提示 ② 存在 → stem, ext = os.path.splitext(name) 拆开主名和扩展名
    #   提示 ③ i = 1；while 循环：只要 "主名_i扩展名" 也已被占用，i 就 +1
    #          （用 f"{stem}_{i}{ext}" 拼名字）
    #   提示 ④ return 拼出来的第一个不冲突的名字
    


def main(dry_run=True):
    for name in os.listdir(folder):
        src = os.path.join(folder, name)
        if not os.path.isfile(src):
            continue
        category = get_category(name)
        target_dir = os.path.join(folder, category)
        new_name = safe_name(target_dir, name)   # ← 你写的函数在这里被调用
        dst = os.path.join(target_dir, new_name)
        if dry_run:
            print(f" [干跑] {name} → {category}/{new_name}")
            continue 
        os.makedirs(target_dir,exist_ok=True)
        shutil.move(src,dst)
        print(f" [實跑] {name} → {category}/{new_name}")

        # TODO 2：实现"干跑模式"——只打印不移动
        #   提示 ① if dry_run: 打印 [干跑] name → category/new_name，然后 continue
        #   提示 ② 否则：os.makedirs(..., exist_ok=True) + shutil.move(src, dst)
        #           + 打印 [实跑] ...
        
        # ↑ 注意：上面这行 pass 会让你写的循环体缩进失效。
        #   正确做法：直接把 TODO 2 的代码写在 for 循环内部，替换掉这个 pass，
        #   并用正确的 4 空格缩进对齐 if/continue/makedirs/move。


if __name__ == "__main__":
    # 先跑 dry_run=True 看打印是否正确；确认后再改成 False 真跑
    main(dry_run=True)

# 【过关标准】
# 1. dry_run=True 时只打印、文件没动
# 2. 手动复制一个"旅行.jpg"进去制造重名，实跑后第二个变成 旅行_1.jpg，
#    第一个没被覆盖
# 3. README（无扩展名）稳稳进"其他/"

# 【变式挑战】★ 把序号格式从 "旅行_1.jpg" 改成 "旅行(1).jpg"，
#   只改你写的 safe_name 里的一行拼字符串代码。

# 【答案位置】答案_W3_完成后再打开.py（同目录）
