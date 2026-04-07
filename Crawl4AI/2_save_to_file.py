import asyncio
from crawl4ai import AsyncWebCrawler
from datetime import datetime


async def main():
    print("🕷️ Crawling et sauvegarde...")

    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url="https://ai.pydantic.dev/",
        )

        if result.success:
            # Sauvegarder en Markdown
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"pydantic_ai_docs_{timestamp}.md"

            with open(filename, "w", encoding="utf-8") as f:
                f.write(result.markdown)

            print(f"✅ Sauvegardé dans: {filename}")
            print(f"📏 Taille: {len(result.markdown)} caractères")

            # Sauvegarder aussi en HTML brut
            html_filename = f"pydantic_ai_raw_{timestamp}.html"
            with open(html_filename, "w", encoding="utf-8") as f:
                f.write(result.html)

            print(f"✅ HTML sauvegardé dans: {html_filename}")
        else:
            print("❌ Échec du crawling")


if __name__ == "__main__":
    asyncio.run(main())