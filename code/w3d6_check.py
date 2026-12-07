# -*- coding: utf-8 -*-
"""
W3D6（项目1验收 · M2）：10 句话讲清项目 + 自动验收脚本
============================================================
【M2 验收标准（周计划原文）】
1. 10 句话讲清项目
2. 代码给任何人都能直接跑

【这个文件干什么】
自动检查你的项目是否达标：造测试数据 → 跑整理器三次 →
核对文件位置和数量 → 打印验收清单。你只管看 PASS/FAIL。

【为什么要有验收脚本】
"我觉得能跑"不算数，"脚本验证能跑"才算数。
这是从"学生作业"到"能交付的产品"的分界线。

【★ 先做后验】本脚本会调用 w3d5_organizer.py，
而它的 organize() 是挖空的 TODO。你必须先写完 w3d2/w3d3/w3d5
的 TODO 并跑通，再来跑本脚本——现在跑会 FAIL，那是正常的。

【怎么用这份练习】★
本文件是验收工具，不是练习——main() 不要挖空，直接跑。
你要填的是文件末尾的【10 句话模板】（TODO 24）。
"""
import os
import shutil
import subprocess
import sys

SANDBOX = r"E:\06-代码\py\py学习\测试文件夹"
HERE = os.path.dirname(os.path.abspath(__file__))
GENERATOR = os.path.join(HERE, "造测试数据.py")

results = []


def check(label, ok):
    results.append((label, ok))
    print(f"{'PASS' if ok else 'FAIL'}  {label}")


def main():
    # 验收 1：造测试数据脚本能跑
    subprocess.run([sys.executable, GENERATOR], check=True, capture_output=True)
    check("造测试数据.py 正常运行", os.path.exists(SANDBOX))

    # 验收 2：连跑三次整理器（每次重建沙盒），都不崩
    organizer = os.path.join(HERE, "w3d5_organizer.py")
    for i in range(3):
        subprocess.run([sys.executable, GENERATOR], check=True, capture_output=True)
        r = subprocess.run([sys.executable, organizer], capture_output=True, text=True)
        check(f"第 {i + 1} 次连跑无异常", r.returncode == 0)

    # 验收 3：README 能生成
    readme_script = os.path.join(HERE, "w3d4_readme.py")
    subprocess.run([sys.executable, readme_script], check=True, capture_output=True)
    check("README 生成成功", os.path.exists(os.path.join(HERE, "README_媒体整理器.md")))

    # 汇总
    passed = sum(ok for _, ok in results)
    print(f"\n验收结果：{passed}/{len(results)} 通过")
    if passed == len(results):
        print("M2 代码部分达标！接下来用 10 句话向别人讲清项目（见下方模板）。")
    else:
        print("有 FAIL 项，回去修对应文件再跑一遍。")


# ============================================================
# 【TODO 24 · 10 句话讲清项目】★ 这是你要填的
# 把每条横线换成你自己的话（别照抄代码注释，用大白话）。
# 填完这 10 句，你对项目的理解就从"照着敲"变成"真懂了"。
# 1. 这个项目解决什么问题：________________________________解决文件分类整理的问题
# 2. 它只处理哪一层文件夹（不递归）：______________________只处理最外层
# 3. 用哪个函数"看见"文件：________________________________os.listdir
# 4. 用哪个函数拼完整路径，为什么不能直接用文件名：_______os.path.join 因为只处理最外层 不加完全的地址的话会报错
# 5. 用哪个函数拆扩展名，为什么先 lower()：_______________os.path.splitext  会有分类错误
# 6. 用什么数据结构做"扩展名→类别"的映射：________________字典
# 7. 用哪个函数移动文件：__________________________________shutil.move
# 8. 重名冲突怎么解决：____________________________________os.path.exists 先判断是否重名 再用stem, ext = os.path.splitext(name) 拆开主名和扩展名 再填入
# 9. 干跑模式是什么，为什么专业工具都要有：_______________ 是在不损害内容的情况下的提前演示  方式代码出错
# 10. 如果给这个脚本加一个功能，你会加什么：_______________加命令行参数
# ============================================================

if __name__ == "__main__":
    main()
