articles = [
    {"title": "How to test", "author": "michael", "tags": ["qa", "python"], "favorites": 12},
    {"title": "Docker basics", "author": "dana", "tags": ["docker"], "favorites": 30},
    {"title": "Pytest tips", "author": "michael", "tags": ["qa", "pytest"], "favorites": 7},
    {"title": "API testing", "author": "yossi", "tags": ["qa", "api"], "favorites": 21},
]


def titles_by_author(articles: list[dict], author: str) -> list[str]:
    return [article["title"] for article in articles if article["author"] == author]


def most_favorited(articles: list[dict]) -> dict:
    if not articles:
        return {}
    best_article = articles[0]
    best = articles[0]["favorites"]
    for index,article in enumerate(articles):
        if article["favorites"] > best:
            best = article["favorites"]
            best_article = articles[index]
    return best_article


def count_tags(articles: list[dict]) -> dict:
    tag_counts = {}
    for article in articles:
        for tag in article["tags"]:
            if tag in tag_counts:
                tag_counts[tag] += 1
            else:
                tag_counts[tag] = 1
    return tag_counts


def total_favorites_per_author(articles: list[dict]) -> dict:
    favorites_by_author = {}
    for article in articles:
        if article["author"] in favorites_by_author:
            favorites_by_author[article["author"]] += article["favorites"]
        else:
            favorites_by_author[article["author"]] = article["favorites"]
    return favorites_by_author

#1
print(titles_by_author(articles, "michael"))
print(titles_by_author(articles, "nobody"))
#2
print(most_favorited(articles))
#3
print(count_tags(articles))
#4
print(total_favorites_per_author(articles))
