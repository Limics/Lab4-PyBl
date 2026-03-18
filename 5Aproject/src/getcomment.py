from urllib.parse import quote
import requests
import json
import pandas as pd
import openpyxl
import time
import re

workbook = openpyxl.load_workbook('tourist_spots.xlsx')

sheet = workbook['Sheet1']  # 替换 'Sheet1' 为你的工作表名称

column_letter = 'A'
column_cells = sheet[column_letter]
column_r = 1


for cell in column_cells[1:]:
    print(cell.value)
    column_r += 1
    url = 'https://m.ctrip.com/restapi/soa2/30668/search'
    
    headers = {
        'authority': 'm.ctrip.com',
        'method': 'POST',
        'path': '/restapi/soa2/30668/search',
        'scheme': 'https',
        'Accept': '*/*',
        'Accept-Encoding': 'gzip, deflate, br, zstd',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Content-Length': '69',
        'Content-Type': 'application/x-www-form-urlencoded',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 Edg/125.0.0.0'
    }
    nam = cell.value
    # payload = {
    #     "action": "online",
    #     "source": "globalonline",
    #     "keyword": name
    # }
    pattern = r"^[\u4e00-\u9fa5]+[市州]"
    name = re.sub(pattern, "", nam)
    payload = "action=online&source=globalonline&keyword=" + quote(name)
    
    response = requests.post(url, headers=headers, json=payload)
    print("name: " + name)
    if(response.status_code == 200) :
        data = response.json()
        scienc_spots = data['data']
        for spot in scienc_spots:
            name2 = spot.get('word')
            # print("name2" + name2)
            num = spot.get('poiId')
            if(num != 0) :
                column_l = 'F'
                sheet[f'{column_l}{column_r}'] = spot.get('commentScore')
                column_l = 'G'
                sheet[f'{column_l}{column_r}'] = spot.get('commentCount')
                print(num)
                break
            
    else:
        print(f"请求失败，状态码: {response.status_code}")
        
workbook.save('tourist_spots.xlsx')
