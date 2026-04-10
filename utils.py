# utils.py - Fonctions utilitaires pour le scanner de ports
import re
import sys

def valider_ip(ip):
    """
    Vérifie si l'adresse IP est valide (format IPv4)
    Retourne True si valide, False sinon
    """
    # Pattern regex pour une IP valide (0.0.0.0 à 255.255.255.255)
    pattern = r'^((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$'
    
    if re.match(pattern, ip):
        return True
    return False

def valider_plage_ports(plage):
    """
    Vérifie si la plage de ports est valide (ex: "20-100" ou "80" pour un seul port)
    Retourne (port_debut, port_fin) si valide, None sinon
    """
    try:
        if '-' in plage:
            debut, fin = plage.split('-')
            debut = int(debut)
            fin = int(fin)
            if 1 <= debut <= 65535 and 1 <= fin <= 65535 and debut <= fin:
                return (debut, fin)
        else:
            port = int(plage)
            if 1 <= port <= 65535:
                return (port, port)
    except ValueError:
        pass
    return None

def afficher_banniere():
    """
    Affiche une bannière pour l'outil
    """
    print("=" * 50)
    print("PORT SCANNER - Outil d'analyse réseau")
    print("=" * 50)
    print("Attention : N'utilisez cet outil que sur des")
    print("   machines et réseaux dont vous avez l'autorisation.")
    print("=" * 50)
    print()