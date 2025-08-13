<?php
session_start();
include_once 'includes/auth_check.php';
verificarLogin(); // Proteger a página
$usuario = obterUsuarioLogado();

$page_title = "Biblioteca Virtual - Módulos";
$additional_css = ['bot.css'];
include_once 'includes/header.php';
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    
</body>
</html>