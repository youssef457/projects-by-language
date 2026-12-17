-- phpMyAdmin SQL Dump
-- version 3.3.9
-- http://www.phpmyadmin.net
--
-- Serveur: 127.0.0.1
-- Généré le : Mer 14 Février 2024 à 15:05
-- Version du serveur: 5.1.54
-- Version de PHP: 5.3.5

SET SQL_MODE="NO_AUTO_VALUE_ON_ZERO";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Base de données: `sw<youssef mtiri>`
--

-- --------------------------------------------------------

--
-- Structure de la table `client`
--

CREATE TABLE IF NOT EXISTS `client` (
  `tel` varchar(8) NOT NULL,
  `nom` varchar(25) NOT NULL,
  `prenom` varchar(25) NOT NULL,
  `adresse` varchar(100) NOT NULL,
  `motdepass` varchar(6) NOT NULL,
  PRIMARY KEY (`tel`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

--
-- Contenu de la table `client`
--


-- --------------------------------------------------------

--
-- Structure de la table `commande`
--

CREATE TABLE IF NOT EXISTS `commande` (
  `IDPIZZA` varchar(3) NOT NULL,
  `TEL` varchar(8) NOT NULL,
  `DATECMD` datetime NOT NULL,
  `QTECMD` int(4) NOT NULL,
  PRIMARY KEY (`IDPIZZA`,`TEL`,`DATECMD`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

--
-- Contenu de la table `commande`
--


-- --------------------------------------------------------

--
-- Structure de la table `pizza`
--

CREATE TABLE IF NOT EXISTS `pizza` (
  `idpizza` varchar(3) NOT NULL,
  `nompizza` varchar(30) NOT NULL,
  `details` varchar(200) NOT NULL,
  `prix` decimal(6,0) NOT NULL,
  PRIMARY KEY (`idpizza`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

--
-- Contenu de la table `pizza`
--

INSERT INTO `pizza` (`idpizza`, `nompizza`, `details`, `prix`) VALUES
('Fmr', 'Fruits de mer', 'Tomate, Mozzarella, Fruits de mer', 16),
('Mgh', 'Margherita', 'Tomate, Mozzarella, Basilic', 8),
('Nap', 'Napolitaine', 'Tomate, Mozzarella, Thon, Anchois', 12),
('Nep', 'Neptune', 'Tomate, Mozzarella, Thon', 11),
('Roy', 'Royale', 'Tomate, Mozzarella, Jambon, Champignon', 15);
