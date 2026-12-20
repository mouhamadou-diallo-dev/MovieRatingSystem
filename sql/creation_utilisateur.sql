
-- ==========================================
-- 01_creation_utilisateur.sql
-- Creation de l'utilisateur MOVIE_APP
-- ==========================================

ALTER SESSION SET CONTAINER = FREEPDB1;

CREATE USER MOVIE_APP IDENTIFIED BY "CHOISIR_UN_MOT_DE_PASSE";

GRANT RESOURCE, CONNECT TO MOVIE_APP;

ALTER USER MOVIE_APP QUOTA UNLIMITED ON USERS;
