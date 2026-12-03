# -*- coding: utf-8 -*-
"""
W3D4（项目1文档）：README —— 做什么 / 怎么用 / 学到什么
============================================================
【为什么要写 README】
代码能跑只是"你自己能用"。给别人的第一印象全靠 README——
它就是你以后接单、放简历、传 GitHub 时的门面。
周计划原文：README（做什么 / 怎么用 / 学到什么）。

【本文件是什么】
一个 README 模板 + 自动生成器：运行它会把下面的字符串
写成真正的 README.md 文件（放在 code 目录）。
三段结构已经搭好，但内容是空的——把 TODO 换成你自己的话。

【三段式结构】
1. 做什么：一句话说清项目解决什么问题（不要列功能清单）
2. 怎么用：别人复制你的代码后，按哪几步能跑起来
3. 学到什么：列出用到的 Python 知识点（这是给招聘方看的）

【怎么用这份练习】★
先自己填三段文字 + 补全 main 的写文件步骤 → 卡住看提示 →
实在写不出再打开 答案_W3_完成后再打开.py。直接看答案＝白做。
"""
import os

README = """# 媒体文件整理器 Media Organizer

## 做什么
给一个乱文件夹，自动整理分好類
## 怎么用
1準備一個文件夾
2改文件 
3先跑測試文件夾
4先幹跑測試文件夾是否正確
5再真跑
## 学到什么
## 学到什么
- os.listdir：列出文件夹里的所有条目（文件+子文件夹都给）
- os.path.join：把目录和文件名拼成完整路径
- os.path.splitext：把 "旅行.jpg" 拆成 ("旅行", ".jpg") 文件名+扩展名
- os.path.isfile / os.path.exists：判断是不是文件 / 路径存不存在（跳过文件夹、查重名都用它）
- os.makedirs(..., exist_ok=True)：创建分类文件夹，重复运行不报错
- shutil.move：移动文件
- 字典 .get(键, 默认值)：查不到不崩溃，返回默认值 —— 消灭 KeyError
- str.lower()：扩展名统一小写，.PNG 和 .png 一视同仁
- while 循环查重名：旅行_1 被占就试 _2、_3，直到找到空位
- 干跑模式 dry_run：先打印计划不真动文件，确认无误再实跑
"""


def main():
    # TODO 22：把上面的 README 字符串写成文件（4 步）
   
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),"README_媒体整理器.md")
    with open(out, "w", encoding="utf-8") as f:
            f.write(README)    
    print(f"REANDE 已生成 {out}")
    #   ① out = 用 os.path.join 拼出 "README_媒体整理器.md" 的完整路径
    #      （提示：放在本文件同目录 → os.path.dirname(__file__)）
    #   ② with open(out, "w", encoding="utf-8") as f:
    #   ③     f.write(README)          ← 记得缩进
    #   ④ print 一行确认写好了
    


if __name__ == "__main__":
    main()

# 【过关标准】自己用话说出三句话：
#   这项目干啥的 / 别人怎么跑起来 / 你从中学到哪几个 Python 工具。
#   说得出 = 真懂了；说不出 = 回去看代码补。

# 【答案位置】E:\06-代码\py\py学习\code\答案_W3_完成后再打开.py
#            三段都自己写完 + 跑通，才准打开对照。
