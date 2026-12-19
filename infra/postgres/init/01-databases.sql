-- Только для dev: по базе и пользователю на каждый сервис и Keycloak.
-- Пароли совпадают с .env.example. На проде базы создаются на внешнем Postgres вручную.
CREATE USER admin WITH PASSWORD 'admin';
CREATE DATABASE admin OWNER admin;

CREATE USER home WITH PASSWORD 'home';
CREATE DATABASE home OWNER home;

CREATE USER office WITH PASSWORD 'office';
CREATE DATABASE office OWNER office;

CREATE USER chat WITH PASSWORD 'chat';
CREATE DATABASE chat OWNER chat;

CREATE USER portal WITH PASSWORD 'portal';
CREATE DATABASE portal OWNER portal;

CREATE USER keycloak WITH PASSWORD 'keycloak';
CREATE DATABASE keycloak OWNER keycloak;
