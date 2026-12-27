---
title: "DROP USER MAPPING"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP USER MAPPING</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropusermapping.html">18</a> / <a href="../17/sql-dropusermapping.html">17</a> / <a href="../16/sql-dropusermapping.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropuser.html" title="DROP USER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropview.html" title="DROP VIEW">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP USER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP VIEW</td></tr></table></div><a id="SQL-DROPUSERMAPPING"></a><div class="titlepage"></div><a id="id-1.9.3.144.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP USER MAPPING</span>

<div class="pgContent"><p>DROP USER MAPPING — Supprimer une correspondance d'utilisateur pour un serveur
   distant</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP USER MAPPING [ IF EXISTS ] FOR { <em class="replaceable"><code>nom_utilisateur</code></em> | USER | CURRENT_ROLE | CURRENT_USER | PUBLIC } SERVER <em class="replaceable"><code>nom_serveur</code></em>
  </pre></div>

## Description { id="id-1.9.3.144.5" }

<div class="pgContent"><p>
   <code class="command">DROP USER MAPPING</code> supprime une correspondance
   d'utilisateur existant pour un serveur distant.
  </p><p>
   Le propriétaire d'un serveur distant peut supprimer les correspondances
   d'utilisateur pour ce serveur pour n'importe quel utilisateur. Par ailleurs,
   un utilisateur peut supprimer une correspondance d'utilisateur pour son
   propre nom d'utilisateur s'il a reçu le droit <code class="literal">USAGE</code> sur
   le serveur.
  </p></div>

## Paramètres { id="id-1.9.3.144.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne génère pas d'erreur si la correspondance d'utilisateur n'existe pas.
      Un avertissement est émis dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_utilisateur</code></em></span></dt><dd><p>
      Nom d'utilisateur de la correspondance.
      <code class="literal">CURRENT_ROLE</code>, <code class="literal">CURRENT_USER</code> et
      <code class="literal">USER</code> correspondent
      au nom de l'utilisateur courant. <code class="literal">PUBLIC</code> est utilisé
      pour correspondre à tous les noms d'utilisateurs présents et futurs du
      système.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_serveur</code></em></span></dt><dd><p>
      Nom du serveur de la correspondance d'utilisateur.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.144.7" }

<div class="pgContent"><p>
   Supprimer une correspondance d'utilisateur <code class="literal">bob</code>, sur le
   serveur <code class="literal">truc</code> si elle existe :
   </p><pre class="programlisting">
DROP USER MAPPING IF EXISTS FOR bob SERVER truc;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.144.8" }

<div class="pgContent"><p>
   <code class="command">DROP USER MAPPING</code> est conforme à la norme ISO/IEC 9075-9
   (SQL/MED). La clause <code class="literal">IF EXISTS</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.144.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createusermapping.html" title="CREATE USER MAPPING"><span class="refentrytitle">CREATE USER MAPPING</span></a>, <a class="xref" href="sql-alterusermapping.html" title="ALTER USER MAPPING"><span class="refentrytitle">ALTER USER MAPPING</span></a></span></div>
