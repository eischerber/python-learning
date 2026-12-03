# 媒体文件整理器 Media Organizer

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
