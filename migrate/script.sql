CREATE DATABASE IF NOT EXISTS INVENTARIO;
USE INVENTARIO;

CREATE TABLE tb_usuario (
    Login VARCHAR(20) NOT NULL PRIMARY KEY,
    Senha VARCHAR(255) NOT NULL 
);

CREATE TABLE tb_equipamento (
    numero_serie VARCHAR(50) NOT NULL,
    Login VARCHAR(20) NOT NULL,
    nome_equipamento VARCHAR(100) NOT NULL,
    categoria VARCHAR(100),
    data_aquisicao DATE,
    PRIMARY KEY (numero_serie, Login),
    FOREIGN KEY (Login) REFERENCES tb_usuario (Login)
);

CREATE TABLE tb_alocacao (
    numero_serie VARCHAR(50) NOT NULL,
    Login VARCHAR(20) NOT NULL,
    alocado_para VARCHAR(50) NOT NULL,
    status VARCHAR(50) NOT NULL,
    PRIMARY KEY (numero_serie, Login),
    FOREIGN KEY (numero_serie, Login) REFERENCES tb_equipamento (numero_serie, Login)
);
