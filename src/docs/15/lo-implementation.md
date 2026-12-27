---
title: "35.2. Fonctionnalités de l'implantation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="largeobjects.html">Large Objects</a></span> » <span class="breadcrumb-node">Fonctionnalités de l'implantation</span><div class="supported-versions">Supported Versions: <a href="../18/lo-implementation.html">18</a> / <a href="../17/lo-implementation.html">17</a> / <a href="../16/lo-implementation.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="lo-intro.html" title="35.1. Introduction">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="largeobjects.html" title="Chapitre 35. Large Objects">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="lo-interfaces.html" title="35.3. Interfaces client">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">35.1. Introduction </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 35.3. Interfaces client</td></tr></table></div></div>

## 35\.2\. Fonctionnalités de l'implantation { id="LO-IMPLEMENTATION" }

<div class="pgContent"><p>
   L'implantation des « Large Objects » les divise en <span class="quote">« <span class="quote">morceaux</span> »</span>
   (<span class="foreignphrase"><em class="foreignphrase">chunks</em></span> dans la version originale) stockés
   dans les lignes de la base de données. Un index B-tree garantit des
   recherches rapides sur le numéro du morceau lors d'accès aléatoires en
   lecture et écriture.
  </p><p>
   Les morceaux enregistrés pour un « Large Object » n'ont pas
   besoin d'être contigües. Par exemple, si une application ouvre un
   nouveau « Large Object », recherche la position 1000000, et y écrit
   quelques octets, cela ne résulte pas en l'allocation de 1000000 octets de
   stockage, mais seulement les morceaux couvrant les octets de données
   écrites. Néanmoins, une opération de lecture lira des zéros pour tous les
   emplacements non alloués précédant le dernier morceau existant. Cela
   correspond au comportement habituel des fichiers <span class="quote">« <span class="quote">peu
   alloués</span> »</span> dans les systèmes de fichiers <acronym class="acronym">Unix</acronym>.
  </p><p>
   À partir de <span class="productname">PostgreSQL</span> 9.0, les « Large
   Objects » ont un propriétaire et un ensemble de droits d'accès pouvant
   être gérés en utilisant les commandes <a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle" id="SQL-GRANT-TITLE">GRANT</span></a> et <a class="xref" href="sql-revoke.html" title="REVOKE"><span class="refentrytitle">REVOKE</span></a>. Les droits <code class="literal">SELECT</code> sont requis
   pour lire un « Large Object », et les droits
   <code class="literal">UPDATE</code> sont requis pour écrire ou tronquer. Seul le
   propriétaire du « Large Object » ou un superutilisateur peut supprimer,
   ajouter un commentaire ou modifier le propriétaire d'un « Large
   Object ». Pour ajuster le comportement en vue de la compatibilité
   avec les anciennes versions, voir le paramètre <a class="xref" href="runtime-config-compatible.html#GUC-LO-COMPAT-PRIVILEGES">lo_compat_privileges</a>.
  </p></div>
