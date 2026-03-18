import pandas as pd
import re
import jieba
from collections import Counter
import openpyxl
from urllib.parse import quote
import requests
import json
import time
import math
import random
import os

def preprocess_text(text):
    text = text.lower()  # 转为小写
    text = re.sub(r'[^\w\s\u4e00-\u9fff]', '', text)  # 去除标点符号，仅保留字母、数字和中文字符
    return text

current_dir = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.join(current_dir, '..', 'tourist_spots.xlsx')
workbook = openpyxl.load_workbook(file_path)
sheet = workbook['Sheet1']  # 替换 'Sheet1' 为你的工作表名称
column_letter = 'A'
column_cells = sheet[column_letter]
cnt = 1


for cell in column_cells[1:]:
    cnt += 1
    filename = cell.value + '.xlsx'
    file_path = os.path.join(current_dir, '..', filename)
    if not os.path.exists(file_path):
        print(f"File {file_path} does not exist.")
        continue
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook['Sheet1']  
    print(cell.value)
    # 示例数据，一千条信息
    texts = [c.value for c in sheet['A'] if c.value]
    # 创建 DataFrame
    df = pd.DataFrame({'texts': texts})

    # 应用数据预处理
    df['processed_texts'] = df['texts'].apply(preprocess_text)

    # 2. 分词
    df['tokens'] = df['processed_texts'].apply(jieba.lcut)

    # 3. 去除停用词
    # 从文件加载中文停用词
    with open('chinese_stopwords.txt', 'r', encoding='utf-8') as f:
        stop_words = set(f.read().split())

    # 去除停用词
    df['filtered_tokens'] = df['tokens'].apply(lambda x: [word for word in x if word not in stop_words and len(word) > 1])

    # 4. 词频统计
    all_tokens = [token for tokens in df['filtered_tokens'] for token in tokens]
    word_counts = Counter(all_tokens)

    # 5. 按频率排序并提取高频词
    high_freq_words = word_counts.most_common(20)  # 这里提取前10个高频词

    current_dir = os.path.dirname(os.path.abspath(__file__))

    file_path = os.path.join(current_dir, '..', 'frequencyword.xlsx')
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook['Sheet1']  # 替换 'Sheet1' 为你的工作表名称
    sheet[f'{'A'}{cnt}'] = cell.value
    sheet[f'{'B'}{cnt}'] = ', '.join([f'{word} ({freq})' for word, freq in high_freq_words])
    workbook.save(file_path)
    # 打印高频词
    print(high_freq_words)
