import re

# 分词器 编解码
# 解决未见分词 崩溃 
class SimpleTokenizerV2:

    #词汇表
    def __init__(self, vocab):
        #{ 'But': 22}
        self.str_to_int = vocab
        #{ 22 : 'But'}
        self.int_to_str = {id: token for token, id in vocab.items()}
        print(self.int_to_str)

    # 文本转化成ids
    def encode(self, text):
        preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', text)

        preprocessed = [
            item.strip() for item in preprocessed if item.strip()
        ]

        # 遇到词汇表 中 未见的单词 标记  <|unk|>
        preprocessed = [
            item if item in self.str_to_int
            else "<|unk|>" for item in preprocessed
        ]

        ids = [self.str_to_int[s] for s in preprocessed]
        return ids

    # ids 转文本
    def decode(self, ids):
        text = " ".join([self.int_to_str[i] for i in ids])
        # Replace spaces before the specified punctuations
        text = re.sub(r'\s+([,.?!"()\'])', r'\1', text)
        return text