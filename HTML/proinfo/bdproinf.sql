-- xampp-lite https://sourceforge.net/projects/xampplite/
--
-- mysqldump-php https://github.com/ifsnop/mysqldump-php
--
-- Host: localhost	Database: bdproinf
-- ------------------------------------------------------
-- Server version 	5.5.5-10.4.8-MariaDB
-- Date: Thu, 16 May 2024 18:42:36 +0200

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
-- Table structure for table `articles`
--

/*!40101 SET @saved_cs_client     = @@character_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `articles` (
  `Nom` varchar(50) COLLATE utf8_unicode_ci NOT NULL,
  `Pu` float(6,3) NOT NULL,
  PRIMARY KEY (`Nom`),
  CONSTRAINT `CONSTRAINT_1` CHECK (`Pu` > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `articles`
--

INSERT INTO `articles` (`Nom`, `Pu`) VALUES ('Ecran',120.000);
INSERT INTO `articles` (`Nom`, `Pu`) VALUES ('Imprimante Laser',160.500);
INSERT INTO `articles` (`Nom`, `Pu`) VALUES ('Scanner',88.440);
INSERT INTO `articles` (`Nom`, `Pu`) VALUES ('Souris',8.000);
INSERT INTO `articles` (`Nom`, `Pu`) VALUES ('Webcam',44.600);

-- Dumped table `articles` with 5 row(s)
--

--
-- Table structure for table `commande`
--

/*!40101 SET @saved_cs_client     = @@character_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `commande` (
  `Num` int(2) NOT NULL AUTO_INCREMENT,
  `Nom` varchar(50) COLLATE utf8_unicode_ci NOT NULL,
  `NomPre` varchar(80) COLLATE utf8_unicode_ci NOT NULL,
  `Qt` int(4) NOT NULL,
  PRIMARY KEY (`Num`),
  KEY `Nom` (`Nom`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `commande`
--


-- Dumped table `commande` with 0 row(s)
--

/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;
/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on: Thu, 16 May 2024 18:42:36 +0200
