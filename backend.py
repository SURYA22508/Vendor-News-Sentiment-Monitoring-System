from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from urllib.parse import quote_plus
import requests
import time
import string

from nltk.tokenize import word_tokenize
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from collections import Counter
from nltk.corpus import stopwords
import matplotlib.pyplot as plt

from datetime import date, timedelta
from dateutil.relativedelta import relativedelta
import pandas as pd
from IPython.display import display
pd.set_option('display.max_colwidth', None)
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

print('installation completed')


def vendor_name_(name):
    name_encoded = quote_plus(name)
    return 'http://www.google.com/search?q='+name_encoded+'&tbm=nws'


def collect_ray_data(url):
    #for traversing all pages in news.
    driver = webdriver.Chrome()
    driver.get(url)
    

    final_text=[]
    final_sub_text=[]
    final_time=[]
    final_link=[]
    final_in=[]
    i=2
    while True:
        print(i)
        i+=1            


        divs = driver.find_elements(By.XPATH,'//*[@id="rso"]/div/div/div')
        for div_ in divs:
            try:
                text = div_.find_element(By.XPATH, './/div/div/a/div/div[2]/div[2]').text
                sub_text = div_.find_element(By.XPATH, './/div/div/a/div/div[2]/div[3]').text
                time_ = div_.find_element(By.XPATH, './/div/div/a/div/div[2]/div[4]/div/span').text
                #print('time',time_)
                time,result=check_time(time_)
                #print('in')
                link = div_.find_elements(By.XPATH,'.//div/div/a')[0].get_attribute("href")
                final_text.append(text)
                final_sub_text.append(sub_text)
                final_time.append(time)
                final_link.append(link)

            except:
                pass
                #print('no link')


          
        #to next page slide
        
        path='//*[@id="pnnext"]'
        next_=driver.find_elements(By.XPATH,path)
        
        try:
            next_url=next_[0].get_attribute("href")
            driver.get(next_url)
        except:
            break
        #time.sleep(5)

    ''' print(len(final_link))
    print(len(final_text))
    print(len(final_sub_text))
    print(len(final_time))
    print(len(final_in))
       #combine text for whol'''
    
    #return final_text,final_sub_text,final_time,final_link
    
    driver.quit()
    data=pd.DataFrame({'Text':final_text[:],'Sub text':final_sub_text[:],'Time':final_time[:],'Link':final_link[:]})
    return data

from datetime import datetime, date, timedelta
from dateutil.relativedelta import relativedelta
import pandas as pd

def check_time(time_):
    #print('input:', time_)

    try:
        # case: "26 Aug 2025"
        time = datetime.strptime(time_, "%d %b %Y").date()

    except:
        date_split = time_.split(' ')

        if len(date_split) < 2:
            time = pd.NaT

        else:
            value = date_split[0]
            unit = date_split[1]

            if unit == 'hours':
                time = date.today()

            elif unit == 'day':
                time = date.today() - timedelta(days=1)

            elif unit == 'days':
                time = date.today() - timedelta(days=int(value))

            elif unit == 'weeks':
                time = date.today() - timedelta(weeks=int(value))

            elif unit == 'month':
                time = date.today() - relativedelta(months=int(value))

            else:
                if unit == 'sept':
                    time = date(int(data_split[2]),9,int(value))

    if pd.isna(time):
        result = False
    else:
        
        check = lambda t: t >= date.today() - relativedelta(months=6)
        result = check(time)

    #print("parsed time:", time, "result:", result)
    return time, result




import requests
from datetime import date
from dateutil.relativedelta import relativedelta
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# ----------- session with retry (added) -----------

retry_strategy = Retry(
    total=3,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)

adapter = HTTPAdapter(max_retries=retry_strategy)

session = requests.Session()
session.mount("http://", adapter)
session.mount("https://", adapter)

# ----------- function (changed part applied) -----------

def selecting_data(data):
    display(data)
    links = data['Link']
    times = data['Time']
    accept = []

    check = lambda t: 'yes' if pd.notna(t) and t >= date.today() - relativedelta(months=1) else 'no'

    for time, link in zip(times, links):
        if check(time) == 'yes':
            headers = {
                "Accept": "application/json",
                "User-Agent": "Mozilla/5.0"
            }

            try:
                response = session.get(link, headers=headers, timeout=10)
                #print(response)

                if response.status_code == 200:
                    accept.append('yes')
                else:
                    accept.append('No')

            except requests.exceptions.RequestException:
                accept.append('No')
        else:
            accept.append('No')

    data['Accept'] = accept

    df_sorted = data.sort_values(by="Time", ascending=False)
    require = df_sorted[df_sorted['Accept'] == 'yes']

    return require



def inner_data_(analytic_data):
    driver = webdriver.Chrome()

    link=analytic_data['Link']
    inner_headings = []
    inner_detail = []
    i=0
    j=0
    for i,li in enumerate(link):
        #print("=============================================================================================",i)
        #print(li)
        try:
            partial_headings = []
            partial_detail = []
    
            driver.get(li)
            time.sleep(5)
    
            #wait = WebDriverWait(driver, 10)
            # -------- H1 TAGS --------
            h1_tags = driver.find_elements(By.TAG_NAME, "h1")
            print(h1_tags)
            for h1 in h1_tags:
                text = h1.text.strip()
                if text:
                    partial_headings.append(text)
                    print('h1:', text)
    
            # -------- P TAGS --------
            p_tags = driver.find_elements(By.TAG_NAME, "p")
            print(p_tags)
            for p in p_tags:
                text = p.text.strip()
                if text:
                    partial_detail.append(text)
                    print('p:', text)
    
            # Always append (even if empty)
            inner_headings.append(" ".join(partial_headings))
            inner_detail.append(partial_detail)
            i+=1
        except:
            j+=1
            print(f"Error in link {li}")
            inner_headings.append("")
            inner_detail.append("")
    #print("succ:",i,"fail:",j)
    analytic_data['inner headings'] =inner_headings
    analytic_data['inner detail']=inner_detail
    return analytic_data


def topic_related_text_extraction(data):
    text=list(data['Text'])
    sub_text=list(data['Sub text'])
    topics=list(data['inner headings'])
    
    texts=list(data['inner detail'])
    extracted_text=[]
    for text_,topic_,mtext_,sub_text_ in zip(texts,topics,text,sub_text):
        # print(text_,topic_,"<<============")
        if text_==[] or topic_=='':
            extracted_text.append(mtext_+' '+sub_text_)
            #print("in")
        else:
            #print("on")
            topic=topic_
            #print('topic:',topic)
            ac_li=[]
            end=0
            emb_topic = model.encode(topic, convert_to_tensor=True)

            for i,text in enumerate(text_):
                #print(text)
                # Convert to embeddings
                emb_text = model.encode(text, convert_to_tensor=True)
                # Similarity
                similarity = util.cos_sim(emb_text, emb_topic)
                score = similarity[0][0].item()
                if score>0.3:
                    ac_li.append(1)
                   # print(score,'--->',text)
                    end=i
                else:
                    ac_li.append(0)
    
            if 1 in ac_li:
                start=ac_li.index(1)
            else:
                start=end=0
            related=text_[start:end+1]
            #print(related)
            extracted_text.append(mtext_+" "+topic+''.join(related)+" "+sub_text_[:-3])
            #print(ac_li)
            
    data['analysis text']=extracted_text
    return data


def sentiment_analyse(sentiment_text):




    analyzer = SentimentIntensityAnalyzer()
    score = analyzer.polarity_scores(sentiment_text)
    neg = score['neg']
    pos = score['pos']
    neu = score['neu']
    compound = score['compound']

    #print(score)
    if compound >= 0.05:
        result='strongly +ve'
    elif compound <= -0.05:
        result='strongly -ve'
    else:
        if neg > pos and neg>=0.4:
            result="-ve"
        elif neg < pos and pos>=0.4:
            result="+ve"
        else:
            result="nue"
    return neg,neu,pos,compound,result


def final_analysis(data):
    text=data['analysis text']
    print(type(text))
    neg=[]
    neu=[]
    pos=[]
    compound=[]
    result=[]
    for tex in text:
        lower_case=tex.lower()
        cleaned_text = lower_case.translate(str.maketrans('','',string.punctuation))
        s_text=sentiment_analyse(cleaned_text)
        neg_,neu_,pos_,compound_,result_=s_text
        neg.append(neg_)
        neu.append(neu_)
        pos.append(pos_)
        compound.append(compound_)
        result.append(result_)
        print("-----------------------")
    data['Score']=compound
    data['Result']=result
    return data


def store_data(result_data,name):
    result_data['Name']=[name]*len(result_data['Link'])
    print('result data:',result_data)
    final_sheet=result_data[['Name','Text','Time','Link','analysis text','Score','Result']]

    print("==================")
    print(final_sheet)
    #final_sheet.to_excel('test_result.xlsx',mode='a',header=True)
    import os
    import pandas as pd


    file = "finalize.xlsx"

    if os.path.exists(file):
        with pd.ExcelWriter(
            file,
            engine="openpyxl",
            mode="a",
            if_sheet_exists="overlay"
        ) as writer:
            
            startrow = writer.book["Sheet1"].max_row
            
            final_sheet.to_excel(
                writer,
                sheet_name="Sheet1",
                index=False,
                header=False,
                startrow=startrow
            )
    else:
        final_sheet.to_excel(file, index=False)

    print("**** completed successfully ****")

