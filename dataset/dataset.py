

# 数据集获取
class DataSet:

    # 获取数据集
    def get_dataset(self):
        with open("dataset/the-verdict.txt", "r", encoding="utf-8") as f:
            raw = f.read()
        return raw

