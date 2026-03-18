import requests   
headers={'User-Agent':'Mozilla/5.0 (Windows NT 6.1; Win64; x64; rv:88.0) Gecko/20100101 Firefox/88.0'}  #模拟成火狐浏览器  
response = requests.get("https://www.mct.gov.cn/mctso/s?qt=5A%E6%99%AF%E5%8C%BA",headers=headers)  #模拟请求url  
print(response.text)