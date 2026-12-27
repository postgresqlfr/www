---
title: "ALTER GROUP"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER GROUP</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altergroup.html">18</a> / <a href="../17/sql-altergroup.html">17</a> / <strong>16</strong> / <a href="../15/sql-altergroup.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterfunction.html" title="ALTER FUNCTION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterindex.html" title="ALTER INDEX">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER FUNCTION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER INDEX</td></tr></table></div><a id="SQL-ALTERGROUP"></a><div class="titlepage"></div><a id="id-1.9.3.15.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER GROUP</span>

<div class="pgContent"><p>ALTER GROUP — Modifier le nom d'un rôle ou la liste de ses membres</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ALTER GROUP <em class="replaceable"><code>spécification_role</code></em> ADD USER <em class="replaceable"><code>nom_utilisateur</code></em> [, ... ]
ALTER GROUP <em class="replaceable"><code>spécification_role</code></em> DROP USER <em class="replaceable"><code>nom_utilisateur</code></em> [, ... ]

<span class="phrase">où <em class="replaceable"><code>spécification_role</code></em> peut
valoir :</span>

    <em class="replaceable"><code>nom_rôle</code></em>
  | CURRENT_ROLE
  | CURRENT_USER
  | SESSION_USER

ALTER GROUP <em class="replaceable"><code>nom_groupe</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
  </pre></div>

## Description { id="id-1.9.3.15.5" }

<div class="pgContent"><p>
   <code class="command">ALTER GROUP</code> modifie les attributs d'un groupe
   d'utilisateurs Cette commande est obsolète, mais toujours acceptée pour des
   raisons de compatibilité ascendante. Les groupes (et les utilisateurs) ont
   été remplacés par le concept plus général de rôles.
  </p><p>
   Les deux premières formes ajoutent des utilisateurs à un groupe ou en
   suppriment. Tout rôle peut être ici <span class="quote">« <span class="quote">utilisateur</span> »</span> ou
   <span class="quote">« <span class="quote">groupe</span> »</span>. Ces variantes sont réellement équivalentes à la
   promotion ou la révocation de l'appartenance au rôle nommé
   <span class="quote">« <span class="quote">groupe</span> »</span> ; il est donc préférable d'utiliser <a class="link" href="sql-grant.html" title="GRANT"><code class="command">GRANT</code></a> et <a class="link" href="sql-revoke.html" title="REVOKE"><code class="command">REVOKE</code></a> pour le faire. Notez
   que <code class="command">GRANT</code> et <code class="command">REVOKE</code> ont des options supplémentaires qui ne sont pas disponibles avec cette commande, telles que
   la possibilité de donner ou retirer <code class="literal">ADMIN OPTION</code>, et la
   possibilité d'indiquer le donneur.
  </p><p>
   La troisième forme change le nom du groupe. Elle est strictement équivalente
   au renommage du rôle par <a class="link" href="sql-alterrole.html" title="ALTER ROLE"><code class="command">ALTER
   ROLE</code></a>.
  </p></div>

## Paramètres { id="id-1.9.3.15.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_groupe</code></em></span></dt><dd><p>
      Le nom du groupe (rôle) à modifier.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_utilisateur</code></em></span></dt><dd><p>
      Les utilisateurs (rôles) à ajouter au groupe ou à en enlever. Les
      utilisateurs doivent préalablement exister ; <code class="command">ALTER
      GROUP</code> ne crée pas et ne détruit pas d'utilisateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom du groupe.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.15.7" }

<div class="pgContent"><p>
   Ajouter des utilisateurs à un groupe :

   </p><pre class="programlisting">ALTER GROUP staff ADD USER karl, john;
   </pre><p>

   Supprimer des utilisateurs d'un groupe :

   </p><pre class="programlisting">ALTER GROUP workers DROP USER beth;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.15.8" }

<div class="pgContent"><p>
   Il n'existe pas de relation <code class="command">ALTER GROUP</code> en SQL standard.
  </p></div>

## Voir aussi { id="id-1.9.3.15.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle" id="SQL-GRANT-TITLE">GRANT</span></a>, <a class="xref" href="sql-revoke.html" title="REVOKE"><span class="refentrytitle">REVOKE</span></a>, <a class="xref" href="sql-alterrole.html" title="ALTER ROLE"><span class="refentrytitle">ALTER ROLE</span></a></span></div>
