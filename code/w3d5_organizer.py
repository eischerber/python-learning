# -*- coding: utf-8 -*-
"""
W3D5（练习版 · 整合 + 修 bug）：最终版媒体整理器
============================================================
【今天这步的原理】
把 D2（按扩展名分类）+ D3（边界处理）整合成一个能交付的文件。
这就是真实项目的常态：先分模块写，最后合成一个干净的版本。

【你要做的】
下面的 organize() 被挖空了。它要做的事，就是你已经在 D2/D3 写过的：
  遍历文件 → 跳过文件夹 → get_category → safe_name 查重名
  → dry_run 判断 → 建文件夹 → shutil.move → 打印
把 D2 和 D3 的代码"抄"进来是对的——这一遍抄写就是记忆。

【工程习惯】一个项目最终收敛成 1 个能跑的文件 + 1 个 README。

【怎么用这份练习】★
organize() 函数体已挖空。先自己写 → 卡住看提示 →
实在写不出再打开答案_W3_完成后再打开.py（W3D5 段）。直接看答案＝白做。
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
    """输入文件名 → 类别文件夹名，查不到 → "其他"。D2 已写，这里直接用。"""
    stem, ext = os.path.splitext(filename)
    return CATEGORY.get(ext.lower(), "其他")


def safe_name(target_dir, name):
    """重名就加 _1 / _2 …，不覆盖原文件。D3 已写，这里直接用。"""
    if not os.path.exists(os.path.join(target_dir, name)):
        return name
    stem, ext = os.path.splitext(name)
    i = 1
    while os.path.exists(os.path.join(target_dir, f"{stem}_{i}{ext}")):
        i += 1
    return f"{stem}_{i}{ext}"


def organize(root, dry_run=True):
    """遍历 root，按类别移动文件。dry_run=True 只打印不动真文件。"""
    for name in os.listdir(root):
        src = os.path.join(root,name)
        if not os.path.isfile(src):
            continue
        category = get_category(name)
        target_dir = os.path.join(root,category)
        final_name = safe_name(target_dir, name)
        if dry_run:
            print(f"[幹跑]{name} → {category}/{final_name}")
            continue
        os.makedirs(target_dir, exist_ok=True)
        shutil.move(src, os.path.join(target_dir, final_name)) 
        print(f"[實跑]{name} → {category}/{final_name}")   
    # TODO 23：整合 D2 + D3，按顺序写 8 步
    #   ① for name in os.listdir(root):
    #   ② src = os.path.join(root, name)
    #   ③ if not os.path.isfile(src): continue      ← 跳过文件夹
    #   ④ category = get_category(name)
    #   ⑤ target_dir = os.path.join(root, category)
    #   ⑥ final_name = safe_name(target_dir, name)  ← 先查重名，再移动
    #   ⑦ if dry_run: print("干跑:", ...) ; continue ← 不真动
    #   ⑧ os.makedirs(target_dir, exist_ok=True) 然后 shutil.move(src, os.path.join(target_dir, final_name))
    pass  # ← 删掉这行，写你的代码（这就是 W3D6 验收脚本要跑的函数）


def main():
    organize(folder, dry_run=False)   # 先改 False 才真跑


if __name__ == "__main__":
    main()

# 【过关标准】连跑三次无异常（每次先跑 造测试数据.py 重建沙盒）：
#   1. 干跑只打印不动文件
#   2. 实跑分类正确、无覆盖、无丢失
#   3. 你能说清"为什么先查重名再移动"

# 【答案位置】答案_W3_完成后再打开.py（同目录，W3D5 段）
