import json
import random
import os

# Ensure the data directory exists
os.makedirs("data", exist_ok=True)

# Sample topics and phrases to build realistic news items
topics = [
    "AI", "Technology", "Healthcare", "Space", "Finance", "Education", "Climate",
    "Sports", "Politics", "Security", "Innovation", "Startups", "Research", "Energy",
    "Economy", "Cryptocurrency", "Entertainment", "Science", "Gaming", "Transportation"
]

actions = [
    "revolutionizes", "transforms", "impacts", "boosts", "disrupts", "enhances", "challenges",
    "advances", "explores", "invests in", "discovers", "implements", "analyzes", "develops"
]

descriptions = [
    "A major breakthrough in", "Experts discuss the future of", "New developments in",
    "Startups are changing the landscape of", "Government regulations affect",
    "Global leaders respond to", "Public reactions to", "Technological shifts in",
    "Studies reveal insights into", "Innovations are disrupting", "AI models are enhancing",
    "Major funding in", "Security concerns rise in", "Big data is transforming",
    "Quantum computing intersects with"
]

def generate_news_item():
    topic = random.choice(topics)
    action = random.choice(actions)
    desc_intro = random.choice(descriptions)
    secondary_topic = random.choice([t for t in topics if t != topic])

    title = f"{topic} {action} {secondary_topic}"
    description = f"{desc_intro} {topic.lower()} and {secondary_topic.lower()} sectors."

    news = {
        "title": title,
        "description": description,
        "popularity": random.randint(50, 100),  # Simulated popularity score
        "recency": random.randint(1, 10)        # Days ago
    }
    return news

# Generate 100 news items
news_data = [generate_news_item() for _ in range(100)]

# Save to data/news.json
with open("data/news.json", "w") as f:
    json.dump(news_data, f, indent=2)

print("✅ 100 news items generated and saved to data/news.json.")
