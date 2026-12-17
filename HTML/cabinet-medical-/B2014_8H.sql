-- phpMyAdmin SQL Dump
-- version 2.9.1.1
-- http://www.phpmyadmin.net
-- 
-- Serveur: localhost
-- Généré le : Dimanche 21 Mai 2023 à 11:51
-- Version du serveur: 5.0.27
-- Version de PHP: 5.2.0
-- 
-- Base de données: `BD2014_8H`
-- 

-- --------------------------------------------------------

-- 
-- Structure de la table `consultation`
-- 

CREATE TABLE `consultation` (
  `MAT` varchar(4) NOT NULL,
  `DATECONS` date NOT NULL,
  `DATERDV` date NOT NULL,
  `DETAILCONS` varchar(50) NOT NULL,
  PRIMARY KEY  (`MAT`,`DATECONS`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- 
-- Contenu de la table `consultation`
-- 


-- --------------------------------------------------------

-- 
-- Structure de la table `patient`
-- 

CREATE TABLE `patient` (
  `MAT` varchar(4) NOT NULL,
  `NOM` varchar(20) NOT NULL,
  `PRENOM` varchar(20) NOT NULL
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

-- 
-- Contenu de la table `patient`
-- 

