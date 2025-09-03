import requests 
from bs4 import BeautifulSoup
import pprint
res=requests.get('https://news.ycombinator.com/news')
res2=requests.get('https://news.ycombinator.com/?p=2')

soup=BeautifulSoup(res.text,'html.parser')
links=soup.select('.titleline')
subtext=soup.select('.subtext')

soup2=BeautifulSoup(res.text,'html.parser')
links2=soup.select('.titleline')
subtext2=soup.select('.subtext')

megalinks=links+links2
megasubtext=subtext+subtext2

def sort_stories_by_votes(hnlist):
   return sorted(hnlist,key= lambda k:k['votes'], reverse=True)

def create_custom_hn(links,subtext):
    hn=[]
    for idx,item in enumerate(links):
        title=item.getText()
        href=item.get('href',None)
        votes=subtext[idx].select('.score')
        if len(votes):
         points=int(votes[0].getText().replace('points',''))
         if points>100:
          hn.append({'title':title,'link':href,'votes':points})
    return sort_stories_by_votes(hn)

pprint.pprint(create_custom_hn(megalinks,megasubtext))