---
title: "ALTER RULE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER RULE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterrule.html">18</a> / <strong>17</strong> / <a href="../16/sql-alterrule.html">16</a> / <a href="../15/sql-alterrule.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterroutine.html" title="ALTER ROUTINE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterschema.html" title="ALTER SCHEMA">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER ROUTINE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER SCHEMA</td></tr></table></div><a id="SQL-ALTERRULE"></a><div class="titlepage"></div><a id="id-1.9.3.28.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER RULE</span>

<div class="pgContent"><p>ALTER RULE — modifier la définition d'une règle</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER RULE <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>nom_table</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
  </pre></div>

## Description { id="id-1.9.3.28.5" }

<div class="pgContent"><p>
   <code class="command">ALTER RULE</code> modifie les propriétés d'une règle existante.
   Actuellement, la seule action disponible est de modifier le nom de la règle.
  </p><p>
   Pour utiliser <code class="command">ALTER RULE</code>, vous devez être le propriétaire
   de la table ou de la vue sur laquelle s'applique la règle.
  </p></div>

## Paramètres { id="id-1.9.3.28.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une règle existante à modifier.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom (potentiellement qualifié du schéma) de la table ou de la vue sur
      laquelle s'applique la règle.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la règle.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.28.7" }

<div class="pgContent"><p>
   Renommer une règle existante :
   </p><pre class="programlisting">
ALTER RULE tout_notifier ON emp RENAME TO notifie_moi;
   </pre></div>

## Compatibilité { id="id-1.9.3.28.8" }

<div class="pgContent"><p>
   <code class="command">ALTER RULE</code> est une extension de
   <span class="productname">PostgreSQL</span>, comme tout le système de réécriture
   des requêtes.
  </p></div>

## Voir aussi { id="id-1.9.3.28.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createrule.html" title="CREATE RULE"><span class="refentrytitle">CREATE RULE</span></a>, <a class="xref" href="sql-droprule.html" title="DROP RULE"><span class="refentrytitle">DROP RULE</span></a></span></div>
