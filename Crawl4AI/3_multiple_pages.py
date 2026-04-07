import asyncio
import requests
from xml.etree import ElementTree
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig
from crawl4ai.markdown_generation_strategy import DefaultMarkdownGenerator


def get_sitemap_urls(sitemap_url):
    """
    Récupère toutes les URLs d'un sitemap XML
    """
    print(f"📡 Récupération du sitemap: {sitemap_url}")

    try:
        response = requests.get(sitemap_url)
        response.raise_for_status()

        # Parser le XML
        root = ElementTree.fromstring(response.content)

        # Namespace du sitemap
        namespace = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'}

        # Extraire toutes les URLs
        urls = [loc.text for loc in root.findall('.//ns:loc', namespace)]

        print(f"✅ Trouvé {len(urls)} URLs")
        return urls

    except Exception as e:
        print(f"❌ Erreur: {e}")
        return []


async def crawl_sequential(urls, max_urls=5):
    """
    Crawl les URLs séquentiellement (une par une)
    """
    print(f"\n🕷️ Crawling séquentiel de {min(len(urls), max_urls)} URLs...")

    browser_config = BrowserConfig(
        headless=True,
        extra_args=["--disable-gpu", "--disable-dev-shm-usage", "--no-sandbox"],
    )

    crawl_config = CrawlerRunConfig(
        markdown_generator=DefaultMarkdownGenerator()
    )

    crawler = AsyncWebCrawler(config=browser_config)
    await crawler.start()

    results = []

    try:
        for i, url in enumerate(urls[:max_urls]):
            print(f"\n📄 [{i + 1}/{max_urls}] Crawling: {url[:60]}...")

            result = await crawler.arun(
                url=url,
                config=crawl_config,
                session_id="session1"
            )

            if result.success:
                print(f"   ✅ Succès - {len(result.markdown)} caractères")
                results.append({
                    'url': url,
                    'content': result.markdown,
                    'success': True
                })
            else:
                print(f"   ❌ Échec: {result.error_message}")
                results.append({
                    'url': url,
                    'success': False
                })

    finally:
        await crawler.close()

    return results


async def main():
    print("=" * 60)
    print("🕷️ CRAWL4AI - MULTIPLE PAGES CRAWLING")
    print("=" * 60)

    # URLs des sitemaps
    sitemaps = [
        "https://ai.pydantic.dev/sitemap.xml",
        "https://docs.crawl4ai.com/sitemap.xml"
    ]

    all_urls = []
    for sitemap in sitemaps:
        urls = get_sitemap_urls(sitemap)
        all_urls.extend(urls)

    if all_urls:
        print(f"\n📊 Total URLs trouvées: {len(all_urls)}")

        # Crawler séquentiel
        results = await crawl_sequential(all_urls, max_urls=5)

        # Sauvegarder les résultats
        print("\n" + "=" * 60)
        print("💾 SAUVEGARDE DES RÉSULTATS")
        print("=" * 60)

        for i, result in enumerate(results):
            if result['success']:
                filename = f"page_{i + 1}.md"
                with open(filename, "w", encoding="utf-8") as f:
                    f.write(f"# Source: {result['url']}\n\n")
                    f.write(result['content'])
                print(f"✅ Sauvegardé: {filename}")

        # Statistiques
        success_count = sum(1 for r in results if r['success'])
        print(f"\n📊 Statistiques:")
        print(f"   - Succès: {success_count}/{len(results)}")
        print(f"   - Échecs: {len(results) - success_count}")

    else:
        print("❌ Aucune URL trouvée")


if __name__ == "__main__":
    asyncio.run(main())