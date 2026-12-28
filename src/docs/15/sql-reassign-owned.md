---
title: "REASSIGN OWNED"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">REASSIGN OWNED</span><div class="supported-versions">Supported Versions: <a href="../18/sql-reassign-owned.html">18</a> / <a href="../17/sql-reassign-owned.html">17</a> / <a href="../16/sql-reassign-owned.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-prepare-transaction.html" title="PREPARE TRANSACTION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> PREPARE TRANSACTION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-reassign-owned.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-refreshmaterializedview.html" title="REFRESH MATERIALIZED VIEW">REFRESH MATERIALIZED VIEW <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-REASSIGN-OWNED"></a><div class="titlepage"></div><a id="id-1.9.3.161.1" class="indexterm"></a></div>

## <span class="refentrytitle">REASSIGN OWNED</span>

<div class="pgContent"><p>REASSIGN OWNED — Modifier le propriétaire de tous les objets de la base appartenant
   à un rôle spécifique</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
REASSIGN OWNED BY { <em class="replaceable"><code>ancien_rôle</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER } [, ...]
               TO { <em class="replaceable"><code>nouveau_rôle</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
  </pre></div>

## Description { id="id-1.9.3.161.5" }

<div class="pgContent"><p>
   <code class="command">REASSIGN OWNED</code> demande au système de changer le
   propriétaire certains objets de la base. Les objets appartenant à l'un des
   <em class="replaceable"><code>old_role</code></em> auront ensuite comme
   propriétaire <em class="replaceable"><code>new_role</code></em>.
  </p></div>

## Paramètres { id="id-1.9.3.161.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>ancien_rôle</code></em></span></dt><dd><p>
      Le nom d'un rôle. Tous les objets de la base à l'intérieur de la base
      de connexion et tous les objets partagés (bases de données, tablespaces),
      dont le rôle est propriétaire, seront la propriété de <em class="replaceable"><code>nouveau_rôle</code></em>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_rôle</code></em></span></dt><dd><p>
      Le nom du rôle qui sera le nouveau propriétaire des objets affectés.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.161.7" }

<div class="pgContent"><p>
   <code class="command">REASSIGN OWNED</code> est souvent utilisé pour préparer à la
   suppression de un ou plusieurs rôles. Comme <code class="command">REASSIGN
    OWNED</code> n'affecte pas les objets des autres bases, il est généralement
   nécessaire d'exécuter cette commande
   pour chaque base contenant des objets dont le rôle à supprimer est
   propriétaire.
  </p><p>
   <code class="command">REASSIGN OWNED</code> nécessite des droits sur le rôle source
   et sur le rôle cible.
  </p><p>
   La commande <a class="link" href="sql-drop-owned.html" title="DROP OWNED"><code class="command">DROP OWNED</code></a>
   est une alternative qui
   supprime tous les objets de la base possédés par un ou plusieurs rôles.
  </p><p>
   La commande <code class="command">REASSIGN OWNED</code> ne modifie pas les droits
   donnés aux <em class="replaceable"><code>ancien_rôle</code></em> pour
   les objets dont il n'est pas propriétaire. De même, elle ne modifie pas
   les droits par défaut ajoutés avec <code class="command">ALTER DEFAULT
    PRIVILEGES</code>. Utilisez <code class="command">DROP OWNED</code> pour supprimer
   ces droits.
  </p><p>
   Voir <a class="xref" href="role-removal.html" title="22.4. Supprimer des rôles">Section 22.4</a> pour plus de détails.
  </p></div>

## Compatibilité { id="id-1.9.3.161.8" }

<div class="pgContent"><p>
   L'instruction <code class="command">REASSIGN OWNED</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.161.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-drop-owned.html" title="DROP OWNED"><span class="refentrytitle">DROP OWNED</span></a>, <a class="xref" href="sql-droprole.html" title="DROP ROLE"><span class="refentrytitle">DROP ROLE</span></a>, <a class="xref" href="sql-alterdatabase.html" title="ALTER DATABASE"><span class="refentrytitle">ALTER DATABASE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-prepare-transaction.html" title="PREPARE TRANSACTION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> PREPARE TRANSACTION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-reassign-owned.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-refreshmaterializedview.html" title="REFRESH MATERIALIZED VIEW">REFRESH MATERIALIZED VIEW <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sql-reassign-owned.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/reassign_owned.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
