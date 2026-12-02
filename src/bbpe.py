import pickle

def text_to_bytes(text):
  return list(text.encode('utf-8'))

def arr_to_tuple(arr, n):
  ptr = 0
  while ptr < n - 1:
    ptr += 1

def apply_merge(tokens, keyTable):
  if len(keyTable) == 0:
    return tokens
  out = []
  ptr = 0
  while ptr < len(tokens) - 1:
    if keyTable.get((tokens[ptr], tokens[ptr + 1])):
      out.append(keyTable.get((tokens[ptr], tokens[ptr + 1])))
      ptr += 1
    else:
      out.append(tokens[ptr])
    ptr += 1
  if ptr < len(tokens):
    out.append(tokens[ptr])
  return out

def decode_tokens(tokens, keyTable):
  result = []
  tokens = list(tokens)
  ptr = 0
  while ptr < len(tokens):
    if tokens[ptr] >= 256:
      for i in keyTable.get(tokens[ptr]):
        result.append(i)
    else:
      result.append(tokens[ptr])
    ptr += 1
  return tuple(result)

def decode_text(text, keyTable):
  out = list(decode_tokens(text, keyTable))
  while True:
    if out == list(decode_tokens(out, keyTable)):
      return tuple(out)
    out = list(decode_tokens(out, keyTable))

def count_pairs(text):
  res = {}
  ptr = 0
  maxNumber = 0
  maxKey = ()
  while ptr < len(text) - 1:
    pair = (text[ptr], text[ptr+1])
    if res.get(pair) is None:
      res[pair] = 1
    else:
      res[pair] += 1

    if res.get(pair) > maxNumber:
      maxNumber = res.get(pair)
      maxKey = pair
    ptr += 1

  return [maxKey, maxNumber]

valueTable = {}  #值映射元组
keyTable = {}   #元组映射值

s = 'VoidCore'*10
strs = text_to_bytes(s)
counts = 256
a = 1
while True:
  pairs_ = count_pairs(strs)
  if pairs_[1] >= 10 and valueTable.get(pairs_[0]) is None:
    valueTable[counts] = pairs_[0]
    keyTable[pairs_[0]] = counts
    counts += 1

  print('\n\n\n')
  print(f'第{a}轮，值映射元组表的长度{len(valueTable)}')
  print(valueTable)
  print(f'元组映射值表的长度{len(keyTable)}')
  print(keyTable)
  print(f'数组长度{len(strs)}')

  a += 1
  if apply_merge(strs, keyTable) == strs:
    print('\n\n训练完毕，词典已经收敛')
    break
  strs = apply_merge(strs, keyTable)

keyTable_done = {}
counter = 256
for l in keyTable:
  keyTable_done[decode_text(l, valueTable)] = counter
  counter += 1

counter = 256
for k in keyTable_done:
  valueTable[counter] = k
  counter += 1


with open('merges.pkl', 'wb')as f:
  pickle.dump(keyTable_done, f)

with open('vocab.pkl', 'wb')as d:
  pickle.dump(valueTable, d)
