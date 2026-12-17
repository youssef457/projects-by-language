-- phpMyAdmin SQL Dump
-- Base de données : `bd123456`

CREATE TABLE IF NOT EXISTS `client` (
  `ncin` varchar(8) NOT NULL,
  `nom` varchar(30) NOT NULL,
  `prenom` varchar(30) NOT NULL,
  `tel` varchar(8) NOT NULL,
  PRIMARY KEY (`ncin`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

INSERT INTO `client` (`ncin`, `nom`, `prenom`, `tel`) VALUES
('01111111', 'Ben Ali', 'Sami', '22111111'),
('12222222', 'Trabelsi', 'Amel', '55222222');

CREATE TABLE IF NOT EXISTS `equipement` (
  `ref` varchar(10) NOT NULL,
  `libelle` varchar(50) NOT NULL,
  `prixheure` int(11) NOT NULL,
  `disponible` char(1) NOT NULL DEFAULT 'D',
  PRIMARY KEY (`ref`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

INSERT INTO `equipement` (`ref`, `libelle`, `prixheure`, `disponible`) VALUES
('JS01', 'jet ski', 60, 'D'),
('PA01', 'parachute', 80, 'D'),
('PI01', 'pedalo individuel', 25, 'D'),
('PD01', 'pedalo double', 40, 'D');

CREATE TABLE IF NOT EXISTS `location` (
  `ncin` varchar(8) NOT NULL,
  `refequipement` varchar(10) NOT NULL,
  `dateloc` datetime NOT NULL,
  `dateret` datetime NOT NULL,
  `montant` int(11) NOT NULL,
  PRIMARY KEY (`ncin`,`refequipement`,`dateloc`),
  KEY `refequipement` (`refequipement`),
  CONSTRAINT `location_ibfk_1` FOREIGN KEY (`ncin`) REFERENCES `client` (`ncin`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `location_ibfk_2` FOREIGN KEY (`refequipement`) REFERENCES `equipement` (`ref`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8;
