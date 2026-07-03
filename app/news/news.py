import feedparser

RSS_FEEDS = [
    "https://feeds.bbci.co.uk/sport/football/rss.xml",
    "https://www.espn.com/espn/rss/soccer/news",
]

def get_news():
    stories = []

    for feed in RSS_FEEDS:
        parsed = feedparser.parse(feed)

        for entry in parsed.entries:
            stories.append({
                "title": entry.title,
                "link": entry.link,
                "source": feed,
            })

    return stories

