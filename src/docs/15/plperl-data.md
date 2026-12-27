---
title: "45.2. Valeurs en PL/Perl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plperl.html">PL/Perl  --  Langage de procédures Perl</a></span> » <span class="breadcrumb-node">Valeurs en PL/Perl</span><div class="supported-versions">Supported Versions: <a href="../18/plperl-data.html">18</a> / <a href="../17/plperl-data.html">17</a> / <a href="../16/plperl-data.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plperl-funcs.html" title="45.1. Fonctions et arguments PL/Perl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plperl.html" title="Chapitre 45. PL/Perl  --  Langage de procédures Perl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plperl-builtins.html" title="45.3. Fonctions incluses">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">45.1. Fonctions et arguments PL/Perl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 45.3. Fonctions incluses</td></tr></table></div></div>

## 45\.2\. Valeurs en PL/Perl { id="PLPERL-DATA" }

<div class="pgContent"><p>
   Les valeurs des arguments fournis au code d'une fonction PL/Perl sont
   simplement les arguments d'entrée convertis en tant que texte (comme s'ils
   avaient été affichés par une commande <code class="command">SELECT</code>).
   Inversement, les commandes <code class="function">return</code> et <code class="function">return_next</code>
   accepteront toute chaîne qui a un format d'entrée acceptable
   pour le type de retour déclaré de la fonction.
  </p><p>
   Si ce comportement n'est pas convenable pour une utilisation particulière,
   il peut être amélioré en ajoutant une transformation comme cela a déjà été
   illustré pour les valeurs de type <code class="type">bool</code>. Plusieurs exemples de
   modules de transformation sont inclus dans la distribution
   <span class="productname">PostgreSQL</span>.
  </p></div>
