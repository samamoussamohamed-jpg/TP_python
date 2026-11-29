BOUTIQUE = "ALIMENTATION AL BARAKA"
LARGEUR = 40
SEUIL_GROSSE_VENTE = 3000
JOURS_FIDELITE = ["lundi", "mardi", "mercredi"]
type Vente = tuple[str, str, str, int, int]
def formater_montant(valeur: int) -> str:
    """Renvoie la valeur reçue sous forme de chaîne, avec des espaces comme séparateurs de milliers."""
    return f"{valeur:,}".replace(",", " ")
def creer_ventes() -> list[Vente]:
    """Renvoie les ventes de la semaine : (jour, client, article, quantite, prix_unitaire)."""
    return [
        ("lundi", "Oumarou", "riz", 5, 600),
        ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500),
        ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600),
        ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500),
        ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500),
        ("vendredi", "Mariama", "huile", 1, 1500),
    ]
def montant_vente(vente: Vente) -> int:
    """Renvoie le montant d'une vente : quantité multipliée par prix unitaire."""
    _, _, _, quantite, prix = vente
    return quantite * prix
def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu pour chaque article."""
    totaux: dict[str, int] = {}
    for _, _, article, quantite, prix in ventes:
        totaux[article] = totaux.get(article, 0) + quantite * prix
    return totaux
def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total dépensé par chaque client."""
    totaux: dict[str, int] = {}
    for _, client, _, quantite, prix in ventes:
        totaux[client] = totaux.get(client, 0) + quantite * prix
    return totaux
def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    """Renvoie, pour chaque client, la liste triée et sans doublon des articles achetés."""
    achats: dict[str, set[str]] = {}
    for _, client, article, _, _ in ventes:
        if client not in achats:
            achats[client] = set()
        achats[client].add(article)
    return {client: sorted(articles) for client, articles in achats.items()}
def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    """Renvoie l'ensemble des clients venus ce jour-là."""
    return {client for j, client, _, _, _ in ventes if j == jour}
def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    """Renvoie les clients venus chacun des jours de la liste."""
    clients: set[str] = {client for _, client, _, _, _ in ventes}
    for jour in jours:
        clients = clients & clients_du_jour(ventes, jour)
    return clients
def grosses_ventes(ventes: list[Vente], seuil: int) -> list[Vente]:
    """Renvoie la liste des ventes dont le montant dépasse strictement le seuil."""
    return [vente for vente in ventes if montant_vente(vente) > seuil]
def articles_vendus(ventes: list[Vente]) -> set[str]:
    """Renvoie l'ensemble des articles vendus."""
    return {article for _, _, article, _, _ in ventes}
def prix_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le prix unitaire de chaque article."""
    return {article: prix for _, _, article, _, prix in ventes}
def meilleur_client(ventes: list[Vente]) -> str:
    """Renvoie le nom du client qui a le plus dépensé.

    La liste de ventes ne doit pas être vide.
    """
    depenses = chiffre_par_client(ventes)
    return max(depenses, key=lambda client: depenses[client])
def afficher_entete() -> None:
    """Affiche le bandeau d'accueil du programme."""
    print("=" * LARGEUR)
    print(f"{BOUTIQUE:^{LARGEUR}}")
    print(f"{'Bilan des ventes de la semaine':^{LARGEUR}}")
    print("=" * LARGEUR)
def afficher_chiffre_par_article(ventes: list[Vente]) -> None:
    """Affiche le chiffre d'affaires de chaque article, du plus élevé au plus faible."""
    chiffres = chiffre_par_article(ventes)
    classement = sorted(chiffres.items(), key=lambda couple: couple[1], reverse=True)
    print()
    print("Chiffre d'affaires par article (en FCFA)")
    print("-" * LARGEUR)
    print(f"{'Rang':<6}{'Article':<20}{'Montant':>14}")
    print("-" * LARGEUR)
    for rang, (article, chiffre) in enumerate(classement, start=1):
        print(f"{rang:<6}{article:<20}{formater_montant(chiffre):>14}")
    print("-" * LARGEUR)
    print(f"{'Total':<26}{formater_montant(sum(chiffres.values())):>14}")
def afficher_meilleur_client(ventes: list[Vente]) -> None:
    """Affiche le meilleur client et le montant de ses achats."""
    client = meilleur_client(ventes)
    depense = chiffre_par_client(ventes)[client]
    print()
    print(f"Meilleur client : {client} ({formater_montant(depense)} FCFA d'achats)")
def afficher_articles_par_client(ventes: list[Vente]) -> None:
    """Affiche les articles achetés par chaque client, par ordre alphabétique des clients."""
    print()
    print("Articles achetés par client")
    print("-" * LARGEUR)
    for client, articles in sorted(articles_par_client(ventes).items()):
        print(f"{client:<10}: {', '.join(articles)}")
def afficher_clients_fideles(ventes: list[Vente], jours: list[str]) -> None:
    """Affiche les clients venus chacun des jours de la liste."""
    fideles = clients_fideles(ventes, jours)
    print()
    print(f"Clients venus tous ces jours ({', '.join(jours)}) :")
    if fideles:
        for client in sorted(fideles):
            print(f"  - {client}")
    else:
        print("  Aucun client.")
def main() -> None:
    """Affiche le bilan des ventes de la semaine."""
    ventes = creer_ventes()
    afficher_entete()
    afficher_chiffre_par_article(ventes)
    afficher_meilleur_client(ventes)
    afficher_articles_par_client(ventes)
    afficher_clients_fideles(ventes, JOURS_FIDELITE)
if __name__ == "__main__":
    main()