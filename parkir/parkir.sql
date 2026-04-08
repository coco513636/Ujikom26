-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Apr 08, 2026 at 11:57 AM
-- Server version: 8.0.30
-- PHP Version: 8.1.10

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `parkir`
--

-- --------------------------------------------------------

--
-- Table structure for table `tb_area_parkir`
--

CREATE TABLE `tb_area_parkir` (
  `id_area` int NOT NULL,
  `nama_area` varchar(50) DEFAULT NULL,
  `kapasitas` int DEFAULT NULL,
  `terisi` int DEFAULT '0'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `tb_area_parkir`
--

INSERT INTO `tb_area_parkir` (`id_area`, `nama_area`, `kapasitas`, `terisi`) VALUES
(1, 'Area A - Motor', 50, 0),
(3, 'Area C - VIP', 10, 0),
(4, 'Area B - Mobil', 50, 0);

-- --------------------------------------------------------

--
-- Table structure for table `tb_kendaraan`
--

CREATE TABLE `tb_kendaraan` (
  `id_kendaraan` int NOT NULL,
  `plat_nomor` varchar(15) DEFAULT NULL,
  `jenis_kendaraan` varchar(20) DEFAULT NULL,
  `warna` varchar(20) DEFAULT NULL,
  `pemilik` varchar(100) DEFAULT NULL,
  `id_user` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `tb_kendaraan`
--

INSERT INTO `tb_kendaraan` (`id_kendaraan`, `plat_nomor`, `jenis_kendaraan`, `warna`, `pemilik`, `id_user`) VALUES
(1, '2464', 'motor', 'Abu-Abu', 'Yono', 2),
(2, '2467', 'motor', 'Kuning', 'Jajat', 2),
(3, '5433', 'mobil', 'Hitam', 'Pahri', 4);

-- --------------------------------------------------------

--
-- Table structure for table `tb_log_aktivitas`
--

CREATE TABLE `tb_log_aktivitas` (
  `id_log` int NOT NULL,
  `id_user` int DEFAULT NULL,
  `aktivitas` varchar(100) DEFAULT NULL,
  `waktu_aktivitas` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `tb_log_aktivitas`
--

INSERT INTO `tb_log_aktivitas` (`id_log`, `id_user`, `aktivitas`, `waktu_aktivitas`) VALUES
(1, 2, 'Login - petugas', '2026-04-08 10:13:22'),
(2, 2, 'Logout', '2026-04-08 10:14:09'),
(3, 1, 'Login - admin', '2026-04-08 10:14:18'),
(4, 1, 'Update User: petugas', '2026-04-08 10:14:49'),
(5, 1, 'Logout', '2026-04-08 10:18:43'),
(6, 3, 'Login - owner', '2026-04-08 10:23:44'),
(7, 3, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 10:24:03'),
(8, 3, 'Logout', '2026-04-08 10:24:09'),
(9, 2, 'Login - petugas', '2026-04-08 10:24:18'),
(10, 2, 'Transaksi Masuk: 2464', '2026-04-08 10:24:49'),
(11, 2, 'Transaksi Keluar (Midtrans): 2464', '2026-04-08 10:25:30'),
(12, 2, 'Logout', '2026-04-08 10:25:51'),
(13, 1, 'Login - admin', '2026-04-08 10:26:00'),
(14, 1, 'Logout', '2026-04-08 10:39:40'),
(15, 2, 'Login - petugas', '2026-04-08 10:39:50'),
(16, 2, 'Transaksi Masuk: 2464', '2026-04-08 10:40:13'),
(17, 2, 'Transaksi Keluar (Midtrans): 2464', '2026-04-08 10:40:31'),
(18, 2, 'Logout', '2026-04-08 10:41:04'),
(19, 1, 'Login - admin', '2026-04-08 10:41:10'),
(20, 1, 'Logout', '2026-04-08 10:41:15'),
(21, 3, 'Login - owner', '2026-04-08 10:41:31'),
(22, 3, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 10:41:34'),
(23, 3, 'Logout', '2026-04-08 10:54:51'),
(24, 2, 'Login - petugas', '2026-04-08 10:55:04'),
(25, 2, 'Transaksi Masuk: 2464', '2026-04-08 10:55:23'),
(26, 2, 'Transaksi Keluar (Midtrans): 2464', '2026-04-08 10:55:41'),
(27, 2, 'Transaksi Masuk: 2467', '2026-04-08 10:56:12'),
(28, 2, 'Logout', '2026-04-08 11:55:34'),
(29, 3, 'Login - owner', '2026-04-08 11:55:41'),
(30, 3, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 11:56:01'),
(31, 3, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 11:56:42'),
(32, 3, 'Logout', '2026-04-08 11:56:44'),
(33, 1, 'Login - admin', '2026-04-08 11:56:52'),
(34, 1, 'Logout', '2026-04-08 11:58:38'),
(35, 1, 'Login - admin', '2026-04-08 11:58:44'),
(36, 1, 'Logout', '2026-04-08 13:42:55'),
(37, 3, 'Login - owner', '2026-04-08 13:43:14'),
(38, 3, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 13:43:35'),
(39, 3, 'Logout', '2026-04-08 13:43:47'),
(40, 1, 'Login - admin', '2026-04-08 13:43:57'),
(41, 1, 'Logout', '2026-04-08 14:02:44'),
(42, 3, 'Login - owner', '2026-04-08 14:02:54'),
(43, 3, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 14:02:57'),
(44, 3, 'Logout', '2026-04-08 14:02:58'),
(45, 1, 'Login - admin', '2026-04-08 14:03:04'),
(46, 1, 'Logout', '2026-04-08 14:03:13'),
(47, 2, 'Login - petugas', '2026-04-08 14:03:20'),
(48, 2, 'Logout', '2026-04-08 14:16:33'),
(49, 1, 'Login - admin', '2026-04-08 14:16:39'),
(50, 1, 'Delete Area ID: 2', '2026-04-08 14:16:47'),
(51, 1, 'Create Area: Area B - Mobil', '2026-04-08 14:17:06'),
(52, 1, 'Update Area: Area B - Mobil', '2026-04-08 14:17:27'),
(53, 1, 'Logout', '2026-04-08 14:32:00'),
(54, 1, 'Login - admin', '2026-04-08 14:52:17'),
(55, 1, 'Login - admin', '2026-04-08 14:56:43'),
(56, 1, 'Create User: anwar77', '2026-04-08 15:07:51'),
(57, 1, 'Create User: jajat01', '2026-04-08 15:08:43'),
(58, 1, 'Create User: yons', '2026-04-08 15:09:00'),
(59, 1, 'Logout', '2026-04-08 15:09:08'),
(60, 4, 'Login - petugas', '2026-04-08 15:09:13'),
(61, 4, 'Transaksi Masuk: 5433', '2026-04-08 15:09:46'),
(62, 4, 'Logout', '2026-04-08 15:09:55'),
(63, 5, 'Login - admin', '2026-04-08 15:10:11'),
(64, 5, 'Update Tarif: lainnya', '2026-04-08 15:10:56'),
(65, 5, 'Logout', '2026-04-08 15:11:27'),
(66, 6, 'Login - owner', '2026-04-08 15:11:31'),
(67, 6, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 15:11:37'),
(68, 6, 'Logout', '2026-04-08 15:11:42'),
(69, 4, 'Login - petugas', '2026-04-08 15:11:47'),
(70, 4, 'Transaksi Keluar (Tunai): 5433', '2026-04-08 15:11:52'),
(71, 4, 'Logout', '2026-04-08 15:11:57'),
(72, 6, 'Login - owner', '2026-04-08 15:12:02'),
(73, 6, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 15:12:06'),
(74, 6, 'Akses Rekap: 2026-04-07 - 2026-04-07', '2026-04-08 15:14:59'),
(75, 6, 'Akses Rekap: 2026-04-07 - 2026-04-09', '2026-04-08 15:15:09'),
(76, 6, 'Akses Rekap: 2026-04-07 - 2026-04-09', '2026-04-08 15:17:18'),
(77, 6, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 15:17:24'),
(78, 6, 'Logout', '2026-04-08 15:17:27'),
(79, 5, 'Login - admin', '2026-04-08 15:17:43'),
(80, 5, 'Logout', '2026-04-08 15:41:11'),
(81, 5, 'Logout', '2026-04-08 16:46:08'),
(82, 4, 'Login - petugas', '2026-04-08 16:47:37'),
(83, 4, 'Logout', '2026-04-08 16:47:39'),
(84, 5, 'Login - admin', '2026-04-08 16:47:44'),
(85, 5, 'Update Kendaraan: 2464', '2026-04-08 16:48:19'),
(86, 5, 'Create Kendaraan: 5433', '2026-04-08 16:49:13'),
(87, 5, 'Delete Kendaraan ID: 4', '2026-04-08 16:49:22'),
(88, 5, 'Logout', '2026-04-08 17:29:03'),
(89, 1, 'Login - admin', '2026-04-08 17:29:40'),
(90, 1, 'Create User: gobab', '2026-04-08 17:30:29'),
(91, 1, 'Update User: gobab', '2026-04-08 17:30:41'),
(92, 1, 'Delete User ID: 7', '2026-04-08 17:30:51'),
(93, 1, 'Create Tarif: lainnya', '2026-04-08 17:31:17'),
(94, 1, 'Create Area: Area G - Pesawat', '2026-04-08 17:32:40'),
(95, 1, 'Update Area: Area G - Pesawat', '2026-04-08 17:32:46'),
(96, 1, 'Delete Area ID: 5', '2026-04-08 17:32:51'),
(97, 1, 'Create Kendaraan: 4545', '2026-04-08 17:33:35'),
(98, 1, 'Delete Kendaraan ID: 5', '2026-04-08 17:33:56'),
(99, 1, 'Logout', '2026-04-08 17:34:06'),
(100, 2, 'Login - petugas', '2026-04-08 17:34:16'),
(101, 2, 'Transaksi Masuk: 2467', '2026-04-08 17:34:41'),
(102, 2, 'Transaksi Keluar (Midtrans): 2467', '2026-04-08 17:35:45'),
(103, 2, 'Transaksi Keluar (Midtrans): 2467', '2026-04-08 17:36:21'),
(104, 2, 'Logout', '2026-04-08 17:36:43'),
(105, 3, 'Login - owner', '2026-04-08 17:36:51'),
(106, 3, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 17:36:56'),
(107, 3, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 17:37:04'),
(108, 3, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 17:37:11'),
(109, 3, 'Akses Rekap: 2026-04-01 - 2026-04-09', '2026-04-08 17:37:27'),
(110, 3, 'Logout', '2026-04-08 17:37:34'),
(111, 2, 'Login - petugas', '2026-04-08 17:37:45'),
(112, 2, 'Logout', '2026-04-08 17:38:57'),
(113, 4, 'Login - petugas', '2026-04-08 17:39:54'),
(114, 4, 'Logout', '2026-04-08 17:44:02'),
(115, 2, 'Login - petugas', '2026-04-08 17:44:14'),
(116, 2, 'Logout', '2026-04-08 17:45:07'),
(117, 3, 'Login - owner', '2026-04-08 17:45:25'),
(118, 3, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 17:45:30'),
(119, 3, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 17:47:58'),
(120, 3, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 17:48:18'),
(121, 3, 'Akses Rekap: 2026-04-08 - 2026-04-08', '2026-04-08 17:48:20'),
(122, 3, 'Logout', '2026-04-08 17:48:22'),
(123, 2, 'Login - petugas', '2026-04-08 17:48:31'),
(124, 2, 'Logout', '2026-04-08 17:49:37'),
(125, 3, 'Login - owner', '2026-04-08 17:49:50'),
(126, 3, 'Logout', '2026-04-08 17:49:54'),
(127, 1, 'Login - admin', '2026-04-08 17:50:04'),
(128, 1, 'Logout', '2026-04-08 17:50:24'),
(129, 2, 'Login - petugas', '2026-04-08 17:50:42'),
(130, 2, 'Logout', '2026-04-08 18:01:01'),
(131, 4, 'Login - petugas', '2026-04-08 18:01:05'),
(132, 4, 'Logout', '2026-04-08 18:01:39'),
(133, 2, 'Login - petugas', '2026-04-08 18:01:55');

-- --------------------------------------------------------

--
-- Table structure for table `tb_tarif`
--

CREATE TABLE `tb_tarif` (
  `id_tarif` int NOT NULL,
  `jenis_kendaraan` enum('motor','mobil','lainnya') DEFAULT NULL,
  `tarif_per_jam` decimal(10,0) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `tb_tarif`
--

INSERT INTO `tb_tarif` (`id_tarif`, `jenis_kendaraan`, `tarif_per_jam`) VALUES
(1, 'motor', 2000),
(2, 'mobil', 5000),
(3, 'lainnya', 30000),
(4, 'lainnya', 5000);

-- --------------------------------------------------------

--
-- Table structure for table `tb_transaksi`
--

CREATE TABLE `tb_transaksi` (
  `id_parkir` int NOT NULL,
  `id_kendaraan` int DEFAULT NULL,
  `waktu_masuk` datetime DEFAULT NULL,
  `waktu_keluar` datetime DEFAULT NULL,
  `id_tarif` int DEFAULT NULL,
  `durasi_jam` int DEFAULT NULL,
  `biaya_total` decimal(10,0) DEFAULT NULL,
  `status` enum('masuk','keluar') DEFAULT NULL,
  `id_user` int DEFAULT NULL,
  `id_area` int DEFAULT NULL,
  `midtrans_order_id` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `tb_transaksi`
--

INSERT INTO `tb_transaksi` (`id_parkir`, `id_kendaraan`, `waktu_masuk`, `waktu_keluar`, `id_tarif`, `durasi_jam`, `biaya_total`, `status`, `id_user`, `id_area`, `midtrans_order_id`) VALUES
(1, 1, '2026-04-08 10:24:48', '2026-04-08 10:25:29', 1, 1, 2000, 'keluar', 2, 1, 'PARKIR-1-1775618692'),
(2, 1, '2026-04-08 10:40:13', '2026-04-08 10:40:31', 1, 1, 2000, 'keluar', 2, 1, 'PARKIR-2-1775619616'),
(3, 1, '2026-04-08 10:55:22', '2026-04-08 10:55:41', 1, 1, 2000, 'keluar', 2, 1, 'PARKIR-3-1775620531'),
(4, 2, '2026-04-08 10:56:12', '2026-04-08 17:36:21', 1, 7, 14000, 'keluar', 2, 1, 'PARKIR-4-1775644556'),
(5, 3, '2026-04-08 15:09:45', '2026-04-08 15:11:51', 2, 1, 5000, 'keluar', 4, 3, NULL),
(6, 2, '2026-04-08 17:34:41', '2026-04-08 17:35:45', 1, 1, 2000, 'keluar', 2, 1, 'PARKIR-6-1775644532');

-- --------------------------------------------------------

--
-- Table structure for table `tb_user`
--

CREATE TABLE `tb_user` (
  `id_user` int NOT NULL,
  `nama_lengkap` varchar(50) DEFAULT NULL,
  `username` varchar(50) DEFAULT NULL,
  `password` varchar(100) DEFAULT NULL,
  `role` enum('admin','petugas','owner') DEFAULT NULL,
  `status_aktif` tinyint(1) DEFAULT '1',
  `id_area` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `tb_user`
--

INSERT INTO `tb_user` (`id_user`, `nama_lengkap`, `username`, `password`, `role`, `status_aktif`, `id_area`) VALUES
(1, 'Administrator', 'admin', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9', 'admin', 1, NULL),
(2, 'Petugas Parkir', 'petugas', '2dad904f71aa0dcf6ea1addaa084a5865ffe448e4d3f900668e1cc7e7b6153d7', 'petugas', 1, 1),
(3, 'Owner Parkir', 'owner', '43a0d17178a9d26c9e0fe9a74b0b45e38d32f27aed887a008a54bf6e033bf7b9', 'owner', 1, NULL),
(4, 'Anwar', 'anwar77', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'petugas', 1, 3),
(5, 'Jajat', 'jajat01', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'admin', 1, NULL),
(6, 'Yono', 'yons', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'owner', 1, NULL);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `tb_area_parkir`
--
ALTER TABLE `tb_area_parkir`
  ADD PRIMARY KEY (`id_area`);

--
-- Indexes for table `tb_kendaraan`
--
ALTER TABLE `tb_kendaraan`
  ADD PRIMARY KEY (`id_kendaraan`),
  ADD KEY `fk_kendaraan_user` (`id_user`);

--
-- Indexes for table `tb_log_aktivitas`
--
ALTER TABLE `tb_log_aktivitas`
  ADD PRIMARY KEY (`id_log`),
  ADD KEY `fk_log_user` (`id_user`);

--
-- Indexes for table `tb_tarif`
--
ALTER TABLE `tb_tarif`
  ADD PRIMARY KEY (`id_tarif`);

--
-- Indexes for table `tb_transaksi`
--
ALTER TABLE `tb_transaksi`
  ADD PRIMARY KEY (`id_parkir`),
  ADD KEY `fk_transaksi_kendaraan` (`id_kendaraan`),
  ADD KEY `fk_transaksi_tarif` (`id_tarif`),
  ADD KEY `fk_transaksi_user` (`id_user`),
  ADD KEY `fk_transaksi_area` (`id_area`);

--
-- Indexes for table `tb_user`
--
ALTER TABLE `tb_user`
  ADD PRIMARY KEY (`id_user`),
  ADD UNIQUE KEY `username` (`username`),
  ADD KEY `fk_user_area` (`id_area`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `tb_area_parkir`
--
ALTER TABLE `tb_area_parkir`
  MODIFY `id_area` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `tb_kendaraan`
--
ALTER TABLE `tb_kendaraan`
  MODIFY `id_kendaraan` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `tb_log_aktivitas`
--
ALTER TABLE `tb_log_aktivitas`
  MODIFY `id_log` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=134;

--
-- AUTO_INCREMENT for table `tb_tarif`
--
ALTER TABLE `tb_tarif`
  MODIFY `id_tarif` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `tb_transaksi`
--
ALTER TABLE `tb_transaksi`
  MODIFY `id_parkir` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `tb_user`
--
ALTER TABLE `tb_user`
  MODIFY `id_user` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `tb_kendaraan`
--
ALTER TABLE `tb_kendaraan`
  ADD CONSTRAINT `fk_kendaraan_user` FOREIGN KEY (`id_user`) REFERENCES `tb_user` (`id_user`) ON DELETE SET NULL ON UPDATE CASCADE;

--
-- Constraints for table `tb_log_aktivitas`
--
ALTER TABLE `tb_log_aktivitas`
  ADD CONSTRAINT `fk_log_user` FOREIGN KEY (`id_user`) REFERENCES `tb_user` (`id_user`) ON UPDATE CASCADE;

--
-- Constraints for table `tb_transaksi`
--
ALTER TABLE `tb_transaksi`
  ADD CONSTRAINT `fk_transaksi_area` FOREIGN KEY (`id_area`) REFERENCES `tb_area_parkir` (`id_area`) ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_transaksi_kendaraan` FOREIGN KEY (`id_kendaraan`) REFERENCES `tb_kendaraan` (`id_kendaraan`) ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_transaksi_tarif` FOREIGN KEY (`id_tarif`) REFERENCES `tb_tarif` (`id_tarif`) ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_transaksi_user` FOREIGN KEY (`id_user`) REFERENCES `tb_user` (`id_user`) ON UPDATE CASCADE;

--
-- Constraints for table `tb_user`
--
ALTER TABLE `tb_user`
  ADD CONSTRAINT `fk_user_area` FOREIGN KEY (`id_area`) REFERENCES `tb_area_parkir` (`id_area`) ON DELETE SET NULL ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
