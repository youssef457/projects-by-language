-- phpMyAdmin SQL Dump
-- Base de données : `bd123456` (Gestion des Pilotes & Vols)

CREATE TABLE IF NOT EXISTS `pilote` (
  `MATRICULE` varchar(4) NOT NULL,
  `NOM` varchar(30) NOT NULL,
  `PRENOM` varchar(30) NOT NULL,
  `GENRE` char(1) NOT NULL,
  `EMAIL` varchar(50) NOT NULL,
  PRIMARY KEY (`MATRICULE`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

INSERT INTO `pilote` (`MATRICULE`, `NOM`, `PRENOM`, `GENRE`, `EMAIL`) VALUES
('BL68', 'Bellili', 'Lamine', 'M', 'lamine.bellili@airline.tn'),
('CN70', 'Chawachi', 'Noura', 'F', 'noura.chawachi@airline.tn'),
('KY75', 'Kefi', 'Youssra', 'F', 'youssra.kefi@airline.tn');

CREATE TABLE IF NOT EXISTS `vol` (
  `NUMVOL` int(11) NOT NULL AUTO_INCREMENT,
  `MATRICULE` varchar(4) NOT NULL,
  `DATEVOL` date NOT NULL,
  `DUREE` int(11) NOT NULL,
  PRIMARY KEY (`NUMVOL`),
  KEY `MATRICULE` (`MATRICULE`),
  CONSTRAINT `vol_ibfk_1` FOREIGN KEY (`MATRICULE`) REFERENCES `pilote` (`MATRICULE`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8;
