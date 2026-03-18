from urllib.parse import quote
import requests
import json
import pandas as pd
import openpyxl
import time
import re
import math
import random

def remove_non_printable_characters(comment):
    # 正则表达式匹配非打印字符
    non_printable_regex = re.compile(r'[\x00-\x1F\x7F]')
    # 使用正则表达式替换非打印字符为空字符串
    cleaned_comment = non_printable_regex.sub('', comment)
    return cleaned_comment



workbook = openpyxl.load_workbook('tourist_spots.xlsx')

sheet = workbook['Sheet1']  # 替换 'Sheet1' 为你的工作表名称

column_letter = 'A'
column_cells = sheet[column_letter]
PIU = sheet['E']
COU = sheet['G']
column_r = 0


for cell in column_cells[1:7]:
    time.sleep(random.uniform(0.0, 1.0))
    print(cell.value)
    column_r += 1
    name = cell.value
    piuID = PIU[column_r].value
    count = COU[column_r].value
    if(count == 0) : 
        continue
    print(count)
    url = 'https://m.ctrip.com/restapi/soa2/13444/json/getCommentCollapseList'
    
    headers = {

        "Accept": "*/*",
        "Accept-Encoding": "gzip, deflate, br, zstd",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
        "Content-Length": "278",
        "Content-Type": "application/json",
        "Cookie": "UBT_VID=1718265989731.38aeddnQE2SJ; MKT_CKID=1718265989963.5ncto.s114; GUID=09031136417820289779; _RSG=cJKANMQElP0BR3UEflbcMB; _RDG=28692f8c7063ec2ec325da764d579ff8ec; _RGUID=066f39a5-9729-44e6-b5a6-96fa4e7836cb; MKT_Pagesource=PC; nfes_isSupportWebP=1; Session=smartlinkcode=U130026&smartlinklanguage=zh&SmartLinkKeyWord=&SmartLinkQuary=&SmartLinkHost=; Union=AllianceID=4897&SID=130026&OUID=&createtime=1718692382&Expires=1719297182301; manualclose=1; _jzqco=%7C%7C%7C%7C1718688578502%7C1.1160764900.1718265989966.1718698884712.1718699246164.1718698884712.1718699246164.undefined.0.0.34.34; _bfa=1.1718265989731.38aeddnQE2SJ.1.1718698885125.1718699246303.8.3.290510; _RF1=58.194.168.129",
        "Cookieorigin": "https://you.ctrip.com",
        "Origin": "https://you.ctrip.com",
        "Priority": "u=1, i",
        "Referer": "https://you.ctrip.com/",
        "Sec-Ch-Ua": "\"Not/A)Brand\";v=\"8\", \"Chromium\";v=\"126\", \"Microsoft Edge\";v=\"126\"",
        "Sec-Ch-Ua-Mobile": "?0",
        "Sec-Ch-Ua-Platform": "\"Windows\"",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-site",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36 Edg/126.0.0.0"
    }
    count = math.ceil(count / 100)
    count = min(count, 10)
    cnt1 = 0
    tmpL = 'A'
    workbooktmp = openpyxl.Workbook()
    sheet = workbooktmp.active
    sheet.title = "Sheet1"
    file_name = name + '.xlsx'
    for page in range(1,count+1) : 
        
        payload = {
            "arg":{
                "channelType": 2,
                "collapseType": 0,
                "commentTagId": 0,
                "pageIndex": page,
                "pageSize": 100,
                "poiId": piuID,
                "sourceType": 1,
                "sortType": 3,
                "starType": 0
            },
            "head":{
                "cid": "09031136417820289779",
                "ctok": "",
                "cver": "1.0",
                "lang": "01",
                "sid": "8888",
                "syscode": "09",
                "auth": "",
                "xsid": "",
                "extension": []
            }
        }
        time.sleep(random.uniform(0.0, 1.0))
        response = requests.post(url, headers=headers, json=payload)
        print("name: " + name + " page: " + str(page))
        if(response.status_code == 200) :
            data = response.json()
            commentlist = data['result']['items']
            if(commentlist == None) :
                break
            for spot in commentlist:
                cnt1 += 1
                comment = spot.get('content')
                cleaned_comment = remove_non_printable_characters(comment)
                sheet[f'{tmpL}{cnt1}'] = cleaned_comment 
        else:
            print(f"请求失败，状态码: {response.status_code}")
    
    workbooktmp.save(file_name)
        
