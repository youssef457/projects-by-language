-- xampp-lite https://sourceforge.net/projects/xampplite/
--
-- mysqldump-php https://github.com/ifsnop/mysqldump-php
--
-- Host: localhost	Database: bac2023
-- ------------------------------------------------------
-- Server version 	5.5.5-10.4.8-MariaDB
-- Date: Sat, 06 Apr 2024 15:01:28 +0200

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
-- Table structure for table `categorie`
--

/*!40101 SET @saved_cs_client     = @@character_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `categorie` (
  `codeCat` int(11) NOT NULL,
  `libelle` varchar(100) NOT NULL,
  PRIMARY KEY (`codeCat`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `categorie`
--

INSERT INTO `categorie` (`codeCat`, `libelle`) VALUES (1,'Robe de soirée');
INSERT INTO `categorie` (`codeCat`, `libelle`) VALUES (2,'Robe de mariée');
INSERT INTO `categorie` (`codeCat`, `libelle`) VALUES (3,'Caftan');
INSERT INTO `categorie` (`codeCat`, `libelle`) VALUES (4,'Costume');
INSERT INTO `categorie` (`codeCat`, `libelle`) VALUES (5,'Jebba');

-- Dumped table `categorie` with 5 row(s)
--

--
-- Table structure for table `client`
--

/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `client` (
  `cin` varchar(8) NOT NULL,
  `nom` varchar(100) NOT NULL,
  `tel` varchar(8) NOT NULL,
  PRIMARY KEY (`cin`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `client`
--

INSERT INTO `client` (`cin`, `nom`, `tel`) VALUES ('02222222','Olfa Fourati','13131313');
INSERT INTO `client` (`cin`, `nom`, `tel`) VALUES ('11111111','Maysa Abidi','12121212');
INSERT INTO `client` (`cin`, `nom`, `tel`) VALUES ('13333333','Sami Dridi','14141414');

-- Dumped table `client` with 3 row(s)
--

--
-- Table structure for table `habit`
--

/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `habit` (
  `codeHab` int(11) NOT NULL AUTO_INCREMENT,
  `description` varchar(100) NOT NULL,
  `taille` char(1) NOT NULL,
  `prix` int(11) NOT NULL,
  `disponible` char(1) NOT NULL DEFAULT 'D',
  `codeCat` int(11) NOT NULL,
  PRIMARY KEY (`codeHab`),
  KEY `codeCat` (`codeCat`),
  CONSTRAINT `habit_ibfk_1` FOREIGN KEY (`codeCat`) REFERENCES `categorie` (`codeCat`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=latin1;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `habit`
--

INSERT INTO `habit` (`codeHab`, `description`, `taille`, `prix`, `disponible`, `codeCat`) VALUES (1,'Blouza et fouta caramel','X',123,'D',2);
INSERT INTO `habit` (`codeHab`, `description`, `taille`, `prix`, `disponible`, `codeCat`) VALUES (2,'Blouza et fouta argentees','M',150,'N',2);
INSERT INTO `habit` (`codeHab`, `description`, `taille`, `prix`, `disponible`, `codeCat`) VALUES (3,'Caftan velour','L',145,'D',3);
INSERT INTO `habit` (`codeHab`, `description`, `taille`, `prix`, `disponible`, `codeCat`) VALUES (4,'Costume kamraya beige','X',222,'N',4);
INSERT INTO `habit` (`codeHab`, `description`, `taille`, `prix`, `disponible`, `codeCat`) VALUES (5,'Costume kamraya blanc','S',111,'D',4);
INSERT INTO `habit` (`codeHab`, `description`, `taille`, `prix`, `disponible`, `codeCat`) VALUES (6,'Catfan avec broderie','M',222,'D',3);
INSERT INTO `habit` (`codeHab`, `description`, `taille`, `prix`, `disponible`, `codeCat`) VALUES (7,'Robe longue en crepe','M',222,'D',1);
INSERT INTO `habit` (`codeHab`, `description`, `taille`, `prix`, `disponible`, `codeCat`) VALUES (8,'Robe sirene en soie bleu','L',300,'D',1);

-- Dumped table `habit` with 8 row(s)
--

--
-- Table structure for table `location`
--

/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `location` (
  `dateLoc` date NOT NULL,
  `codeHab` int(11) NOT NULL,
  `cin` varchar(8) NOT NULL,
  `duree` int(11) NOT NULL,
  PRIMARY KEY (`dateLoc`,`codeHab`),
  KEY `cin` (`cin`),
  KEY `codeHab` (`codeHab`),
  CONSTRAINT `location_ibfk_1` FOREIGN KEY (`codeHab`) REFERENCES `habit` (`codeHab`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `location_ibfk_2` FOREIGN KEY (`cin`) REFERENCES `client` (`cin`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=latin1;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `location`
--

INSERT INTO `location` (`dateLoc`, `codeHab`, `cin`, `duree`) VALUES ('2023-05-21', 2, '02222222', 3);
INSERT INTO `location` (`dateLoc`, `codeHab`, `cin`, `duree`) VALUES ('2023-05-22', 4, '13333333', 2);

-- Dumped table `location` with 2 row(s)
--

/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;
/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on: Sat, 06 Apr 2024 15:01:28 +0200
