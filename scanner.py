# scanner.py - Logique de scan des ports
import socket
import time

def scanner_port(ip, port, timeout=1):
    """
    Teste si un port spécifique est ouvert sur une IP donnée
    Retourne True si ouvert, False sinon
    """
    try:
        # Crée un socket TCP
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        
        # Essaye de se connecter
        resultat = sock.connect_ex((ip, port))
        
        # Ferme le socket
        sock.close()
        
        # connect_ex retourne 0 si la connexion réussit
        return resultat == 0
        
    except socket.gaierror:
        print(f" Erreur: Adresse IP invalide ou impossible à résoudre")
        return False
    except socket.error:
        return False

def scanner_plage_ports(ip, port_debut, port_fin, delai=0.1):
    """
    Scanne une plage de ports sur une IP donnée
    Retourne la liste des ports ouverts
    """
    ports_ouverts = []
    total_ports = port_fin - port_debut + 1
    compteur = 0
    
    print(f"\n Scan de {ip} en cours...")
    print(f" Ports à scanner : {port_debut} à {port_fin} ({total_ports} ports)")
    print("-" * 50)
    
    for port in range(port_debut, port_fin + 1):
        compteur += 1
        
        # Affiche la progression
        pourcentage = (compteur / total_ports) * 100
        print(f"Progression: [{pourcentage:.1f}%] Test du port {port}...", end="\r")
        
        if scanner_port(ip, port):
            ports_ouverts.append(port)
            print(f" Port {port} : OUVERT                     ")
        
        # Petit délai pour ne pas surcharger le réseau
        time.sleep(delai)
    
    print("\n" + "-" * 50)
    return ports_ouverts

def afficher_resultats(ip, ports_ouverts):
    """
    Affiche les résultats du scan de manière claire
    """
    print("\n" + "=" * 50)
    print(" RÉSULTATS DU SCAN")
    print("=" * 50)
    print(f" Cible : {ip}")
    print(f" Ports ouverts trouvés : {len(ports_ouverts)}")
    
    if ports_ouverts:
        print("\n🔓 Liste des ports ouverts :")
        print("-" * 30)
        for port in ports_ouverts:
            # Essaie d'identifier le service
            service = identifier_service(port)
            print(f"   Port {port} : {service}")
    else:
        print("\n Aucun port ouvert trouvé dans la plage spécifiée.")
    
    print("=" * 50)

def identifier_service(port):
    """
    Essaie d'identifier le service associé à un port commun
    """
    services_connus = {
        20: "FTP (données)",
        21: "FTP (contrôle)",
        22: "SSH",
        23: "Telnet",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        143: "IMAP",
        443: "HTTPS",
        3306: "MySQL",
        3389: "RDP",
        5432: "PostgreSQL",
        27017: "MongoDB"
    }
    
    return services_connus.get(port, "Service inconnu/service standard")