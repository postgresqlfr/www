---
title: "42.12. Noms de procédure Tcl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Noms de procédure Tcl</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/pltcl-procnames.html">17</a> / <a href="../16/pltcl-procnames.html">16</a> / <a href="../15/pltcl-procnames.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-config.html" title="42.11. Configuration PL/Tcl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 42. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plperl.html" title="Chapitre 43. PL/Perl  --  Langage de procédures Perl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">42.11. Configuration PL/Tcl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 43. PL/Perl  --  Langage de procédures Perl</td></tr></table></div></div>

## 42\.12\. Noms de procédure Tcl { id="PLTCL-PROCNAMES" }

<div class="pgContent"><p>
   Avec <span class="productname">PostgreSQL</span>, le même nom de fonction peut être
   utilisé par plusieurs fonctions si les fonctions sont placées dans des
   schémas différents ou si le nombre d'arguments ou leurs types diffèrent.
   Néanmoins, Tcl requiert que les noms de procédure soient distincts. PL/Tcl
   gère ceci en incluant les noms des types des arguments dans le nom interne de
   la procédure Tcl, puis en y ajoutant l'identifiant de l'objet au nom. si
   nécessaire, pour le rendre différent des noms de toutes les fonctions déja
   chargées dans le même interpréteur Tcl. Du coup, les fonctions
   <span class="productname">PostgreSQL</span> avec un nom identique et des types
   d'arguments différents seront aussi des procédures Tcl différentes. Ceci ne
   concerne normalement pas le développeur PL/Tcl mais cela pourrait apparaître
   dans une session de débogage.
  </p><p>
   Pour cette raison mais aussi d'autres, une fonction PL/Tcl ne peut pas
   appeler une autre fonction directement (c'est-à-dire dans Tcl). Si vous avez
   besoin de le faire, vous devez passer par le SQL en utilisant une commande
   <code class="function">spi_exec</code> ou une autre commande de ce type.
  </p></div>
