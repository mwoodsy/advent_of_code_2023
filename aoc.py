import requests_cache
from bs4 import BeautifulSoup
from decouple import config
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

cookies = {'session': config('SESSION')}
session = requests_cache.CachedSession('cache/data')

def getPageText(url):
    return session.get(url, verify=False, cookies=cookies).text


class PuzzleInput:
    def __init__(self, day, element=None, index=None):
        self.day = day
        self.element = element
        self.index = index
        self.url = f'https://adventofcode.com/2023/day/{day}'
        self.data = ''

        if(element is not None):
            html_text = getPageText(self.url)
            soup = BeautifulSoup(html_text, 'html.parser')
            self.data = soup.find_all(element)[index].contents[0]
        else:
            self.url += "/input"
            self.data = getPageText(self.url)

    def makeList(self, datatype = int, delim = "\n", strip = True):
        if strip:
            return list(map(datatype, self.data.strip().split(delim)))
        else:
            return list(map(datatype, self.data.split(delim)))
    
    def get(self, datatype = str):
        return self.data