
### 斯坦福小模型 minllm

流程图
![img.png](img.png)

https://www.bilibili.com/video/BV1EQtuz2EJM

### token计算
https://tiktokenizer.vercel.app/
文本 分为 单独 token

### 数据集 
[the-verdict](dataset/the-verdict.txt)

### 文本分词

向量是文本数值化表示
1) 正则表达式切分文本
2) 即token

### 将分词转换成token id
1) 获得所有单词去重
2) 分配id 生成词汇表

### 添加特殊上下文token 
处理未知单词






准备原始文本数据

文本分词 