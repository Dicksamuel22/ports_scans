# main.py - Programme principal du scanner de ports
import sys
import time
from utils import valider_ip, valider_plage_ports, afficher_banniere
from scanner import scanner_plage_ports, afficher_resultats

def demander_ip():
    """
    Demande l'IP à l'utilisateur et la valide
    """
    while True:
        ip = input(" Entrez l'adresse IP cible : ").strip()
        
        if valider_ip(ip):
            return ip
        else:
            print(" IP invalide ! Format attendu : 192.168.1.1")
            print("   (chaque nombre doit être entre 0 et 255)\n")

def demander_plage_ports():
    """
    Demande la plage de ports à l'utilisateur et la valide
    """
    print("\n Options de ports :")
    print("   - Un seul port : 80")
    print("   - Une plage : 20-100")
    print("   - Ports valides : 1 à 65535")
    
    while True:
        plage = input("\n Entrez le port ou la plage de ports : ").strip()
        
        resultat = valider_plage_ports(plage)
        if resultat:
            return resultat
        else:
            print(" Plage invalide ! Utilisez un format comme '80' ou '20-100'")
            print("   (les ports doivent être entre 1 et 65535)\n")

def demander_delai():
    """
    Demande le délai entre les scans (optionnel)
    """
    print("\n  Délai entre les scans (en secondes)")
    print("   - 0 = rapide mais peut être détecté")
    print("   - 0.1 = recommandé pour un scan discret")
    print("   - Appuyez sur Entrée pour la valeur par défaut (0.1)")
    
    while True:
        reponse = input("\n Délai (secondes) : ").strip()
        
        if reponse == "":
            return 0.1
        
        try:
            delai = float(reponse)
            if delai >= 0:
                return delai
            else:
                print(" Le délai doit être positif ou nul")
        except ValueError:
            print(" Entrez un nombre valide (ex: 0.1, 0.5, 1)")

def main():
    """
    Fonction principale qui orchestre tout le programme
    """
    try:
        # Affiche la bannière
        afficher_banniere()
        
        print("  SCANNER DE PORTS TCP")
        print("   Cet outil permet d'identifier les ports ouverts sur une machine")
        print()
        
        # Demande les paramètres à l'utilisateur
        ip = demander_ip()
        port_debut, port_fin = demander_plage_ports()
        delai = demander_delai()
        
        # Confirmation avant de lancer le scan
        print("\n" + "=" * 50)
        print(" RÉCAPITULATIF DU SCAN")
        print("=" * 50)
        print(f"   Cible : {ip}")
        print(f"   Plage : {port_debut} - {port_fin}")
        print(f"   Délai : {delai} secondes")
        print("=" * 50)
        
        confirmation = input("\n Lancer le scan ? (o/N) : ").strip().lower()
        
        if confirmation != 'o':
            print(" Scan annulé.")
            return
        
        # Lance le scan
        debut = time.time()
        ports_ouverts = scanner_plage_ports(ip, port_debut, port_fin, delai)
        duree = time.time() - debut
        
        # Affiche les résultats
        afficher_resultats(ip, ports_ouverts)
        print(f"  Temps d'exécution : {duree:.2f} secondes")
        
    except KeyboardInterrupt:
        print("\n\n  Scan interrompu par l'utilisateur (Ctrl+C)")
        print("   Au revoir !")
        sys.exit(0)
    except Exception as e:
        print(f"\n Une erreur inattendue s'est produite : {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()