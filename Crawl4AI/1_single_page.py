import asyncio
from crawl4ai import AsyncWebCrawler


async def main():
    print("🕷️ Démarrage du crawling...")

    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url="https://ai.pydantic.dev/",
        )

        print("\n" + "=" * 50)
        print("📄 CONTENU EN MARKDOWN")
        print("=" * 50)
        print(result.markdown[:2000])  # Affiche les 2000 premiers caractères
        print("\n... (suite tronquée)")

        print("\n" + "=" * 50)
        print("📊 STATISTIQUES")
        print("=" * 50)
        print(f"Longueur du markdown: {len(result.markdown)} caractères")
        print(f"Succès: {result.success}")


if __name__ == "__main__":
    asyncio.run(main())