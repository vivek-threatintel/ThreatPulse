import feedparser

RSS_URL = "https://feeds.feedburner.com/TheHackersNews"

feed = feedparser.parse(RSS_URL)

for article in feed.entries[:5]:
    print(article.title)
