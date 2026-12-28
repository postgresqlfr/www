---
title: "CREATE TABLESPACE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE TABLESPACE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createtablespace.html">18</a> / <a href="../17/sql-createtablespace.html">17</a> / <a href="../16/sql-createtablespace.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createtableas.html" title="CREATE TABLE AS"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE TABLE AS</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-createtablespace.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createtsconfig.html" title="CREATE TEXT SEARCH CONFIGURATION">CREATE TEXT SEARCH CONFIGURATION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATETABLESPACE"></a><div class="titlepage"></div><a id="id-1.9.3.87.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE TABLESPACE</span>

<div class="pgContent"><p>CREATE TABLESPACE — Définir un nouvel tablespace</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">+CREATE TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em>
    [ OWNER { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER } ]
    LOCATION '<em class="replaceable"><code>répertoire</code></em>'
    [ WITH ( <em class="replaceable"><code>option_tablespace</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] ) ]
  </pre></div>

## Description { id="id-1.9.3.87.5" }

<div class="pgContent"><p>
   <code class="command">CREATE TABLESPACE</code> enregistre un nouveau tablespace
   pour la grappe de bases de données. Le nom du tablespace doit être
   distinct du nom de tout autre tablespace de la grappe.
  </p><p>
   Un tablespace permet aux superutilisateurs de définir un nouvel
   emplacement sur le système de fichiers pour le stockage des fichiers de données
   contenant des objets de la base (comme les tables et les index).
  </p><p>
   Un utilisateur disposant des droits appropriés peut passer
   <em class="replaceable"><code>nom_tablespace</code></em> comme paramètre de
   <code class="command">CREATE DATABASE</code>, <code class="command">CREATE TABLE</code>,
   <code class="command">CREATE INDEX</code> ou <code class="command">ADD CONSTRAINT</code> pour que les fichiers
   de données de ces objets soient stockés à l'intérieur du tablespace
   spécifié.
  </p><div class="warning"><h3 class="title">Avertissement</h3><p>
    Un tablespace ne peut pas être utilisé indépendamment de l'instance dans
    laquelle il a été défini ; voir <a class="xref" href="manage-ag-tablespaces.html" title="23.6. Tablespaces">Section 23.6</a>.
   </p></div></div>

## Paramètres { id="id-1.9.3.87.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_tablespace</code></em></span></dt><dd><p>
      Le nom du tablespace à créer. Le nom ne peut pas commencer
      par <code class="literal">pg_</code>, de tels noms sont réservés pour les
      tablespaces système.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_utilisateur</code></em></span></dt><dd><p>
      Le nom de l'utilisateur, propriétaire du tablespace. En cas
      d'omission, il s'agit de l'utilisateur ayant exécuté la commande. Seuls
      les superutilisateurs peuvent créer des tablespaces mais ils peuvent
      en donner la propriété à des utilisateurs standard.
     </p></dd><dt><span class="term"><em class="replaceable"><code>répertoire</code></em></span></dt><dd><p>
      Le répertoire qui sera utilisé pour le tablespace. Le répertoire
      doit exister (<code class="command">CREATE TABLESPACE</code> ne le créera pas),
      doit être vide et doit appartenir à l'utilisateur système
      <span class="productname">PostgreSQL</span>. Le répertoire doit être spécifié par un
      chemin absolu.
     </p></dd><dt><span class="term"><em class="replaceable"><code>option_tablespace</code></em></span></dt><dd><p>
      Un paramètre à configurer ou réinitialiser pour un tablespace.
      Actuellement, les seuls paramètres disponibles sont
      <code class="varname">seq_page_cost</code> et <code class="varname">random_page_cost</code>,
      <code class="varname">effective_io_concurrency</code> et
      <code class="varname">maintenance_io_concurrency</code>. Configurer ces valeurs
      pour un tablespace particulier surchargera l'estimation habituelle de
      l'optimiseur pour le coût de lecture des pages provenant de tables
      stockées dans ce tablespace, ainsi que le comportement de lecture en
      avance de l'exécuteur, telle qu'établie par les paramètres de
      configuration du même nom (voir <a class="xref" href="runtime-config-query.html#GUC-SEQ-PAGE-COST">seq_page_cost</a>,
      <a class="xref" href="runtime-config-query.html#GUC-RANDOM-PAGE-COST">random_page_cost</a>, <a class="xref" href="runtime-config-resource.html#GUC-EFFECTIVE-IO-CONCURRENCY">effective_io_concurrency</a>, <a class="xref" href="runtime-config-resource.html#GUC-MAINTENANCE-IO-CONCURRENCY">maintenance_io_concurrency</a>). Ceci peut se révéler utile
      si un des tablespaces est situé sur un disque plus rapide ou plus lent
      que le reste du système d'entrées/sorties.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.87.7" }

<div class="pgContent"><p>
   Les tablespaces ne sont supportés que sur les systèmes gérant les
   liens symboliques.
  </p><p>
   <code class="command">CREATE TABLESPACE</code> ne peut pas être exécuté à l'intérieur
   d'un bloc de transactions.
  </p></div>

## Exemples { id="id-1.9.3.87.8" }

<div class="pgContent"><p>
   Pour créer un tablespace <code class="literal">dbspace</code> à l'emplacement
   <code class="literal">/data/dbs</code> du système de fichiers, créer d'abord
   le répertoire en utilisant les commandes du système d'exploitation
   et lui donner le propriétaire adéquat :
   </p><pre class="programlisting">
mkdir /data/dbs
chown postgres:postgres /data/dbs
   </pre><p>
   Puis passer la commande de création de tablespace dans
   <span class="productname">PostgreSQL</span>:
   </p></div>

```sql
CREATE TABLESPACE espace_base LOCATION '/data/dbs';
   
```

<div class="pgContent"><p>
  </p><p>
   Pour créer un tablespace appartenant à un autre utilisateur de base de
   données, utiliser une commande comme ceci :
   </p></div>

```sql
CREATE TABLESPACE espace_index OWNER genevieve LOCATION '/data/indexes';
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.87.9" }

<div class="pgContent"><p>
   <code class="command">CREATE TABLESPACE</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.87.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createdatabase.html" title="CREATE DATABASE"><span class="refentrytitle">CREATE DATABASE</span></a>, <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a>, <a class="xref" href="sql-createindex.html" title="CREATE INDEX"><span class="refentrytitle">CREATE INDEX</span></a>, <a class="xref" href="sql-droptablespace.html" title="DROP TABLESPACE"><span class="refentrytitle">DROP TABLESPACE</span></a>, <a class="xref" href="sql-altertablespace.html" title="ALTER TABLESPACE"><span class="refentrytitle">ALTER TABLESPACE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createtableas.html" title="CREATE TABLE AS"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE TABLE AS</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-createtablespace.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createtsconfig.html" title="CREATE TEXT SEARCH CONFIGURATION">CREATE TEXT SEARCH CONFIGURATION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sql-createtablespace.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_tablespace.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
