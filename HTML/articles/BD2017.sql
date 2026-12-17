-- phpMyAdmin SQL Dump
-- version 2.9.1.1
-- http://www.phpmyadmin.net
-- 
-- Serveur: localhost
-- Généré le : Mardi 16 Mai 2023 à 21:31
-- Version du serveur: 5.0.27
-- Version de PHP: 5.2.0
-- 
-- Base de données: `BD2017`
-- 

-- --------------------------------------------------------

-- 
-- Structure de la table `article`
-- 

CREATE TABLE `article` (
  `CODE` int(2) NOT NULL,
  `LIBELLE` varchar(30) NOT NULL,
  `PRIXBASE` int(4) NOT NULL,
  PRIMARY KEY  (`CODE`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- 
-- Contenu de la table `article`
-- 


-- --------------------------------------------------------

-- 
-- Structure de la table `client`
-- 

CREATE TABLE `client` (
  `CIN` varchar(8) NOT NULL,
  `NOM` varchar(30) NOT NULL,
  `PRENOM` varchar(30) NOT NULL,
  `TEL` varchar(8) NOT NULL,
  PRIMARY KEY  (`CIN`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- 
-- Contenu de la table `client`
-- 


-- --------------------------------------------------------

-- 
-- Structure de la table `offre`
-- 

CREATE TABLE `offre` (
  `CIN` varchar(8) NOT NULL,
  `CODE` int(2) NOT NULL,
  `PRIXPROPOSE` int(4) NOT NULL
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- 
-- Contenu de la table `offre`
-- 

