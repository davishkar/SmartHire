-- MariaDB dump 10.19  Distrib 10.4.32-MariaDB, for Win64 (AMD64)
--
-- Host: localhost    Database: smarthire
-- ------------------------------------------------------
-- Server version	10.4.32-MariaDB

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
-- Table structure for table `activities`
--

DROP TABLE IF EXISTS `activities`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `activities` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `action_type` varchar(50) NOT NULL,
  `description` varchar(255) DEFAULT NULL,
  `target_url` varchar(300) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `activities_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=39 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `activities`
--

LOCK TABLES `activities` WRITE;
/*!40000 ALTER TABLE `activities` DISABLE KEYS */;
INSERT INTO `activities` VALUES (1,2,'posted_job','TechCorp Solutions posted: Senior Python Developer','/jobs/1','2026-02-28 09:27:13'),(2,2,'posted_job','TechCorp Solutions posted: DevOps Engineer','/jobs/2','2026-02-28 09:27:13'),(3,2,'posted_job','TechCorp Solutions posted: Junior Frontend Developer','/jobs/3','2026-02-28 09:27:13'),(4,3,'posted_job','DesignHub posted: UI/UX Designer','/jobs/4','2026-02-28 09:27:13'),(5,3,'posted_job','DesignHub posted: Motion Designer (Internship)','/jobs/5','2026-02-28 09:27:13'),(6,4,'posted_job','FinancePlus posted: Financial Analyst','/jobs/6','2026-02-28 09:27:13'),(7,4,'posted_job','FinancePlus posted: Risk Management Consultant','/jobs/7','2026-02-28 09:27:13'),(8,5,'applied','John Doe applied to Senior Python Developer','/jobs/1','2026-02-28 09:27:14'),(9,5,'applied','John Doe applied to DevOps Engineer','/jobs/2','2026-02-28 09:27:14'),(10,6,'applied','Jane Smith applied to Junior Frontend Developer','/jobs/3','2026-02-28 09:27:14'),(11,6,'applied','Jane Smith applied to UI/UX Designer','/jobs/4','2026-02-28 09:27:14'),(12,7,'applied','Alice Johnson applied to Financial Analyst','/jobs/6','2026-02-28 09:27:14'),(13,7,'applied','Alice Johnson applied to Risk Management Consultant','/jobs/7','2026-02-28 09:27:14'),(14,8,'applied','Bob Martinez applied to DevOps Engineer','/jobs/2','2026-02-28 09:27:14'),(15,9,'applied','Sara Khan applied to UI/UX Designer','/jobs/4','2026-02-28 09:27:14'),(16,9,'applied','Sara Khan applied to Motion Designer (Internship)','/jobs/5','2026-02-28 09:27:14'),(17,5,'applied','John Doe applied to Financial Analyst','/jobs/6','2026-02-28 09:27:14'),(18,5,'connected','John Doe connected with Jane Smith',NULL,'2026-02-28 09:27:14'),(19,5,'connected','John Doe connected with Alice Johnson',NULL,'2026-02-28 09:27:14'),(20,6,'connected','Jane Smith connected with Sara Khan',NULL,'2026-02-28 09:27:14'),(21,6,'endorsed','Jane Smith endorsed John Doe for Python','/profile/johndoe','2026-02-28 09:27:14'),(22,9,'endorsed','Sara Khan endorsed John Doe for Flask','/profile/johndoe','2026-02-28 09:27:14'),(23,9,'endorsed','Sara Khan endorsed John Doe for Python','/profile/johndoe','2026-02-28 09:27:14'),(24,5,'endorsed','John Doe endorsed Jane Smith for React','/profile/janesmith','2026-02-28 09:27:14'),(25,9,'endorsed','Sara Khan endorsed Jane Smith for Figma','/profile/janesmith','2026-02-28 09:27:14'),(26,5,'endorsed','John Doe endorsed Jane Smith for Tailwind CSS','/profile/janesmith','2026-02-28 09:27:14'),(27,6,'endorsed','Jane Smith endorsed Sara Khan for UI/UX','/profile/sarakhan','2026-02-28 09:27:14'),(28,5,'endorsed','John Doe endorsed Sara Khan for Figma','/profile/sarakhan','2026-02-28 09:27:14'),(29,6,'endorsed','Jane Smith endorsed Sara Khan for Figma','/profile/sarakhan','2026-02-28 09:27:14'),(30,5,'endorsed','John Doe endorsed Alice Johnson for Financial Modelling','/profile/alicejohnson','2026-02-28 09:27:14'),(31,5,'endorsed','John Doe endorsed Bob Martinez for Docker','/profile/bobmartinez','2026-02-28 09:27:14'),(32,6,'endorsed','Jane Smith endorsed Bob Martinez for Kubernetes','/profile/bobmartinez','2026-02-28 09:27:14'),(33,5,'followed','John Doe started following TechCorp Solutions','/company/techcorp-solutions','2026-02-28 09:27:14'),(34,6,'followed','Jane Smith started following TechCorp Solutions','/company/techcorp-solutions','2026-02-28 09:27:14'),(35,6,'followed','Jane Smith started following DesignHub','/company/designhub','2026-02-28 09:27:14'),(36,9,'followed','Sara Khan started following DesignHub','/company/designhub','2026-02-28 09:27:14'),(37,7,'followed','Alice Johnson started following FinancePlus','/company/financeplus','2026-02-28 09:27:14'),(38,8,'followed','Bob Martinez started following TechCorp Solutions','/company/techcorp-solutions','2026-02-28 09:27:14');
/*!40000 ALTER TABLE `activities` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `applications`
--

DROP TABLE IF EXISTS `applications`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `applications` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `job_id` int(11) NOT NULL,
  `seeker_id` int(11) NOT NULL,
  `status` enum('pending','reviewed','accepted','rejected') DEFAULT NULL,
  `cover_letter` text DEFAULT NULL,
  `applied_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `job_id` (`job_id`),
  KEY `seeker_id` (`seeker_id`),
  CONSTRAINT `applications_ibfk_1` FOREIGN KEY (`job_id`) REFERENCES `jobs` (`id`),
  CONSTRAINT `applications_ibfk_2` FOREIGN KEY (`seeker_id`) REFERENCES `job_seekers` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `applications`
--

LOCK TABLES `applications` WRITE;
/*!40000 ALTER TABLE `applications` DISABLE KEYS */;
INSERT INTO `applications` VALUES (1,1,1,'pending','I have 4 years of Flask experience and would love to contribute to TechCorp.','2026-02-28 09:27:14'),(2,2,1,'pending','Highly interested in this DevOps role.','2026-02-28 09:27:14'),(3,3,2,'reviewed','As a frontend dev, I am excited to work on your UI team.','2026-02-28 09:27:14'),(4,4,2,'pending','My Figma portfolio showcases work for 10+ products.','2026-02-28 09:27:14'),(5,6,3,'reviewed','My CFA background makes me a strong fit for this analyst role.','2026-02-28 09:27:14'),(6,7,3,'reviewed','I have extensive risk framework experience across Basel III.','2026-02-28 09:27:14'),(7,2,4,'rejected','Eager to bring my AWS skills to TechCorp\'s infrastructure.','2026-02-28 09:27:14'),(8,4,5,'pending','I have 3 years of UX research experience and love DesignHub\'s work.','2026-02-28 09:27:14'),(9,5,5,'reviewed','Motion design is my passion ΓÇô portfolio attached.','2026-02-28 09:27:14'),(10,6,1,'pending','Exploring finance roles as a Python-savvy developer.','2026-02-28 09:27:14');
/*!40000 ALTER TABLE `applications` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `categories`
--

DROP TABLE IF EXISTS `categories`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `categories` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(80) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `categories`
--

LOCK TABLES `categories` WRITE;
/*!40000 ALTER TABLE `categories` DISABLE KEYS */;
INSERT INTO `categories` VALUES (10,'Customer Support'),(9,'Data Science'),(4,'Design'),(7,'Education'),(2,'Engineering'),(5,'Finance'),(6,'Healthcare'),(3,'Marketing'),(8,'Sales'),(1,'Technology');
/*!40000 ALTER TABLE `categories` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `company_followers`
--

DROP TABLE IF EXISTS `company_followers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `company_followers` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `employer_id` int(11) NOT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `employer_id` (`employer_id`),
  CONSTRAINT `company_followers_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `company_followers_ibfk_2` FOREIGN KEY (`employer_id`) REFERENCES `employers` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `company_followers`
--

LOCK TABLES `company_followers` WRITE;
/*!40000 ALTER TABLE `company_followers` DISABLE KEYS */;
INSERT INTO `company_followers` VALUES (1,5,1,'2026-02-28 09:27:14'),(2,6,1,'2026-02-28 09:27:14'),(3,6,2,'2026-02-28 09:27:14'),(4,9,2,'2026-02-28 09:27:14'),(5,7,3,'2026-02-28 09:27:14'),(6,8,1,'2026-02-28 09:27:14');
/*!40000 ALTER TABLE `company_followers` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `connections`
--

DROP TABLE IF EXISTS `connections`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `connections` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `sender_id` int(11) NOT NULL,
  `receiver_id` int(11) NOT NULL,
  `status` enum('pending','accepted','rejected') DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `sender_id` (`sender_id`),
  KEY `receiver_id` (`receiver_id`),
  CONSTRAINT `connections_ibfk_1` FOREIGN KEY (`sender_id`) REFERENCES `users` (`id`),
  CONSTRAINT `connections_ibfk_2` FOREIGN KEY (`receiver_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `connections`
--

LOCK TABLES `connections` WRITE;
/*!40000 ALTER TABLE `connections` DISABLE KEYS */;
INSERT INTO `connections` VALUES (1,5,6,'accepted','2026-02-28 09:27:14'),(2,5,7,'accepted','2026-02-28 09:27:14'),(3,6,9,'accepted','2026-02-28 09:27:14'),(4,8,5,'pending','2026-02-28 09:27:14'),(5,7,9,'pending','2026-02-28 09:27:14');
/*!40000 ALTER TABLE `connections` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `conversations`
--

DROP TABLE IF EXISTS `conversations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `conversations` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `employer_id` int(11) NOT NULL,
  `seeker_id` int(11) NOT NULL,
  `created_at` datetime DEFAULT NULL,
  `last_message_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `employer_id` (`employer_id`),
  KEY `seeker_id` (`seeker_id`),
  CONSTRAINT `conversations_ibfk_1` FOREIGN KEY (`employer_id`) REFERENCES `employers` (`id`),
  CONSTRAINT `conversations_ibfk_2` FOREIGN KEY (`seeker_id`) REFERENCES `job_seekers` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `conversations`
--

LOCK TABLES `conversations` WRITE;
/*!40000 ALTER TABLE `conversations` DISABLE KEYS */;
INSERT INTO `conversations` VALUES (1,1,1,'2026-02-28 09:27:14','2026-02-28 09:27:14'),(2,2,5,'2026-02-28 09:27:14','2026-02-28 09:27:14'),(3,3,3,'2026-02-28 09:27:14','2026-02-28 09:27:14');
/*!40000 ALTER TABLE `conversations` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employers`
--

DROP TABLE IF EXISTS `employers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `employers` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `company_name` varchar(150) NOT NULL,
  `company_slug` varchar(160) DEFAULT NULL,
  `company_desc` text DEFAULT NULL,
  `website` varchar(200) DEFAULT NULL,
  `location` varchar(120) DEFAULT NULL,
  `industry` varchar(100) DEFAULT NULL,
  `logo_url` varchar(300) DEFAULT NULL,
  `total_employees` varchar(50) DEFAULT NULL,
  `is_verified` tinyint(1) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `company_slug` (`company_slug`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `employers_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employers`
--

LOCK TABLES `employers` WRITE;
/*!40000 ALTER TABLE `employers` DISABLE KEYS */;
INSERT INTO `employers` VALUES (1,2,'TechCorp Solutions','techcorp-solutions','Industry-leading software development firm building the next generation of cloud products.','https://techcorp.example.com','San Francisco, CA','Technology','https://ui-avatars.com/api/?name=TC&size=80&background=3b82f6&color=fff','500-1000',1),(2,3,'DesignHub','designhub','A creative agency focused on UX, branding and motion design for startups and Fortune 500 companies.','https://designhub.example.com','New York, NY','Design','https://ui-avatars.com/api/?name=DH&size=80&background=8b5cf6&color=fff','50-200',1),(3,4,'FinancePlus','financeplus','Global financial services and investment consulting trusted by 300+ enterprise clients worldwide.','https://financeplus.example.com','London, UK','Finance','https://ui-avatars.com/api/?name=FP&size=80&background=10b981&color=fff','1000+',0);
/*!40000 ALTER TABLE `employers` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `endorsements`
--

DROP TABLE IF EXISTS `endorsements`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `endorsements` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `skill_text` varchar(100) NOT NULL,
  `seeker_id` int(11) NOT NULL,
  `endorsed_by_id` int(11) NOT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `seeker_id` (`seeker_id`),
  KEY `endorsed_by_id` (`endorsed_by_id`),
  CONSTRAINT `endorsements_ibfk_1` FOREIGN KEY (`seeker_id`) REFERENCES `job_seekers` (`id`),
  CONSTRAINT `endorsements_ibfk_2` FOREIGN KEY (`endorsed_by_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `endorsements`
--

LOCK TABLES `endorsements` WRITE;
/*!40000 ALTER TABLE `endorsements` DISABLE KEYS */;
INSERT INTO `endorsements` VALUES (1,'Python',1,6,'2026-02-28 09:27:14'),(2,'Flask',1,9,'2026-02-28 09:27:14'),(3,'Python',1,9,'2026-02-28 09:27:14'),(4,'React',2,5,'2026-02-28 09:27:14'),(5,'Figma',2,9,'2026-02-28 09:27:14'),(6,'Tailwind CSS',2,5,'2026-02-28 09:27:14'),(7,'UI/UX',5,6,'2026-02-28 09:27:14'),(8,'Figma',5,5,'2026-02-28 09:27:14'),(9,'Figma',5,6,'2026-02-28 09:27:14'),(10,'Financial Modelling',3,5,'2026-02-28 09:27:14'),(11,'Docker',4,5,'2026-02-28 09:27:14'),(12,'Kubernetes',4,6,'2026-02-28 09:27:14');
/*!40000 ALTER TABLE `endorsements` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `interviews`
--

DROP TABLE IF EXISTS `interviews`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `interviews` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `application_id` int(11) NOT NULL,
  `scheduled_at` datetime NOT NULL,
  `format` enum('Online','Onsite','Phone') DEFAULT NULL,
  `link_or_location` varchar(300) DEFAULT NULL,
  `notes` text DEFAULT NULL,
  `status` enum('scheduled','done','cancelled') DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `application_id` (`application_id`),
  CONSTRAINT `interviews_ibfk_1` FOREIGN KEY (`application_id`) REFERENCES `applications` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `interviews`
--

LOCK TABLES `interviews` WRITE;
/*!40000 ALTER TABLE `interviews` DISABLE KEYS */;
INSERT INTO `interviews` VALUES (1,1,'2026-03-03 19:27:14','Online','https://meet.google.com/abc-defg-hij','Discuss Flask REST API experience and system design','scheduled','2026-02-28 09:27:14'),(2,5,'2026-03-05 23:27:14','Onsite','FinancePlus London HQ, 123 Bank Street','Bring portfolio and CFA certificates','scheduled','2026-02-28 09:27:14'),(3,3,'2026-03-01 20:27:14','Online','https://zoom.us/j/12345678','React/TypeScript live coding session','scheduled','2026-02-28 09:27:14');
/*!40000 ALTER TABLE `interviews` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `job_categories`
--

DROP TABLE IF EXISTS `job_categories`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `job_categories` (
  `job_id` int(11) NOT NULL,
  `category_id` int(11) NOT NULL,
  PRIMARY KEY (`job_id`,`category_id`),
  KEY `category_id` (`category_id`),
  CONSTRAINT `job_categories_ibfk_1` FOREIGN KEY (`job_id`) REFERENCES `jobs` (`id`),
  CONSTRAINT `job_categories_ibfk_2` FOREIGN KEY (`category_id`) REFERENCES `categories` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `job_categories`
--

LOCK TABLES `job_categories` WRITE;
/*!40000 ALTER TABLE `job_categories` DISABLE KEYS */;
INSERT INTO `job_categories` VALUES (1,1),(1,9),(2,1),(2,2),(3,1),(3,4),(4,4),(5,3),(5,4),(6,5),(7,5),(7,7);
/*!40000 ALTER TABLE `job_categories` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `job_seekers`
--

DROP TABLE IF EXISTS `job_seekers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `job_seekers` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `username` varchar(80) DEFAULT NULL,
  `full_name` varchar(120) NOT NULL,
  `headline` varchar(200) DEFAULT NULL,
  `about` text DEFAULT NULL,
  `photo_url` varchar(300) DEFAULT NULL,
  `skills` text DEFAULT NULL,
  `resume_text` text DEFAULT NULL,
  `location` varchar(120) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `experience_json` text DEFAULT NULL,
  `education_json` text DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `job_seekers_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `job_seekers`
--

LOCK TABLES `job_seekers` WRITE;
/*!40000 ALTER TABLE `job_seekers` DISABLE KEYS */;
INSERT INTO `job_seekers` VALUES (1,5,'johndoe','John Doe','Python Developer | Backend Engineer','Passionate backend developer with strong expertise in Python, Flask and cloud databases. I love building scalable APIs and distributed systems.',NULL,'Python, Flask, PostgreSQL, REST APIs, Docker, Redis','Experienced backend developer with 4 years in Python and Flask. Passionate about clean code and scalable systems.','New York, NY','+1-555-0100','Senior Python Developer at StartupXYZ (2022ΓÇôPresent)\nBackend Engineer at TechAgency (2020ΓÇô2022)','BCA ΓÇô Mumbai University (2017ΓÇô2020)\nMCA ΓÇô Pune University (2020ΓÇô2022)'),(2,6,'janesmith','Jane Smith','Frontend Developer | UX Enthusiast','Creative frontend developer who bridges the gap between design and code. I build beautiful interfaces with React and love working with Figma.',NULL,'React, TypeScript, Tailwind CSS, Figma, Vue.js, HTML, CSS','Passionate frontend developer and part-time designer.','San Francisco, CA','+1-555-0101','Frontend Developer at DigitalAgency (2021ΓÇôPresent)\nUI Engineer (Freelance, 2019ΓÇô2021)','B.Sc Computer Science ΓÇô Stanford (2016ΓÇô2020)'),(3,7,'alicejohnson','Alice Johnson','Financial Analyst | CFA Level 2 | Investment Banking','Finance professional with 5 years in investment banking and financial modelling. CFA Level 2 candidate.',NULL,'Financial Modelling, Excel, Python, CFA, Bloomberg, Risk Analysis','Finance professional with 5 years in investment banking.','London, UK','+44-7700-900001','Associate Analyst at Goldman Sachs (2021ΓÇôPresent)\nJunior Analyst at KPMG (2019ΓÇô2021)','MSc Finance ΓÇô London School of Economics (2019ΓÇô2020)\nBSc Economics ΓÇô Oxford (2016ΓÇô2019)'),(4,8,'bobmartinez','Bob Martinez','DevOps Engineer | AWS Certified | Cloud Enthusiast','Cloud-native engineer obsessed with automation, infrastructure as code, and DevOps culture.',NULL,'DevOps, Docker, Kubernetes, AWS, Terraform, Ansible, CI/CD','Cloud engineer passionate about automation and infrastructure.','Remote','+1-555-0102','Senior DevOps at CloudFirst (2022ΓÇôPresent)\nInfra Engineer at FinTechCo (2020ΓÇô2022)','B.Tech Computer Science ΓÇô IIT Delhi (2016ΓÇô2020)'),(5,9,'sarakhan','Sara Khan','UI/UX Designer | Figma Expert | Product Designer','Creative UX designer with a strong portfolio spanning mobile apps, SaaS dashboards and e-commerce platforms.',NULL,'UI/UX, Figma, Adobe XD, User Research, Prototyping, Motion Design','Creative UX designer with a strong portfolio in mobile apps.','New York, NY','+1-555-0103','Lead UX Designer at ProductCo (2022ΓÇôPresent)\nUI Designer at CreativeStudio (2020ΓÇô2022)','B.Des ΓÇô NID Ahmedabad (2016ΓÇô2020)');
/*!40000 ALTER TABLE `job_seekers` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `jobs`
--

DROP TABLE IF EXISTS `jobs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `jobs` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `employer_id` int(11) NOT NULL,
  `title` varchar(150) NOT NULL,
  `description` text NOT NULL,
  `location` varchar(120) DEFAULT NULL,
  `salary` varchar(80) DEFAULT NULL,
  `job_type` enum('Full-time','Part-time','Remote','Internship','Contract') DEFAULT NULL,
  `work_mode` enum('Onsite','Remote','Hybrid') DEFAULT NULL,
  `required_skills` text DEFAULT NULL,
  `experience_range` varchar(50) DEFAULT NULL,
  `status` enum('open','closed') DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `employer_id` (`employer_id`),
  CONSTRAINT `jobs_ibfk_1` FOREIGN KEY (`employer_id`) REFERENCES `employers` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `jobs`
--

LOCK TABLES `jobs` WRITE;
/*!40000 ALTER TABLE `jobs` DISABLE KEYS */;
INSERT INTO `jobs` VALUES (1,1,'Senior Python Developer','We are looking for an experienced Python developer to join our backend team.\n\nRequirements:\n- 5+ years Python\n- Flask or Django\n- PostgreSQL / MySQL\n- REST API design','San Francisco, CA','$120kΓÇô$150k','Full-time','Onsite','Python, Flask, PostgreSQL, REST APIs','3-5 years','open','2026-02-28 09:27:13'),(2,1,'DevOps Engineer','Own our cloud infrastructure on AWS. Manage CI/CD pipelines and Kubernetes clusters.\n\nRequirements:\n- Docker & Kubernetes\n- AWS / GCP\n- Terraform','Remote','$100kΓÇô$130k','Remote','Remote','Docker, Kubernetes, AWS, Terraform, CI/CD','3-5 years','open','2026-02-28 09:27:13'),(3,1,'Junior Frontend Developer','Join our dynamic frontend team building next-gen UIs with React and TypeScript.\n\nRequirements:\n- React or Vue.js\n- HTML/CSS/JS\n- Tailwind CSS is a plus','San Francisco, CA','$70kΓÇô$90k','Full-time','Hybrid','React, TypeScript, Tailwind CSS, HTML, CSS','0-1 year','open','2026-02-28 09:27:13'),(4,2,'UI/UX Designer','Design beautiful, user-friendly interfaces for web and mobile.\n\nRequirements:\n- Figma / Sketch\n- User research experience\n- 3+ years experience','New York, NY','$80kΓÇô$110k','Full-time','Hybrid','Figma, Sketch, Adobe XD, User Research, Prototyping','3-5 years','open','2026-02-28 09:27:13'),(5,2,'Motion Designer (Internship)','Create engaging animations and motion graphics for our brand campaigns.\n\nRequirements:\n- After Effects / Lottie\n- Portfolio required','Remote','$2,000/month','Internship','Remote','After Effects, Lottie, Premiere Pro, Motion Graphics','0-1 year','open','2026-02-28 09:27:13'),(6,3,'Financial Analyst','Analyse financial data, build models, and support investment decisions.\n\nRequirements:\n- CFA or equivalent\n- Excel / Python\n- 3+ years in finance','London, UK','┬ú60kΓÇô┬ú80k','Full-time','Onsite','Excel, Python, Financial Modelling, Bloomberg, CFA','1-3 years','open','2026-02-28 09:27:13'),(7,3,'Risk Management Consultant','Provide expert risk analysis for our UK enterprise clients.\n\nRequirements:\n- Risk frameworks (Basel III, COSO)\n- 5+ years consulting','London, UK','┬ú70kΓÇô┬ú90k','Contract','Hybrid','Basel III, COSO, Risk Frameworks, Excel, Risk Analytics','5-10 years','open','2026-02-28 09:27:13');
/*!40000 ALTER TABLE `jobs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `messages`
--

DROP TABLE IF EXISTS `messages`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `messages` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `conversation_id` int(11) NOT NULL,
  `sender_id` int(11) NOT NULL,
  `body` text NOT NULL,
  `is_read` tinyint(1) DEFAULT NULL,
  `sent_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `conversation_id` (`conversation_id`),
  KEY `sender_id` (`sender_id`),
  CONSTRAINT `messages_ibfk_1` FOREIGN KEY (`conversation_id`) REFERENCES `conversations` (`id`),
  CONSTRAINT `messages_ibfk_2` FOREIGN KEY (`sender_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `messages`
--

LOCK TABLES `messages` WRITE;
/*!40000 ALTER TABLE `messages` DISABLE KEYS */;
INSERT INTO `messages` VALUES (1,1,2,'Hi John! We reviewed your application for Senior Python Developer and are impressed by your experience.',1,'2026-02-28 09:27:14'),(2,1,5,'Thank you! I am very excited about this opportunity at TechCorp.',1,'2026-02-28 09:27:14'),(3,1,2,'Can you share more about your experience with Flask REST APIs?',1,'2026-02-28 09:27:14'),(4,1,5,'Sure! I have built 5+ production REST APIs with Flask, Redis caching, and PostgreSQL over 4 years.',1,'2026-02-28 09:27:14'),(5,1,2,'Great. We would like to schedule a technical interview. Are you available this week?',1,'2026-02-28 09:27:14'),(6,1,5,'Yes, I am available Tuesday and Thursday afternoon.',1,'2026-02-28 09:27:14'),(7,2,9,'Hi DesignHub! I applied for the UI/UX Designer role. I love your design portfolio!',1,'2026-02-28 09:27:14'),(8,2,3,'Hi Sara! We loved your Figma portfolio. Could you tell us about your product design process?',1,'2026-02-28 09:27:14'),(9,2,9,'I follow a double-diamond process: discover, define, design, deliver. I always start with user research.',1,'2026-02-28 09:27:14'),(10,2,3,'Perfect. We will be in touch soon with next steps.',1,'2026-02-28 09:27:14'),(11,3,4,'Hello Alice! You are a strong match for our Financial Analyst role.',1,'2026-02-28 09:27:14'),(12,3,7,'Thank you! I am very interested. When shall we discuss further?',1,'2026-02-28 09:27:14'),(13,3,4,'We would like to invite you for a technical interview next Monday at 2pm.',0,'2026-02-28 09:27:14');
/*!40000 ALTER TABLE `messages` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `email` varchar(150) NOT NULL,
  `password_hash` varchar(256) NOT NULL,
  `role` enum('admin','employer','seeker') NOT NULL,
  `is_verified` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'admin@smarthire.com','scrypt:32768:8:1$C1SazTtiHChSqtke$fcf15f9084cae23b0d4dd63b00341809a19f88fddf301f96091a573a6b0697a06b93c8c4005906d2c1d1ad9e5d233daee7359659a1f61b7751d49d7b98c43197','admin',1,'2026-02-28 09:27:13'),(2,'tech@company.com','scrypt:32768:8:1$TXh4D14OjFSMw97F$126810adfe6ed1a6d06cbd684dc29e6fd58f2dda568d7f49c64a63cda7f30f372a8ed13369d5eddfcbf31462408bb1fd9b46e08a748ed03802221943355ea529','employer',1,'2026-02-28 09:27:13'),(3,'hr@designhub.com','scrypt:32768:8:1$LiduNHgQi4WeF9PB$5850d0e212b029aa99ad922c70abcb8aafbea9a7c16101c696bb392c0f5c6b0a7e8b215033167f6a619ccdc0f270af1f1108611b0604c006e87c2134ab581981','employer',1,'2026-02-28 09:27:13'),(4,'recruit@financeplus.com','scrypt:32768:8:1$EHH6SXgIcrTfVcgg$f07225875665a6c8447fc83b29d76aad91e4ad2348b1b5d8a219c27e4b48592fd0ad686e7c81c3a7fcf04831ac71bef1e24c3c71ddea399efb7cd50228d1f225','employer',0,'2026-02-28 09:27:13'),(5,'john@seeker.com','scrypt:32768:8:1$AJsXOvLsbHzA7bne$15798e97bb96bbee7e3cb3ab4762288ec163d512647f9d0646518e43a3369d2defa61c24bc746b0a5f1237628fa03838f928238fcc52dccbd06d6ba36de7dba9','seeker',0,'2026-02-28 09:27:13'),(6,'jane@seeker.com','scrypt:32768:8:1$JZeKH7F8iuydsPba$7ea17d34472f4e5fbaf706b6f3f188458c62f77ba041232b9e863a0ed6024e2314226705c656eb754525ffa7b9d7e6c70b5786b59d9846d441bb1df7971c2c36','seeker',0,'2026-02-28 09:27:14'),(7,'alice@seeker.com','scrypt:32768:8:1$9MKcCrCyhYv58fCh$0dbbec407fde33058fe3d225070e9d2d7a3ff2bf9f21a20293f8617556dbf4ede3395cc7278da67dbf357a00dd2bdd5862ac17482a433129fc8825bf11cd2e35','seeker',0,'2026-02-28 09:27:14'),(8,'bob@seeker.com','scrypt:32768:8:1$spOI0wInr0s20AnK$42cd6cb32e6e9b6d3b8d30e100b56825d61ffccff8da5cb45bccbd7b8ff91886bb100756d66e93f73b68b786d8532ec9d2df64f7905527b9402952cce7fedc27','seeker',0,'2026-02-28 09:27:14'),(9,'sara@seeker.com','scrypt:32768:8:1$KMTOtnl4s2BNYw9N$8478fb2c2a6ea7c4c5a4e5cd4c557c90a0af4460178901e6166398d159c701de70c2defa9e228220767bdbc08f5a438f0d7fdc546fb9d39120894b5f21e74789','seeker',0,'2026-02-28 09:27:14');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-02-28 15:06:33
