---
title: "44.12. Noms de procédure Tcl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Noms de procédure Tcl</span><div class="supported-versions">Supported Versions: <a href="../18/pltcl-procnames.html">18</a> / <a href="../17/pltcl-procnames.html">17</a> / <a href="../16/pltcl-procnames.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-config.html" title="44.11. Configuration PL/Tcl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plperl.html" title="Chapitre 45. PL/Perl  --  Langage de procédures Perl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.11. Configuration PL/Tcl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 45. PL/Perl  --  Langage de procédures Perl</td></tr></table></div></div>

## 44\.12\. Noms de procédure Tcl { id="PLTCL-PROCNAMES" }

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
