import os
import asyncio
import psutil
import requests
from xml.etree import ElementTree
from typing import List
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, CacheMode
from datetime import datetime


async def crawl_parallel(urls: List[str], max_concurrent: int = 5):
    """
    Crawl plusieurs URLs en parallèle pour plus de rapidité
    """
    print(f"\n⚡ Crawling parallèle avec {max_concurrent} connexions simultanées")
    print("=" * 50)

    # Suivi de la mémoire
    process = psutil.Process(os.getpid())

    def log_memory(prefix: str = ""):
        current_mem = process.memory_info().rss // (1024 * 1024)
        print(f"{prefix} 💾 Mémoire: {current_mem} MB")

    # Configuration
    browser_config = BrowserConfig(
        headless=True,
        verbose=False,
        extra_args=["--disable-gpu", "--disable-dev-shm-usage", "--no-sandbox"],
    )

    crawl_config = CrawlerRunConfig(cache_mode=CacheMode.BYPASS)

    # Créer le crawler
    crawler = AsyncWebCrawler(config=browser_config)
    await crawler.start()

    log_memory("🟢 Démarrage")

    try:
        success_count = 0
        fail_count = 0
        all_results = []

        # Traiter par lots
        for i in range(0, len(urls), max_concurrent):
            batch = urls[i:i + max_concurrent]
            print(f"\n📦 Lot {i // max_concurrent + 1}: {len(batch)} URLs")

            # Créer les tâches
            tasks = []
            for j, url in enumerate(batch):
                session_id = f"parallel_{i}_{j}"
                task = crawler.arun(url=url, config=crawl_config, session_id=session_id)
                tasks.append(task)

            log_memory(f"   Avant lot {i // max_concurrent + 1}")

            # Exécuter en parallèle
            results = await asyncio.gather(*tasks, return_exceptions=True)

            # Traiter les résultats
            for url, result in zip(batch, results):
                if isinstance(result, Exception):
                    print(f"   ❌ Erreur {url[:50]}: {str(result)[:50]}")
                    fail_count += 1
                elif result.success:
                    print(f"   ✅ Succès {url[:50]}... ({len(result.markdown)} caractères)")
                    success_count += 1
                    all_results.append({
                        'url': url,
                        'content': result.markdown,
                        'success': True
                    })
                else:
                    print(f"   ❌ Échec {url[:50]}")
                    fail_count += 1

            log_memory(f"   Après lot {i // max_concurrent + 1}")

        return all_results, success_count, fail_count

    finally:
        await crawler.close()
        log_memory("🔴 Fin")


def get_urls_from_sitemap(sitemap_url):
    """Récupère les URLs d'un sitemap"""
    try:
        response = requests.get(sitemap_url)
        response.raise_for_status()
        root = ElementTree.fromstring(response.content)
        namespace = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
        urls = [loc.text for loc in root.findall('.//ns:loc', namespace)]
        return urls
    except Exception as e:
        print(f"❌ Erreur sitemap {sitemap_url}: {e}")
        return []


async def main():
    print("=" * 60)
    print("⚡ CRAWL4AI - PARALLEL CRAWLING")
    print("=" * 60)

    # URLs à crawler (exemples)
    test_urls = [
        "https://ai.pydantic.dev",
        "https://ai.pydantic.dev/api/",
        "https://ai.pydantic.dev/agents/",
        "https://ai.pydantic.dev/dependencies/",
        "https://ai.pydantic.dev/mcp/",
        "https://ai.pydantic.dev/logfire/",
        "https://ai.pydantic.dev/cli/",
        "https://ai.pydantic.dev/examples/",
    ]

    print(f"\n📊 {len(test_urls)} URLs à crawler")

    # Crawler en parallèle
    results, success, failed = await crawl_parallel(test_urls, max_concurrent=4)

    # Sauvegarder les résultats
    print("\n" + "=" * 60)
    print("💾 SAUVEGARDE")
    print("=" * 60)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    for i, result in enumerate(results):
        if result['success']:
            filename = f"parallel_result_{i + 1}_{timestamp}.md"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(f"# URL: {result['url']}\n\n")
                f.write(result['content'][:5000])  # Limiter pour l'exemple
            print(f"✅ {filename}")

    # Résumé
    print("\n" + "=" * 60)
    print("📊 RÉSUMÉ FINAL")
    print("=" * 60)
    print(f"✅ Succès: {success}")
    print(f"❌ Échecs: {failed}")
    print(f"📊 Total: {success + failed}")

    # Sauvegarder un fichier récapitulatif
    summary_file = f"crawl_summary_{timestamp}.txt"
    with open(summary_file, "w", encoding="utf-8") as f:
        f.write("RAPPORT DE CRAWLING\n")
        f.write("=" * 50 + "\n")
        f.write(f"Date: {datetime.now()}\n")
        f.write(f"URLs traitées: {success + failed}\n")
        f.write(f"Succès: {success}\n")
        f.write(f"Échecs: {failed}\n\n")
        f.write("URLs crawler avec succès:\n")
        for r in results:
            if r['success']:
                f.write(f"  - {r['url']}\n")

    print(f"\n📄 Rapport sauvegardé: {summary_file}")


if __name__ == "__main__":
    asyncio.run(main())