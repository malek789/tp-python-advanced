import asyncio
import json
from crawl4ai import AsyncWebCrawler
from crawl4ai.extraction_strategy import LLMExtractionStrategy


async def main():
    print("=" * 60)
    print("🧠 CRAWL4AI - EXTRACTION INTELLIGENTE")
    print("=" * 60)

    async with AsyncWebCrawler() as crawler:
        # Exemple: Extraire tous les liens d'une page
        print("\n📌 Extraction des liens...")
        result = await crawler.arun(
            url="https://ai.pydantic.dev",
            bypass_cache=True
        )

        if result.success:
            # Extraire les liens
            links = result.links
            print(f"\n🔗 Liens trouvés: {len(links.get('internal', [])) + len(links.get('external', []))}")

            print("\n📁 Liens internes:")
            for link in links.get('internal', [])[:10]:
                print(f"   - {link.get('href', '')[:80]}")

            print("\n🌐 Liens externes:")
            for link in links.get('external', [])[:5]:
                print(f"   - {link.get('href', '')[:80]}")

            # Sauvegarder les liens
            with open("extracted_links.json", "w", encoding="utf-8") as f:
                json.dump(links, f, indent=2, ensure_ascii=False)
            print("\n✅ Liens sauvegardés dans extracted_links.json")

            # Extraire les métadonnées
            print("\n📝 Métadonnées de la page:")
            if hasattr(result, 'metadata'):
                for key, value in result.metadata.items():
                    print(f"   - {key}: {str(value)[:100]}")


if __name__ == "__main__":
    asyncio.run(main())