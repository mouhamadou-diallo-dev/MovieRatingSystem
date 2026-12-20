
-- ==========================================
-- 02_creation_base.sql
-- Creation et initialisation de la base
-- ==========================================


-- 1. CREATION DES TABLES

CREATE TABLE FILM (
    id_film NUMBER PRIMARY KEY,
    titre VARCHAR2(150) NOT NULL,
    annee_sortie NUMBER(4)
);

CREATE TABLE GENRE (
    id_genre NUMBER PRIMARY KEY,
    libelle_genre VARCHAR2(50) NOT NULL
);

CREATE TABLE UTILISATEUR (
    id_utilisateur NUMBER PRIMARY KEY,
    nom_utilisateur VARCHAR2(150) NOT NULL,
    email VARCHAR2(150) UNIQUE
);

CREATE TABLE APPARTIENT (
    id_film NUMBER,
    id_genre NUMBER,
    PRIMARY KEY (id_film, id_genre),
    FOREIGN KEY (id_film) REFERENCES FILM(id_film),
    FOREIGN KEY (id_genre) REFERENCES GENRE(id_genre)
);

CREATE TABLE NOTE (
    id_note NUMBER PRIMARY KEY,
    valeur_note NUMBER(1) CHECK (valeur_note BETWEEN 1 AND 5),
    commentaire VARCHAR2(500),
    date_publication DATE DEFAULT SYSDATE,
    id_film NUMBER NOT NULL,
    id_utilisateur NUMBER NOT NULL,
    FOREIGN KEY (id_film) REFERENCES FILM(id_film),
    FOREIGN KEY (id_utilisateur) REFERENCES UTILISATEUR(id_utilisateur)
);


-- 2. INSERTION DES FILMS

INSERT INTO FILM VALUES(1, 'Titanic', 1997);
INSERT INTO FILM VALUES(2, 'Parasite', 2019);
INSERT INTO FILM VALUES(3, 'Divergent', 2022);
INSERT INTO FILM VALUES(4, 'The Dark Knight', 2022);
INSERT INTO FILM VALUES(5, 'Interstellar', 2014);
INSERT INTO FILM VALUES(6, 'Inception', 2010);


-- 3. INSERTION DES GENRES

INSERT INTO GENRE VALUES(1, 'Science-fiction');
INSERT INTO GENRE VALUES(2, 'Romance');
INSERT INTO GENRE VALUES(3, 'Action');
INSERT INTO GENRE VALUES(4, 'Drame');
INSERT INTO GENRE VALUES(5, 'Thriller');


-- 4. INSERTION DES UTILISATEURS

INSERT INTO UTILISATEUR VALUES(1, 'alice', 'alice@gmail.com');
INSERT INTO UTILISATEUR VALUES(2, 'bob', 'bob@gmail.com');
INSERT INTO UTILISATEUR VALUES(3, 'Mohamed', 'mohamed@gmail.com');
INSERT INTO UTILISATEUR VALUES(4, 'Sara', 'sara@gmail.com');
INSERT INTO UTILISATEUR VALUES(5, 'Kaba', 'kaba@gmail.com');


-- 5. ASSOCIATION DES FILMS ET DES GENRES

INSERT INTO APPARTIENT VALUES(1,1);
INSERT INTO APPARTIENT VALUES(1,3);
INSERT INTO APPARTIENT VALUES(2,2);
INSERT INTO APPARTIENT VALUES(2,4);
INSERT INTO APPARTIENT VALUES(3,1);
INSERT INTO APPARTIENT VALUES(3,4);
INSERT INTO APPARTIENT VALUES(4,3);
INSERT INTO APPARTIENT VALUES(4,5);
INSERT INTO APPARTIENT VALUES(5,1);
INSERT INTO APPARTIENT VALUES(5,3);


-- 6. INSERTION DES NOTES INITIALES

INSERT INTO NOTE(id_note, valeur_note, commentaire, id_film, id_utilisateur)
VALUES (1, 5, 'Excellent film', 1, 1);

INSERT INTO NOTE(id_note, valeur_note, commentaire, id_film, id_utilisateur)
VALUES (2, 5, 'Très intéressant', 1, 2);

INSERT INTO NOTE(id_note, valeur_note, commentaire, id_film, id_utilisateur)
VALUES (3, 5, 'Un chef-d''oeuvre', 1, 3);

INSERT INTO NOTE(id_note, valeur_note, commentaire, id_film, id_utilisateur)
VALUES (4, 4, 'Très émouvant', 2, 1);

INSERT INTO NOTE(id_note, valeur_note, commentaire, id_film, id_utilisateur)
VALUES (5, 5, 'Magnifique', 2, 2);

INSERT INTO NOTE(id_note, valeur_note, commentaire, id_film, id_utilisateur)
VALUES (6, 5, 'Incroyable scénario', 3, 1);

INSERT INTO NOTE(id_note, valeur_note, commentaire, id_film, id_utilisateur)
VALUES (7, 5, 'Excellent', 3, 3);

INSERT INTO NOTE(id_note, valeur_note, commentaire, id_film, id_utilisateur)
VALUES (8, 4, 'Très bon film', 4, 2);

INSERT INTO NOTE(id_note, valeur_note, commentaire, id_film, id_utilisateur)
VALUES (9, 5, 'Impressionnant', 4, 4);

INSERT INTO NOTE(id_note, valeur_note, commentaire, id_film, id_utilisateur)
VALUES (10, 3, 'Pas mal', 5, 1);

INSERT INTO NOTE(id_note, valeur_note, commentaire, id_film, id_utilisateur)
VALUES (11, 1, 'Pas du tout bon', 6, 4);

INSERT INTO NOTE(id_note, valeur_note, commentaire, id_film, id_utilisateur)
VALUES (13, 5, 'Excellent film', 1, 2);


-- 7. VALIDATION DES INSERTIONS

COMMIT;


-- 8. CREATION DES SEQUENCES

CREATE SEQUENCE SEQ_FILM
START WITH 7
INCREMENT BY 1;

CREATE SEQUENCE SEQ_GENRE
START WITH 6
INCREMENT BY 1;

CREATE SEQUENCE SEQ_UTILISATEUR
START WITH 6
INCREMENT BY 1;

CREATE SEQUENCE SEQ_NOTE
START WITH 14
INCREMENT BY 1;
