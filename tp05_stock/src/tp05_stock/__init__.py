BOUTIQUE = "ALIMENTATION AL BARAKA"
SEUIL_COMMANDE = 5
LARGEUR = 63
type Article = tuple[str, int, int]
def montant(valeur: int) -> str:
    """Renvoie la valeur reçue sous forme de chaîne, avec des espaces comme séparateurs de milliers.""" 
    return f"{valeur:,}".replace(",", " ")
def saisir_entier_positif(message: str) -> int:
    """Demande à l'utilisateur de saisir un entier positif et le renvoie."""
    while True:
        try:
            valeur = int(input(message))
        except ValueError:
            print("Erreur : veuillez saisir un nombre entier.")
            continue
        if valeur > 0:
            return valeur
        print("Erreur : la valeur saisie doit être positive.")
def saisir_nom(message: str) -> str:
    """Demande un nom d'article non vide et le renvoie."""
    while True:
        nom = input(message).strip()
        if nom:
            return nom
        print("Erreur : le nom ne peut pas être vide.")
def afficher_entete() -> None:
    """Affiche le bandeau d'accueil de l'application."""
    print("=" * LARGEUR)
    print(f"{BOUTIQUE:^{LARGEUR}}")
    print(f"{'Gestion du stock':^{LARGEUR}}")
    print("=" * LARGEUR)
def creer_stock_initial() -> list[Article]:
    """Renvoie le stock de départ : sept articles, dont deux sous le seuil de 5."""
    return [
        ("Riz 25 kg", 12500, 14),
        ("Huile 5 L", 6500, 3),
        ("Sucre 1 kg", 700, 40),
        ("Farine 1 kg", 600, 25),
        ("Pâtes 500 g", 450, 60),
        ("Lait en poudre", 2500, 2),
        ("Concentré de tomate", 300, 48),
    ]
def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock en colonnes alignées, avec la valeur de chaque ligne."""
    print()
    print("Montants en FCFA")
    print(f"{'N°':<4}{'Article':<20}{'Prix unitaire':>15}{'Quantité':>10}{'Valeur':>14}")
    print("-" * LARGEUR)
    for numero, (nom, prix, quantite) in enumerate(stock, start=1):
        valeur = prix * quantite
        print(f"{numero:<4}{nom:<20}{montant(prix):>15}{quantite:>10}{montant(valeur):>14}")
    print("-" * LARGEUR)
    print(f"{'Valeur totale du stock :':<49}{montant(valeur_totale(stock)):>14}")
def extraire_valeur(article: Article) -> int:
    """Renvoie la valeur d'un article : prix unitaire multiplié par quantité."""
    _, prix, quantite = article
    return prix * quantite
def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la valeur de tout le stock."""
    total = 0
    for article in stock:
        total += extraire_valeur(article)
    return total
def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est inférieure au seuil."""
    a_commander: list[str] = []
    for nom, _, quantite in stock:
        if quantite < seuil:
            a_commander.append(nom)
    return a_commander
def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une nouvelle liste triée de la plus grande valeur à la plus petite.

    Le stock reçu n'est pas modifié.
    """
    return sorted(stock, key=extraire_valeur, reverse=True)
def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position (à partir de 0) de l'article portant ce nom, ou None.

    La recherche ne tient pas compte des majuscules ni des espaces autour du nom.
    """
    recherche = nom.strip().lower()
    for position, (nom_article, _, _) in enumerate(stock):
        if nom_article.lower() == recherche:
            return position
    return None
def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute un article à la liste reçue, sauf si un article du même nom existe déjà.

    Cette fonction MODIFIE le stock reçu (sur place) et renvoie None.
    """
    nom, _, _ = article
    if chercher(stock, nom) is None:
        stock.append(article)
def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Diminue la quantité en stock de l'article et renvoie True.

    Renvoie False, sans rien modifier, si l'article est inconnu ou si la
    quantité en stock est insuffisante.

    Cette fonction MODIFIE le stock reçu (sur place) : le tuple de l'article est
    remplacé par un nouveau tuple portant la quantité mise à jour.
    """
    position = chercher(stock, nom)
    if position is None:
        return False
    nom_article, prix, quantite_en_stock = stock[position]
    if quantite > quantite_en_stock:
        return False
    stock[position] = (nom_article, prix, quantite_en_stock - quantite)
    return True
def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    stock = creer_stock_initial()
    afficher_entete()
    while True:
        print()
        print("1. Afficher le stock")
        print("2. Afficher le stock trié par valeur")
        print("3. Lister les articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()
        match choix:
            case "1":
                afficher_stock(stock)
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                a_commander = articles_a_commander(stock, SEUIL_COMMANDE)
                if a_commander:
                    print(f"Articles dont la quantité est inférieure à {SEUIL_COMMANDE} :")
                    for nom in a_commander:
                        print(f"  - {nom}")
                else:
                    print("Aucun article à commander.")
            case "4":
                nom = saisir_nom("Article vendu : ")
                quantite = saisir_entier_positif("Quantité vendue : ")
                if vendre(stock, nom, quantite):
                    print("Vente enregistrée.")
                else:
                    print("Vente impossible : article inconnu ou quantité insuffisante.")
            case "5":
                nom = saisir_nom("Nom du nouvel article : ")
                prix = saisir_entier_positif("Prix unitaire en FCFA : ")
                quantite = saisir_entier_positif("Quantité en stock : ")
                taille_avant = len(stock)
                ajouter_article(stock, (nom, prix, quantite))
                if len(stock) > taille_avant:
                    print("Article ajouté.")
                else:
                    print("Cet article existe déjà : ajout refusé.")
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide : tapez 1, 2, 3, 4, 5 ou 0.")
if __name__ == "__main__":
    main()