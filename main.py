import requests
import random
import time
import jieba
from bs4 import BeautifulSoup
#所爬取的小说目录网页
#url = 'http://www.biqugse.com/90466/'
#url = 'http://www.biqugse.com/27645/'
url = 'http://www.biqugse.com/1875/'
#url = 'http://www.biqugse.com/12302/'
#url = 'http://www.biqugse.com/8820/'

#利用requests获得网页信息
resp = requests.get(url,headers = {"user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36 Edg/105.0.1343.42",
"referer":"http://www.biqugse.com/case.php?m=search","host":"www.biqugse.com","cookie":"PHPSESSID=snja231ac1ibq8ji3vh81kngd5; ac30dd80c4d7d9d53b73bdd8bb9aaf43=1; obj=1"},timeout=120)

#利用BeautifulSoup获取小说目录
source = resp.content
soup = BeautifulSoup(source,'html.parser')
#通过寻找id  list来获取小说目录信息
soup_new = soup.find('div',id="list")

#开始爬取小说文本
with open('test.txt','w',encoding='utf8') as f_entire:
    for chapter in soup_new.find_all('a'):

        # 利用BeautifulSoup获取小说对应章节的链接
        titlename = chapter.text
        print(titlename)
        chapterlink = f"http://www.biqugse.com/{chapter.attrs['href']}"
        #该网站爬一定次数会爬取失败一次，但是并不影响继续爬取，还可以继续访问（疑似为反爬机制），
        #为保障爬虫程序的连续并获得足量的大数据课程实验数据数据，所以可以将requests的timeout调短，并用try
        #except来处理爬取失败，跳过爬取失败的章节，代价是少部分章节爬取失败没有信息
        flag = False
        while(flag == False):
            try:
                #利用requests获得对应章节的网页信息
                r2 = requests.get(chapterlink,headers = {"user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36 Edg/105.0.1343.42",
"referer":"http://www.biqugse.com/case.php?m=search","host":"www.biqugse.com","cookie":"PHPSESSID=snja231ac1ibq8ji3vh81kngd5; ac30dd80c4d7d9d53b73bdd8bb9aaf43=1; obj=1"},timeout=8)
                print(r2)


            #去除信息中的<br/><br>标签
                so2 = BeautifulSoup(r2.text.replace('<br/>','  ').replace('<br>','  '),'html.parser')
            #通过寻找id  content来获取小说文本信息
                so2_new = so2.select_one("#content")

            #利用jieba库对文本信息分词
#                result = jieba.lcut(so2_new.text.replace('\u3000','  '))

            #存储得到的文本
#               for word in result:
#                    f_entire.write(f'{word}  ')
                f_entire.write(so2_new.text.replace('\u3000','  '))
                tm = random.randint(1, 3)
                time.sleep(tm)
                print("爬取成功")
                flag = True
        # 若requests获得对应章节的网页信息失败，未防止爬虫程序中断，则选择跳过当前章节，直接爬取下一章节
            except:
                print("此章节爬取失败，再次爬取")
            # 等待一定时间后继续爬取
                tm = random.randint(3, 5)
                time.sleep(tm)
