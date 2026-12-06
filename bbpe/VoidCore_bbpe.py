import pickle
from pathlib import Path

# 这个文件：src/VoidCore_tokenizer.py
# 往上跳一层，就是项目根 VoidCore/
ROOT = Path(__file__).resolve().parent.parent

def text_to_bytes(text):
  return list(text.encode('utf-8'))

def count_pairs(tokens, merges, vocab, mid):
  pair_count_dict = {}  #pairs -> 出现频率
  max_pair_count = 0  #最大出现频率
  max_pair_tuple = ()  #出现最多次的元组
  ptr = 0
  while ptr < len(tokens) - 1:
    pairs = (tokens[ptr], tokens[ptr+1])
    pairs_index = pair_count_dict.get(pairs)
    if pairs_index is None:
      pair_count_dict[pairs] = 1
    else:
      pair_count_dict[pairs] += 1
    if pair_count_dict[pairs] > max_pair_count:
      max_pair_count = pair_count_dict[pairs]
      max_pair_tuple = pairs
    ptr += 1

  for pair_count in pair_count_dict.keys():
    count = pair_count_dict.get(pair_count)
    if count >= mid and pair_count not in merges:
      next_count = len(vocab) + 256 if len(vocab) else 256
      merges[pair_count] = next_count
      vocab[next_count] = pair_count

  max_pair_gid = merges.get(max_pair_tuple)
  return [merges, vocab, max_pair_gid, max_pair_tuple]
#下标0和1是更新后的全局词表，2和3是本轮出现频率最高的元组的全局id以及这个元组本身
  
def apply_merges(tokens, max_pair, max_pair_gid):
  merges_result = []
  ptr = 0
  while ptr < len(tokens) - 1:
    token = (tokens[ptr], tokens[ptr+1])
    if token == max_pair:
      merges_result.append(max_pair_gid)
      ptr += 2
    else:
      merges_result.append(tokens[ptr])
      ptr += 1
      
  if ptr < len(tokens):
    merges_result.append(tokens[ptr])
  return merges_result

def decode_tokens(tokens, vocab):
  ptr = 0
  result_bytes_arr = []
  while ptr < len(tokens):
    _decode = vocab[tokens[ptr]] if tokens[ptr] >= 256 else tokens[ptr]
    if tokens[ptr] >= 256:
      result_bytes_arr.append(_decode[0])
      result_bytes_arr.append(_decode[1])
    else:
      result_bytes_arr.append(tokens[ptr])
    ptr += 1
  return result_bytes_arr
  
if __name__ == '__main__':
#===========配置区域===============
  data_file = f'{ROOT}/doc/ccl_search_姓氏_1796542508697.txt'  #训练语料文件
  mes_part = f'{ROOT}/merges/mes.pkl' #合并规则文件，tuple -> id
  merges_part = f'{ROOT}/merges/merges.pkl'  #tuple -> id
  vocab_part = f'{ROOT}/merges/vocab.pkl' #id -> tuple
  mid = 15 #出现频率阈值
  max_size = 60000 #词表最大长度
  log_update = 10 #每log_update轮更新一次日志

  try:
    with open(merges_part, 'rb')as merges_file_dict:
      merges = pickle.load(merges_file_dict)
    with open(vocab_part, 'rb')as vocab_file_dict:
      vocab = pickle.load(vocab_file_dict)

  except Exception:
    print('WARNING：未发现历史词表')
    merges = {}  #tuple -> id
    vocab = {}  #id -> tuple
    user_input = input('是否继续训练？[y/n]')
    if user_input == 'n' or user_input == 'N':
      exit()
#读取训练语料
  with open(data_file, 'r', encoding='utf-8')as d:
    data = d.read()
#把训练语料转为字节
  data_bytes = text_to_bytes(data)
  epoch = 1
  a = log_update
  while True:
  #找到出现频率最高且高于阈值的pairs并追加到merges和vocab
    token_table = count_pairs(data_bytes, merges, vocab, mid)
  #更新字节数组
    new_data_bytes = apply_merges(data_bytes, token_table[3], token_table[2])
    if data_bytes == new_data_bytes or len(merges) == max_size or token_table[2] is None:
      print(f'训练完毕，文件已经保存') 
      break
    #更新merges和vocab
    merges = token_table[0]
    vocab = token_table[1]
    data_bytes = new_data_bytes
    if epoch == log_update:
      print(f'第{epoch}轮：')
      print('merges长度：', len(merges))
      print('vocab长度：', len(vocab))
      log_update += a
    epoch += 1

  merges_done = {}
  vocab_count = 256
  while vocab_count < len(vocab) + 256:
    new_decode = decode_tokens(vocab[vocab_count], vocab)
    while new_decode != decode_tokens(new_decode, vocab):
      new_decode = decode_tokens(new_decode, vocab)
    #raw_arr = bytes(new_decode)
    #print(raw_arr.decode('utf-8', errors='replace'))
    if merges_done.get(tuple(new_decode)) is None:
      merges_done[tuple(new_decode)] = len(merges_done) + 256
    vocab_count += 1

  vocab_done = {}
  count = 256
  for k in merges_done.keys():
    vocab_done[count] = k
    count += 1

with open(mes_part, 'wb')as k:
  pickle.dump(merges, k)

with open(merges_part, 'wb')as f:
  pickle.dump(merges_done, f)

with open(vocab_part, 'wb')as n:
  pickle.dump(vocab_done, n)
  
