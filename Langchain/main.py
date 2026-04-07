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
        ("1_predictions.py", "TP1: Prédictions simples"),
        ("2_prompt_templates.py", "TP2: Prompt Templates"),
        ("3_structured_output.py", "TP3: Sortie structurée"),
        ("4_agent.py", "TP4: Agent avec outils"),
        ("5_memory.py", "TP5: Module mémoire"),
        ("6_rag.py", "TP6: RAG"),
    ]

    print("🚀 LANCEMENT DES TPS LANGCHAIN")

    for script, desc in scripts:
        input(f"\nAppuie sur Entrée pour lancer: {desc}")
        run_script(script, desc)