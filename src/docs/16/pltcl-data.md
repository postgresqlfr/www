---
title: "44.3. Valeurs des données avec PL/Tcl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Valeurs des données avec PL/Tcl</span><div class="supported-versions">Supported Versions: <a href="../18/pltcl-data.html">18</a> / <a href="../17/pltcl-data.html">17</a> / <strong>16</strong> / <a href="../15/pltcl-data.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-functions.html" title="44.2. Fonctions et arguments PL/Tcl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pltcl-global.html" title="44.4. Données globales avec PL/Tcl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.2. Fonctions et arguments PL/Tcl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.4. Données globales avec PL/Tcl</td></tr></table></div></div>

## 44\.3\. Valeurs des données avec PL/Tcl { id="PLTCL-DATA" }

<div class="pgContent"><p>
   Les valeurs des arguments fournies au code d'une fonction PL/Tcl sont
   simplement les arguments en entrée convertis au format texte (comme s'ils
   avaient été affichés par une instruction <code class="command">SELECT</code>).  Les
   commandes <code class="literal">return</code> et <code class="literal">return_next</code>
   accepteront toute chaîne qui est un format d'entrée acceptable pour le type
   de résultat déclaré pour la fonction, ou pour la colonne spécifiée d'un type
   de retour composite.
  </p></div>
