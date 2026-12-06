import pickle

def text_to_bytes(text):
  return list(text.encode('utf-8'))

def pairs(bytes_token, ptr_left, ptr_right):
  result = []
  while ptr_left <= ptr_right:
    result.append(bytes_token[ptr_left])
    ptr_left += 1
  return tuple(result)

def tokenizer(bytes_token, merges):
  result = []
  ptr_left = 0
  while ptr_left < len(bytes_token):
    ptr_right = len(bytes_token) - 1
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

if __name__ == '__main__':
  with open('merges.pkl', 'rb')as m:
    merges = pickle.load(m)
  data = text_to_bytes('I love you')
  print(tokenizer(data, merges))
  
