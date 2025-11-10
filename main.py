from dataset.dataset import  DataSet
from tokenizer.simple_tokenizer_v1 import SimpleTokenizerV1
from words.token import AllWords

if __name__ == '__main__':

    # 获取数据集
    dataset = DataSet()
    text = dataset.get_dataset()
    print(len(text))


    words = AllWords(text)

    vocab =  words.get_vocab()
    print(vocab)

    vocab = words.extend(["<|endoftext|>", "<|unk|>"])
    print(vocab)



