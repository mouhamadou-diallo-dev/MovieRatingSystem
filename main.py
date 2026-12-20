from database import get_connection

#La fonction permettant d'afficher les films
def afficher_films():
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        requete = """
            SELECT
                f.id_film,
                f.titre,
                f.annee_sortie,
                LISTAGG(g.libelle_genre, ', ')
                    WITHIN GROUP (ORDER BY g.libelle_genre) AS genres
            FROM film f
            LEFT JOIN appartient a ON f.id_film = a.id_film
            LEFT JOIN genre g ON a.id_genre = g.id_genre
            GROUP BY f.id_film, f.titre, f.annee_sortie
            ORDER BY f.id_film
        """

        cursor.execute(requete)
        films = cursor.fetchall()

        if not films:
            print("\nAucun film disponible.")
            return

        print("\n========== LISTE DES FILMS ==========")

        for film in films:
            id_film, titre, annee, genres = film

            print(f"\nID       : {id_film}")
            print(f"Titre    : {titre}")
            print(f"Année    : {annee}")
            print(f"Genres   : {genres or 'Non renseigné'}")
            print("-------------------------------------")

    except Exception as e:
        print("Erreur lors de l'affichage des films :", e)

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


#la fonction permettant de rechercher un film
def rechercher_film():
    conn = None
    cursor = None

    try:
        mot_cle = input("\nEntrez le titre ou un mot-clé : ").strip()

        if not mot_cle:
            print("La recherche ne peut pas être vide.")
            return

        conn = get_connection()
        cursor = conn.cursor()

        requete = """
            SELECT id_film, titre, annee_sortie
            FROM film
            WHERE LOWER(titre) LIKE LOWER(:mot_cle)
            ORDER BY titre
        """

        cursor.execute(requete, {
            "mot_cle": f"%{mot_cle}%"
        })

        films = cursor.fetchall()

        if not films:
            print("\nAucun film trouvé.")
            return

        print("\n========== RÉSULTATS DE RECHERCHE ==========")

        for film in films:
            id_film, titre, annee = film

            print(f"\nID      : {id_film}")
            print(f"Titre   : {titre}")
            print(f"Année   : {annee}")
            print("--------------------------------------------")

    except Exception as e:
        print("Erreur lors de la recherche :", e)

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


#La fonction permettant d'ajouter un film
def ajouter_film():
    conn = None
    cursor = None

    try:
        # Saisie des informations du film
        titre = input("\nTitre du film : ").strip()
        if not titre:
            print("Le titre ne peut pas être vide.")
            return

        annee = input("Année de sortie : ").strip()
        if not annee.isdigit() or len(annee) != 4:
            print("Veuillez saisir une année valide (4 chiffres).")
            return

        # Connexion à Oracle
        conn = get_connection()
        cursor = conn.cursor()

        # Afficher les genres disponibles
        cursor.execute("""
            SELECT id_genre, libelle_genre
            FROM genre
            ORDER BY id_genre
        """)

        genres = cursor.fetchall()

        if not genres:
            print("Aucun genre disponible.")
            return

        print("\n========== GENRES DISPONIBLES ==========")
        for id_genre, libelle in genres:
            print(f"{id_genre}. {libelle}")

        # Sélection des genres
        choix_genres = input(
            "\nSaisissez les ID des genres (séparés par des virgules) : "
        ).strip()

        if not choix_genres:
            print("Vous devez sélectionner au moins un genre.")
            return

        try:
            ids_genres = list(dict.fromkeys(
                int(x.strip()) for x in choix_genres.split(",")
            ))
        except ValueError:
            print("Sélection invalide. Utilisez des identifiants numériques.")
            return

        genres_disponibles = {g[0] for g in genres}

        if not set(ids_genres).issubset(genres_disponibles):
            print("Un ou plusieurs genres n'existent pas.")
            return

        # Générer un nouvel ID pour le film
        cursor.execute("SELECT SEQ_FILM.NEXTVAL FROM DUAL")
        id_film = cursor.fetchone()[0]

        # Insérer le film
        cursor.execute("""
            INSERT INTO film (id_film, titre, annee_sortie)
            VALUES (:id_film, :titre, :annee)
        """, {
            "id_film": id_film,
            "titre": titre,
            "annee": int(annee)
        })

        # Associer le film à ses genres
        for id_genre in ids_genres:
            cursor.execute("""
                INSERT INTO appartient (id_film, id_genre)
                VALUES (:id_film, :id_genre)
            """, {
                "id_film": id_film,
                "id_genre": id_genre
            })

        # Valider les modifications
        conn.commit()

        print("\nFilm ajouté avec succès !")
        print("Identifiant :", id_film)

    except Exception as e:
        if conn:
            conn.rollback()
        print("Erreur lors de l'ajout du film :", e)

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


#La fonction permettant de noter un film
def noter_film():
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        # Afficher les utilisateurs disponibles
        cursor.execute("""
            SELECT id_utilisateur, nom_utilisateur
            FROM utilisateur
            ORDER BY id_utilisateur
        """)

        utilisateurs = cursor.fetchall()

        if not utilisateurs:
            print("Aucun utilisateur disponible.")
            return

        print("\n========== UTILISATEURS ==========")
        for id_utilisateur, nom in utilisateurs:
            print(f"{id_utilisateur}. {nom}")

        try:
            id_utilisateur = int(input("\nChoisissez votre ID utilisateur : "))
        except ValueError:
            print("Identifiant invalide.")
            return

        if id_utilisateur not in [u[0] for u in utilisateurs]:
            print("Cet utilisateur n'existe pas.")
            return

        # Afficher les films disponibles
        cursor.execute("""
            SELECT id_film, titre
            FROM film
            ORDER BY titre
        """)

        films = cursor.fetchall()

        if not films:
            print("Aucun film disponible.")
            return

        print("\n========== FILMS DISPONIBLES ==========")
        for id_film, titre in films:
            print(f"{id_film}. {titre}")

        try:
            id_film = int(input("\nChoisissez l'ID du film : "))
        except ValueError:
            print("Identifiant invalide.")
            return

        if id_film not in [f[0] for f in films]:
            print("Ce film n'existe pas.")
            return

        # Saisir la note
        try:
            valeur_note = int(input("Donnez une note entre 1 et 5 : "))
        except ValueError:
            print("La note doit être un nombre entier.")
            return

        if valeur_note < 1 or valeur_note > 5:
            print("La note doit être comprise entre 1 et 5.")
            return

        # Saisir un commentaire facultatif
        commentaire = input("Votre commentaire (facultatif) : ").strip()
        if not commentaire:
            commentaire = None

        # Générer un nouvel identifiant pour la note
        cursor.execute("SELECT SEQ_NOTE.NEXTVAL FROM DUAL")
        id_note = cursor.fetchone()[0]

        # Insérer la note dans la base de données
        cursor.execute("""
            INSERT INTO note (
                id_note,
                valeur_note,
                commentaire,
                date_publication,
                id_film,
                id_utilisateur
            )
            VALUES (
                :id_note,
                :valeur_note,
                :commentaire,
                SYSDATE,
                :id_film,
                :id_utilisateur
            )
        """, {
            "id_note": id_note,
            "valeur_note": valeur_note,
            "commentaire": commentaire,
            "id_film": id_film,
            "id_utilisateur": id_utilisateur
        })

        conn.commit()

        print("\nVotre note a été enregistrée avec succès !")

    except Exception as e:
        if conn:
            conn.rollback()
        print("Erreur lors de l'enregistrement de la note :", e)

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


#La fonction permettant d'afficher les films les mieux notés
def afficher_meilleurs_films():
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        requete = """
            SELECT
                f.id_film,
                f.titre,
                f.annee_sortie,
                ROUND(AVG(n.valeur_note), 2) AS moyenne,
                COUNT(n.id_note) AS nombre_notes
            FROM film f
            JOIN note n ON f.id_film = n.id_film
            GROUP BY f.id_film, f.titre, f.annee_sortie
            ORDER BY moyenne DESC
        """

        cursor.execute(requete)
        films = cursor.fetchall()

        if not films:
            print("\nAucun film n'a encore reçu de note.")
            return

        print("\n========== FILMS LES MIEUX NOTÉS ==========")

        for film in films:
            id_film, titre, annee, moyenne, nombre_notes = film

            print(f"\nID             : {id_film}")
            print(f"Titre          : {titre}")
            print(f"Année          : {annee}")
            print(f"Moyenne        : {moyenne}/5")
            print(f"Nombre de notes: {nombre_notes}")
            print("-------------------------------------------")

    except Exception as e:
        print("Erreur lors de l'affichage des meilleurs films :", e)

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


#La fonction d'affichage
def afficher_menu():
    print("\n========== MOVIE RATING SYSTEM ==========")
    print("1. Afficher tous les films")
    print("2. Rechercher un film")
    print("3. Ajouter un film")
    print("4. Noter un film")
    print("5. Afficher les films les mieux notés")
    print("0. Quitter")
    print("=========================================")

#La fonction principale main
def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ")

        if choix == "1":
            afficher_films()
        elif choix == "2":
            rechercher_film()
        elif choix == "3":
            ajouter_film()
        elif choix == "4":
            noter_film()
        elif choix == "5":
            afficher_meilleurs_films()
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide. Réessayez.")


if __name__ == "__main__":
    main()