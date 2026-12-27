---
title: "20.16. Options personnalisées"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Options personnalisées</span><div class="supported-versions">Supported Versions: <a href="../18/runtime-config-custom.html">18</a> / <a href="../17/runtime-config-custom.html">17</a> / <strong>16</strong> / <a href="../15/runtime-config-custom.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="runtime-config-preset.html" title="20.15. Options préconfigurées">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="runtime-config-developer.html" title="20.17. Options pour les développeurs">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">20.15. Options préconfigurées </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 20.17. Options pour les développeurs</td></tr></table></div></div>

## 20\.16\. Options personnalisées { id="RUNTIME-CONFIG-CUSTOM" }

<div class="pgContent"><p>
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
   </p></div>
