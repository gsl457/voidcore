import json
import pickle

with open('merges.pkl', 'rb')as m:
  merges = pickle.load(m)

with open('merges.json', 'w', encoding='utf8')as f:
  json.dump(merges, f, ensure_ascii=False)

with open('vocab.pkl', 'rb')as v:
  vocab = pickle.load(v)

with open('vocab.json', 'w', encoding='utf-8')as j:
  json.dump(vocab, j, ensure_ascii=False)
