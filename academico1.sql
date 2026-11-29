-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 29-11-2026 a las 22:50:52
-- Versión del servidor: 10.4.28-MariaDB
-- Versión de PHP: 8.2.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `academico1`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `carreras`
--

CREATE TABLE `carreras` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `descripcion` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `carreras`
--

INSERT INTO `carreras` (`id`, `nombre`, `descripcion`) VALUES
(1, 'INFORMATICA', 'Carrera de sistemas y programacion, siete menciones.'),
(2, 'ESTADISTICA', 'Carrera de analisis de datos y calculos porcentual'),
(3, 'ECONOMIA', 'Carrera de calculo y analisis de economia.');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `estudiantes`
--

CREATE TABLE `estudiantes` (
  `id` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `apellido` varchar(80) NOT NULL,
  `correo` varchar(120) NOT NULL,
  `carrera_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `estudiantes`
--

INSERT INTO `estudiantes` (`id`, `nombre`, `apellido`, `correo`, `carrera_id`) VALUES
(2, 'Alexandra', 'Perez', 'alex@gmail.com', 3),
(3, 'Alejandro', 'Velazques', 'ale@gmail.com', 3),
(4, 'Yizel', 'Carlos', 'yiz@gmail.com', 1),
(5, 'Alison', 'Garcia', 'ali@gmail.com', 2),
(6, 'Daniela', 'Lima', 'dani@gmail.com', 2),
(7, 'Alan', 'Cocas', 'al@gmail.com', 2),
(8, 'Bryan', 'Garcia', 'bry@gmail.com', 3),
(9, 'Luz', 'Ticona', 'lu@gmail.com', 1),
(10, 'Richard', 'Mancilla', 'rich@gmail.com', 2),
(11, 'Ulises', 'Leon', 'tuli@gmail.com', 2),
(12, 'Jaqui', 'Cruz', 'jaqui@gmail.com', 3),
(13, 'Saul', 'Quispe', 'sa@gmail.com', 3),
(14, 'Angela', 'Gironda', 'angela@gmail.com', 1),
(15, 'Maria', 'Atahuichi', 'mar@gmail.com', 1),
(17, 'Luz Maria', 'Ticona Atahuichi', 'luzmari@gmail.com', 1),
(18, 'Marco', 'Mamani', 'marcos@gmail.com', 1),
(19, 'Marco', 'Mamani', 'marco@gmail.com', 1);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios`
--

CREATE TABLE `usuarios` (
  `id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `rol` enum('admin','editor') NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `usuarios`
--

INSERT INTO `usuarios` (`id`, `username`, `password_hash`, `rol`) VALUES
(1, 'admin', 'scrypt:32768:8:1$e6DAM1bdSPpZk9Ik$2e5719b079107323c1a3c49cc3b2f84d3449113175803251cd3188c4370367a79d6c24001ae2043b9bfb3cb31a9882714f285db272ca5f536ef9a4e72d099177', 'admin'),
(2, 'editor', 'scrypt:32768:8:1$9eFlF9rhjm5yccQC$f725a4c2724f0404dde2bd24d8b506b2ab3c6f0567c658bc3c4b6b6959cf239e00ef09d3562ccdb3d5466c8be4be07f45ff77b0a6fed2c0c1acdd24e0928abb2', 'editor');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `carreras`
--
ALTER TABLE `carreras`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indices de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `correo` (`correo`),
  ADD KEY `carrera_id` (`carrera_id`);

--
-- Indices de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `carreras`
--
ALTER TABLE `carreras`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD CONSTRAINT `estudiantes_ibfk_1` FOREIGN KEY (`carrera_id`) REFERENCES `carreras` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
