import subprocess
import sys


def run_script(script_name, description):
    print(f"\n{'=' * 60}")
    print(f"📌 {description}")
    print('=' * 60)
    try:
        subprocess.run([sys.executable, script_name], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Erreur dans {script_name}: {e}")
    except FileNotFoundError:
        print(f"⚠️ Fichier {script_name} non trouvé")


if __name__ == "__main__":
    scripts = [
        ("1_single_page.py", "TP4-1: Single Page Crawl"),
        ("2_save_to_file.py", "TP4-2: Sauvegarde en fichier"),
        ("3_multiple_pages.py", "TP4-3: Multiple Pages avec Sitemap"),
        ("4_parallel_crawling.py", "TP4-4: Parallel Crawling"),
        ("5_smart_extraction.py", "TP4-5: Extraction intelligente"),
        ("6_check_robots.py", "TP4-6: Vérification robots.txt"),
    ]

    print("🚀 LANCEMENT DES TPS CRAWL4AI")

    for script, desc in scripts:
        input(f"\nAppuie sur Entrée pour lancer: {desc}")
        run_script(script, desc)