
-- ==========================================
-- 03_tests.sql
-- Tests et verification de la base
-- ==========================================


-- TEST 1 : AFFICHER LES FILMS AVEC LEURS GENRES

SELECT
    f.id_film,
    f.titre,
    f.annee_sortie,
    LISTAGG(g.libelle_genre, ', ')
        WITHIN GROUP (ORDER BY g.libelle_genre) AS genres
FROM FILM f
JOIN APPARTIENT a ON f.id_film = a.id_film
JOIN GENRE g ON a.id_genre = g.id_genre
GROUP BY
    f.id_film,
    f.titre,
    f.annee_sortie
ORDER BY f.id_film;


-- TEST 2 : RECHERCHER UN FILM CONTENANT "STAR"

SELECT id_film, titre, annee_sortie
FROM FILM
WHERE LOWER(titre) LIKE LOWER('%star%');


-- TEST 3 : CALCULER LES NOTES MOYENNES DES FILMS

SELECT
    f.id_film,
    f.titre,
    ROUND(AVG(n.valeur_note), 2) AS moyenne
FROM film f
JOIN note n ON f.id_film = n.id_film
GROUP BY f.id_film, f.titre
ORDER BY moyenne DESC;


-- TEST : CALCULER LES NOTES MOYENNES
-- ET ETABLIR LE CLASSEMENT DES FILMS

SELECT
    RANK() OVER (ORDER BY moyenne DESC) AS classement,
    id_film,
    titre,
    moyenne
FROM (
    SELECT
        f.id_film,
        f.titre,
        ROUND(AVG(n.valeur_note), 2) AS moyenne
    FROM film f
    JOIN note n ON f.id_film = n.id_film
    GROUP BY f.id_film, f.titre
);


-- VERIFICATION DE LA STRUCTURE DES TABLES

DESC FILM;
DESC GENRE;
DESC UTILISATEUR;
DESC NOTE;


-- VERIFICATION DES PROCHAINS IDENTIFIANTS

SELECT NVL(MAX(id_film), 0) + 1 AS prochain_id
FROM FILM;

SELECT NVL(MAX(id_genre), 0) + 1 AS prochain_id
FROM GENRE;

SELECT NVL(MAX(id_utilisateur), 0) + 1 AS prochain_id
FROM UTILISATEUR;

SELECT NVL(MAX(id_note), 0) + 1 AS prochain_id
FROM NOTE;


-- VERIFICATION DES TABLES CREEES

SELECT table_name
FROM user_tables
ORDER BY table_name;


