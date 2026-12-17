-- xampp-lite https://sourceforge.net/projects/xampplite/
--
-- mysqldump-php https://github.com/ifsnop/mysqldump-php
--
-- Host: localhost	Database: bac2013_10h30
-- ------------------------------------------------------
-- Server version 	5.5.5-10.4.8-MariaDB
-- Date: Sun, 05 May 2024 10:09:09 +0200

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `choixoffre`
--

/*!40101 SET @saved_cs_client     = @@character_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `choixoffre` (
  `NcinDemandeur` varchar(8) COLLATE utf8_unicode_ci NOT NULL,
  `RefOffre` int(11) NOT NULL,
  `DateChoix` datetime NOT NULL,
  PRIMARY KEY (`NcinDemandeur`,`RefOffre`),
  KEY `Ncin` (`NcinDemandeur`),
  KEY `Ref` (`RefOffre`),
  CONSTRAINT `choixoffre_ibfk_1` FOREIGN KEY (`NcinDemandeur`) REFERENCES `demandeur` (`Ncin`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `choixoffre_ibfk_2` FOREIGN KEY (`RefOffre`) REFERENCES `offre` (`Ref`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `choixoffre`
--

INSERT INTO `choixoffre` (`NcinDemandeur`, `RefOffre`, `DateChoix`) VALUES ('01555555',2,'2024-05-05 09:02:18');
INSERT INTO `choixoffre` (`NcinDemandeur`, `RefOffre`, `DateChoix`) VALUES ('01666666',4,'2024-05-05 09:02:18');

-- Dumped table `choixoffre` with 2 row(s)
--

--
-- Table structure for table `demandeur`
--

/*!40101 SET @saved_cs_client     = @@character_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `demandeur` (
  `Ncin` varchar(8) COLLATE utf8_unicode_ci NOT NULL,
  `NomPrenom` varchar(40) COLLATE utf8_unicode_ci NOT NULL,
  `Domaine` varchar(40) COLLATE utf8_unicode_ci NOT NULL,
  `Ville` varchar(30) COLLATE utf8_unicode_ci NOT NULL,
  PRIMARY KEY (`Ncin`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `demandeur`
--

INSERT INTO `demandeur` (`Ncin`, `NomPrenom`, `Domaine`, `Ville`) VALUES ('01555555','Youssef Mtiri','Electricien','Kairouan');
INSERT INTO `demandeur` (`Ncin`, `NomPrenom`, `Domaine`, `Ville`) VALUES ('01666666','Youssef Youssef','Mécanicien','Douz');

-- Dumped table `demandeur` with 2 row(s)
--

--
-- Table structure for table `offre`
--

/*!40101 SET @saved_cs_client     = @@character_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `offre` (
  `Ref` int(11) NOT NULL AUTO_INCREMENT,
  `LibelleEntreprise` varchar(50) COLLATE utf8_unicode_ci NOT NULL,
  `DomaineOffre` varchar(40) COLLATE utf8_unicode_ci NOT NULL,
  `NombrePostes` int(11) NOT NULL,
  `VilleEntreprise` varchar(30) COLLATE utf8_unicode_ci NOT NULL,
  PRIMARY KEY (`Ref`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `offre`
--

INSERT INTO `offre` (`Ref`, `LibelleEntreprise`, `DomaineOffre`, `NombrePostes`, `VilleEntreprise`) VALUES (1,'EntrepriseA','Mécanicien',5,'Zaghouan');
INSERT INTO `offre` (`Ref`, `LibelleEntreprise`, `DomaineOffre`, `NombrePostes`, `VilleEntreprise`) VALUES (2,'EntrepriseB','Electricien',4,'Tataouibe');
INSERT INTO `offre` (`Ref`, `LibelleEntreprise`, `DomaineOffre`, `NombrePostes`, `VilleEntreprise`) VALUES (3,'EntrepriseC','Infirmier',4,'Manouba');
INSERT INTO `offre` (`Ref`, `LibelleEntreprise`, `DomaineOffre`, `NombrePostes`, `VilleEntreprise`) VALUES (4,'EntrepriseD','Mécanicien',6,'Douz');

-- Dumped table `offre` with 4 row(s)
--

/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;
/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on: Sun, 05 May 2024 10:09:10 +0200
