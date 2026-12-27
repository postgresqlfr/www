---
title: "42.12. Noms de procédure Tcl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Noms de procédure Tcl</span><div class="supported-versions">Supported Versions: <a href="../18/pltcl-procnames.html">18</a> / <strong>17</strong> / <a href="../16/pltcl-procnames.html">16</a> / <a href="../15/pltcl-procnames.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-config.html" title="42.11. Configuration PL/Tcl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 42. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plperl.html" title="Chapitre 43. PL/Perl  --  Langage de procédures Perl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">42.11. Configuration PL/Tcl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 43. PL/Perl  --  Langage de procédures Perl</td></tr></table></div></div>

## 42\.12\. Noms de procédure Tcl { id="PLTCL-PROCNAMES" }

<div class="pgContent"><p>
   Avec <span class="productname">PostgreSQL</span>, le même nom de fonction peut être
   utilisé par plusieurs fonctions tant que le nombre d'arguments ou leurs
   types diffèrent. Néanmoins, Tcl requiert que les noms de procédure soient
   distincts. PL/Tcl gère ceci en faisant en sorte que les noms de procédures
   Tcl internes contiennent l'identifiant de l'objet de la fonction depuis la
   table système <code class="structname">pg_proc</code>. Du coup, les fonctions
   <span class="productname">PostgreSQL</span> avec un nom identique et des types
   d'arguments différents seront aussi des procédures Tcl différentes. Ceci
   ne concerne normalement pas le développeur PL/Tcl mais cela pourrait
   apparaître dans une session de débogage.
  </p></div>
