import requests
from bs4 import BeautifulSoup
import time
import csv
import json
from datetime import datetime

class NewsAggregator:
    def __init__(self):
        self.sources = {
            'techcrunch': 'https://techcrunch.com',
            'hackernews': 'https://news.ycombinator.com',
            'bbc': 'https://www.bbc.com/news/technology',
            'wired': 'https://www.wired.com',
            'theverge': 'https://www.theverge.com'
        }
        self.all_articles = []

    def scrape_techcrunch(self):
        """Scraper TechCrunch"""
        articles = []
        try:
            response = requests.get(self.sources['techcrunch'],
                                    headers={'User-Agent': 'Mozilla/5.0'})
            soup = BeautifulSoup(response.content, 'html.parser')

            for title in soup.find_all('h2', class_='post-block__title')[:10]:
                text = title.get_text().strip()
                if text:
                    articles.append({'title': text, 'source': 'TechCrunch'})
            print(f"  TechCrunch: {len(articles)} articles")
        except Exception as e:
            print(f"  TechCrunch error: {e}")
        return articles

    def scrape_hackernews(self):
        """Scraper Hacker News"""
        articles = []
        try:
            response = requests.get(self.sources['hackernews'])
            soup = BeautifulSoup(response.content, 'html.parser')

            for title in soup.find_all('span', class_='titleline')[:15]:
                text = title.get_text().strip()
                if text:
                    articles.append({'title': text, 'source': 'Hacker News'})
            print(f"  Hacker News: {len(articles)} articles")
        except Exception as e:
            print(f"  Hacker News error: {e}")
        return articles

    def scrape_bbc_tech(self):
        """Scraper BBC Technology"""
        articles = []
        try:
            response = requests.get(self.sources['bbc'],
                                    headers={'User-Agent': 'Mozilla/5.0'})
            soup = BeautifulSoup(response.content, 'html.parser')

            for title in soup.find_all('h3')[:10]:
                text = title.get_text().strip()
                if text and len(text) > 20:
                    articles.append({'title': text, 'source': 'BBC Technology'})
            print(f"  BBC: {len(articles)} articles")
        except Exception as e:
            print(f"  BBC error: {e}")
        return articles

    def scrape_all(self):
        """Scraper toutes les sources"""
        print("\n🕷️ Début du scraping...\n")

        self.all_articles.extend(self.scrape_techcrunch())
        time.sleep(1)

        self.all_articles.extend(self.scrape_hackernews())
        time.sleep(1)

        self.all_articles.extend(self.scrape_bbc_tech())
        time.sleep(1)

        print(f"\n✅ Total: {len(self.all_articles)} articles récupérés")
        return self.all_articles

    def filter_by_keywords(self, keywords_list):
        """Filtrer par plusieurs mots-clés"""
        results = {}

        for keyword in keywords_list:
            filtered = []
            for article in self.all_articles:
                if keyword.lower() in article['title'].lower():
                    filtered.append(article)
            results[keyword] = filtered
            print(f"  '{keyword}': {len(filtered)} articles")

        return results

    def display_summary(self, filtered_results):
        """Afficher un résumé"""
        print("\n" + "=" * 60)
        print("RÉSUMÉ DES ACTUALITÉS")
        print("=" * 60)

        for keyword, articles in filtered_results.items():
            if articles:
                print(f"\n📌 MOT-CLÉ: '{keyword.upper()}' ({len(articles)} articles)")
                print("-" * 40)
                for i, article in enumerate(articles[:5], 1):
                    print(f"  {i}. {article['title'][:100]}")
                    print(f"     Source: {article['source']}")

    def save_to_csv(self, filtered_results):
        """Sauvegarder dans CSV"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

        for keyword, articles in filtered_results.items():
            if articles:
                filename = f"news_{keyword}_{timestamp}.csv"
                with open(filename, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.DictWriter(f, fieldnames=['title', 'source'])
                    writer.writeheader()
                    writer.writerows(articles)
                print(f"\n💾 Sauvegardé: {filename}")

    def save_to_json(self, all_articles):
        """Sauvegarder en JSON"""
        filename = f"all_news_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(all_articles, f, indent=2, ensure_ascii=False)
        print(f"💾 Sauvegardé (JSON): {filename}")


def main():
    print("=" * 60)
    print("📰 NEWS AGGREGATOR - Multi-Sources")
    print("=" * 60)

    aggregator = NewsAggregator()

    aggregator.scrape_all()

    print("\n🔍 Entrez vos mots-clés (séparés par des virgules)")
    print("   Exemple: python, ai, startup, blockchain, data science")
    keywords_input = input("\nMots-clés: ")
    keywords = [k.strip() for k in keywords_input.split(',')]

    print("\n🎯 Résultats du filtrage:")
    filtered = aggregator.filter_by_keywords(keywords)

    aggregator.display_summary(filtered)

    aggregator.save_to_csv(filtered)
    aggregator.save_to_json(aggregator.all_articles)

    print("\n✨ Terminé!")


if __name__ == "__main__":
    main()