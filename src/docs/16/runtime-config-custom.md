<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>20.16. Options personnalisées</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="runtime-config-preset.html" title="20.15. Options préconfigurées" /><link rel="next" href="runtime-config-developer.html" title="20.17. Options pour les développeurs" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Options personnalisées</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="runtime-config-preset.html" title="20.15. Options préconfigurées">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="runtime-config-developer.html" title="20.17. Options pour les développeurs">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">20.15. Options préconfigurées </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 20.17. Options pour les développeurs</td></tr></table></div><div class="sect1" id="RUNTIME-CONFIG-CUSTOM"><div class="titlepage"><div><div><h2 class="title" style="clear: both">20.16. Options personnalisées <a href="#RUNTIME-CONFIG-CUSTOM" class="id_link">#</a></h2></div></div></div><p>
    Cette fonctionnalité a été conçue pour permettre l'ajout de paramètres
    habituellement inconnus de <span class="productname">PostgreSQL</span>
    par des modules complémentaires (comme les langages procéduraux).
    Cela permet de configurer ces extensions de façon standard.
   </p><p>
    Les options personnalisées ont des noms en deux parties : un nom
    d'extension, suivi d'un point, suivi du nom du paramètre, tout comme les
    noms qualifiés en SQL. Voici un exemple :
    <code class="literal">plpgsql.variable_conflict</code>.
   </p><p>
    Comme les options personnalisées peuvent avoir besoin d'être configurées par
    des processus qui n'ont pas chargé le module d'extension associé,
    <span class="productname">PostgreSQL</span> acceptera une configuration pour tout
    paramètre ayant un nom en deux parties. Ces variables sont traitées comme
    des espaces réservés et n'ont pas de fonction tant que le module qui les
    définit n'est pas chargé. Quand un module d'extension est chargé, il ajoute
    ses définitions de variables, et convertit les valeurs déjà initialisées
    suivant leur définition. S'il existe des variables non reconnues dont le nom
    commence par son nom d'extension, des avertissements sont envoyés et ces
    variables sont supprimées.
   </p></div></div></body></html>