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
  ptr_left = 0
  ptr_right = 0
  end = 0
  last = None
  while ptr_right < len(bytes_token):
    m = bytes_token[ptr_right]
    if node.get(m) is not None:
      node = node[m]
      ptr_right += 1
      if None in node:
        end = ptr_right
        last = node
    else:
      if last is not None:
        result.append(last[None])
        ptr_right = end
      else:
        result.append(bytes_token[ptr_left])
        ptr_right = ptr_left + 1
      node = merges
      ptr_left = ptr_right
      last = None

  if last is not None:
    result.append(last[None])
    ptr_left = end
  while ptr_left <= len(bytes_token) - 1:
    result.append(bytes_token[ptr_left])
    ptr_left += 1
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
  data = text_to_bytes('今天天气真好啊！'*100000)
  print(tokenizer(data), len(data))
  print(len(merges))
  print(tokenizer_decode(tokenizer(data)))
