
import sys
from pathlib import Path
 # demo/transformer.py 的父目录的父目录 = VoidCore 根
ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))
from module.VoidCore_tokenizer import tokenizer as my_tokenizer, tokenizer_decode
import pickle

test_cases = [
    "今天天气真好，我们一起去公园散步吧",
    "Hello，张三！今天我们要测试一下 Transformer 的分词效果。",
    "在 Python 中，使用 def 函数定义时，需要注意缩进和冒号",
    "123 + 456 = 789，这是一个包含数字和符号的测试！@#$%"
]
for t in test_cases:
    ids = my_tokenizer(list(t.encode("utf-8")))
    out = tokenizer_decode(ids)
    print("原文：", t)
    print("还原：", out)
    print("✅ 一致" if t == out else "❌ 不一致")

