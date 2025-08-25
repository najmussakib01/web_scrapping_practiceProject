import requests
import bs4

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/92.0.4515.159 Safari/537.36"
}

result = requests.get("https://www.videoschool.com/photography/", headers=headers)
soup = bs4.BeautifulSoup(result.text, 'html.parser')
images = soup.select('.img-responsive')[0]['src']

image1 = requests.get(images)
f = open('image1.jpg', 'wb')
f.write(image1.content)
f.close()

