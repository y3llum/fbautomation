from app.news.news import get_news

print("⚽ FootballBot v0.1")
print()

stories = get_news()

print(f"Found {len(stories)} stories\n")

for story in stories[:10]:
    print(f"• {story['title']}")
