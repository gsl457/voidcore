import pickle
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

with open(f'{ROOT}/merges/vocab.pkl', 'rb')as v:
  vocab = pickle.load(v)

with open(f'{ROOT}/merges/merges.pkl', 'rb')as m:
  merges = pickle.load(m)

def text_to_bytes(text):
  return list(text.encode('utf-8'))

def pairs(bytes_token, ptr_left, ptr_right):
  result = []
  while ptr_left <= ptr_right:
    result.append(bytes_token[ptr_left])
    ptr_left += 1
  return tuple(result)

def tokenizer(bytes_token, merges = merges):
  result = []
  ptr_left = 0
  max_token_length = 0
  token_len = len(bytes_token)
  for m in merges:
    max_token_length = max(max_token_length, len(m))
  while ptr_left < token_len:
    ptr_right = min(token_len - 1, ptr_left + max_token_length - 1)
    while ptr_right >= 0:
      max_pairs = pairs(bytes_token, ptr_left, ptr_right)
      max_pairs_id = merges.get(max_pairs)
      if max_pairs_id is None and ptr_right > ptr_left:
        ptr_right -= 1
      if ptr_right == ptr_left:
        result.append(bytes_token[ptr_right])
        ptr_left = ptr_right + 1
        break
      elif max_pairs_id:
        result.append(max_pairs_id)
        ptr_left = ptr_right + 1
        break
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
  data = text_to_bytes('VoidCore')
  print(tokenizer(data))
  print(len(merges))
