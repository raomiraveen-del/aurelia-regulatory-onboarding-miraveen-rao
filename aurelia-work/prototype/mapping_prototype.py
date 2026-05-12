import json
import os

# Get the current file's directory
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
data_dir = os.path.join(parent_dir, 'data')

# Load the clauses
clauses_file = os.path.join(data_dir, 'sample_clauses.json')
with open(clauses_file, 'r', encoding='utf-8') as f:
    clauses_data = json.load(f)
    clauses = clauses_data['clauses']

# Load the news
news_file = os.path.join(data_dir, 'example_news.json')
with open(news_file, 'r', encoding='utf-8') as f:
    news_data = json.load(f)
    news_items = news_data['news_items']

# Function to match news to clauses
def match_news_to_clauses(news_item, clauses):
    news_title = news_item['title'].lower()
    news_summary = news_item['summary'].lower()
    news_text = news_title + " " + news_summary
    
    matches = []
    
    for clause in clauses:
        for keyword in clause['keywords']:
            if keyword.lower() in news_text:
                matches.append({
                    'clause_id': clause['id'],
                    'standard': clause['standard'],
                    'clause_number': clause['clause_number'],
                    'title': clause['title'],
                    'matched_keyword': keyword
                })
                break
    
    return matches

# Run matching for all news
print("=" * 70)
print("REGULATORY INTELLIGENCE PROTOTYPE - News to Clause Mapping")
print("=" * 70)
print()

for news in news_items:
    print(f"📰 NEWS: {news['title']}")
    print(f"   Category: {news['category']} | Jurisdiction: {news['jurisdiction']}")
    print()
    
    matches = match_news_to_clauses(news, clauses)
    
    if matches:
        print(f"   ✅ Relevant clauses found ({len(matches)}):")
        for match in matches[:5]:
            print(f"      - {match['standard']} {match['clause_number']}: {match['title']}")
            print(f"        (matched keyword: '{match['matched_keyword']}')")
    else:
        print("   ⚠️ No relevant clauses found")
    
    print()
    print("-" * 70)
    print()

print("=" * 70)
print("Prototype complete. This demonstrates how Project Newsman")
print("will automatically map news articles to regulatory clauses.")
print("=" * 70)