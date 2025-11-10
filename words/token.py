
# 单词分词
class AllWords:

    def __init__(self,text):
        self.text = text
        #分词
        self.preprocessed = self._spilt_text(self.text)
        #所有单词去重
        self.all_token = self._get_all_token(self.preprocessed)
        # 词汇量
        self.vocab_size = len(self.all_token)
        #词汇表
        self.vocab = self._get_vocab(self.all_token)

    def get_vocab(self):
        return self.vocab

    def get_all_tokens(self):
        return self.all_token

    # 扩展词汇表
    def extend(self,arr):
        all_tokens = sorted(list(set(self.preprocessed)))
        all_tokens.extend(arr)
        # 词汇量
        self.vocab_size = len(all_tokens)
        self.vocab = {token: integer for integer, token in enumerate(all_tokens)}
        return self.vocab

    # 分词器
    def _spilt_text(self,text):
        import re
        # text = "Hello, world. Is this-- a test?"
        result = re.split(r'([,.:;?_!"()\']|--|\s)', text)
        preprocessed = [item.strip() for item in result if item.strip()]
        return preprocessed

    # 获得所有token
    def _get_all_token(self, preprocessed):
        allwords = sorted(set(preprocessed))
        return allwords

    # 词汇表
    def _get_vocab(self, all_words):
        vocab = {token: integer for integer, token in enumerate(all_words)}
        return vocab






# ["<|endoftext|>", "<|unk|>"]
