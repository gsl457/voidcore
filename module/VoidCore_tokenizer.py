import pickle
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

with open(f'{ROOT}/merges/vocab.pkl', 'rb')as v:
  vocab = pickle.load(v)

with open(f'{ROOT}/merges/merges.pkl', 'rb')as m:
  merges = pickle.load(m)

def text_to_bytes(text):
  return list(text.encode('utf-8'))

def tokenizer(bytes_token, merges=merges):
  result = []
  node = merges
  ptr = 0
  while ptr < len(bytes_token):
    m = bytes_token[ptr]
    if node.get(m) is None:
      result.append(m)
    else:
      node = node[m]
      if None in node and len(node) == 1:
        result.append(node[None])
        node = merges
    ptr += 1
  return result


def tokenizer_decode(tokens, vocab = vocab):
  result = []
  ptr = 0
  while ptr < len(tokens):
    if vocab.get(tokens[ptr]) is not None:
      for i in vocab.get(tokens[ptr]): 
        result.append(i)
    else:
      result.append(tokens[ptr])
    ptr += 1
  return bytes(result).decode('utf-8')

if __name__ == '__main__':
  data = text_to_bytes('今天天气真好')
  print(tokenizer(data))
  print(len(merges))
  print(tokenizer_decode(tokenizer(data)))
