import pickle

# 1. 加载词表
def load_vocab(path):
    """加载词表文件"""
    with open(f"{path}/vocab.pkl", "rb") as f:
        return pickle.load(f)

# 2. 提取明文：将底层字节/元组强制转换为纯文本
def get_plain_text(token):
    """将底层数据结构转换为纯明文"""
    if isinstance(token, (tuple, list)):
        token = bytes(token)
    if isinstance(token, (bytes, bytearray)):
        # 遇到无法解码的残缺字节直接忽略，保证导出不中断
        return token.decode('utf-8', errors='ignore')
    return str(token)

# 3. 导出文件：将完整词表写入本地 txt
def export_full_vocab(vocab, output_file="vocab_full.txt"):
    """将完整词表导出为文本文件"""
    # 兼容 {token: id} 或 {id: token} 结构
    if isinstance(list(vocab.keys())[0], int):
        sorted_items = sorted(vocab.items(), key=lambda x: x[0])
    else:
        sorted_items = sorted(vocab.items(), key=lambda x: x[1])
        
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"词表总大小: {len(vocab)}\n")
        f.write("-" * 40 + "\n")
        
        for token, token_id in sorted_items:
            if not isinstance(token_id, int):
                token, token_id = token_id, token
                
            plain_text = get_plain_text(token)
            # 写入文件，格式为：ID \t 明文
            f.write(f"{token_id}\t{plain_text}\n")
            
    print(f"✅ 导出成功！完整词表已保存至: {output_file}")

# 4. 主程序
if __name__ == "__main__":
    vocab = load_vocab(".")
    export_full_vocab(vocab)

