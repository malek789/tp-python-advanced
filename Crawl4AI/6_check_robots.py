import requests

def check_robots_txt(domain):
    """
    Vérifie les règles d'un site pour le scraping
    """
    robots_url = f"https://{domain}/robots.txt"

    print(f"\n🔍 Vérification de {robots_url}")
    print("=" * 50)

    try:
        response = requests.get(robots_url)

        if response.status_code == 200:
            print("✅ robots.txt trouvé\n")
            print(response.text[:1000])

            # Vérifier les règles pour les bots
            if "User-agent: *" in response.text:
                print("\n⚠️ Règles pour tous les bots:")

            if "Disallow: /" in response.text:
                print("   - Désactivation complète détectée!")
            elif "Crawl-delay:" in response.text:
                delay = [l for l in response.text.split('\n') if 'Crawl-delay:' in l]
                print(f"   - Délai recommandé: {delay}")

        else:
            print("⚠️ Pas de robots.txt trouvé")

    except Exception as e:
        print(f"❌ Erreur: {e}")


def main():
    print("=" * 60)
    print("🤝 WEB SCRAPING - ÉTHIQUE ET ROBOTS.TXT")
    print("=" * 60)

    # Vérifier plusieurs sites
    sites = [
        "github.com",
        "youtube.com",
        "wikipedia.org",
        "ai.pydantic.dev"
    ]

    for site in sites:
        check_robots_txt(site)

    print("\n" + "=" * 60)
    print("💡 RECOMMANDATIONS:")
    print("=" * 60)
    print("1. Toujours vérifier robots.txt avant de scraper")
    print("2. Respecter les délais (Crawl-delay)")
    print("3. Ne pas surcharger les serveurs")
    print("4. S'identifier avec un User-Agent spécifique")
    print("5. Limiter le nombre de requêtes par seconde")


if __name__ == "__main__":
    main()