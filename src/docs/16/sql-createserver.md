---
title: "CREATE SERVER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE SERVER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createserver.html">18</a> / <a href="../17/sql-createserver.html">17</a> / <strong>16</strong> / <a href="../15/sql-createserver.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createsequence.html" title="CREATE SEQUENCE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE SEQUENCE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-createserver.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createstatistics.html" title="CREATE STATISTICS">CREATE STATISTICS <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATESERVER"></a><div class="titlepage"></div><a id="id-1.9.3.82.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE SERVER</span>

<div class="pgContent"><p>CREATE SERVER — Définir un nouveau serveur distant</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CREATE SERVER [ IF NOT EXISTS ] <em class="replaceable"><code>nom_serveur</code></em> [ TYPE '<em class="replaceable"><code>type_serveur</code></em>' ] [ VERSION '<em class="replaceable"><code>version_serveur</code></em>' ]
    FOREIGN DATA WRAPPER <em class="replaceable"><code>nom_fdw</code></em>
    [ OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ... ] ) ]
  </pre></div>

## Description { id="id-1.9.3.82.5" }

<div class="pgContent"><p>
   <code class="command">CREATE SERVER</code> définit un nouveau serveur de données
   distantes. L'utilisateur qui définit le serveur devient son propriétaire.
  </p><p>
   Un serveur distant englobe typiquement des informations de connexion qu'un
   wrapper de données distantes utilise pour accéder à une ressource externe
   de données. Des informations de connexions supplémentaires spécifiques à
   l'utilisateur pourraient être fournies par l'intermédiaire des correspondances
   d'utilisateur.
  </p><p>
   Le nom du serveur doit être unique dans la base de données.
  </p><p>
   La création d'un serveur nécessite d'avoir le droit <code class="literal">USAGE</code>
   sur le wrapper de données distant qui est utilisé.
  </p></div>

## Paramètres { id="id-1.9.3.82.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Ne renvoie pas d'erreur si un serveur du même nom existe déjà.
      Une note est affichée dans ce cas.  Veuillez noter qu'il n'y a aucune
      garantie que le serveur existant ait quoi que ce soit à voir avec celui
      qui aurait été créé.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_serveur</code></em></span></dt><dd><p>
      Nom du serveur de données distant qui sera créé.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_serveur</code></em></span></dt><dd><p>
      Type de serveur (optionnel), potentiellement utile pour les wrappers de
      données distantes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>version_serveur</code></em></span></dt><dd><p>
      Version du serveur (optionnel), potentiellement utile pour les wrappers de
      données distantes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_fdw</code></em></span></dt><dd><p>
      Nom du wrapper de données distantes qui gère le serveur.
     </p></dd><dt><span class="term"><code class="literal">OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ... ] )</code></span></dt><dd><p>
      Cette clause spécifie les options pour le serveur. Typiquement, les
      options définissent les détails de connexion au serveur, mais les noms et
      valeurs réelles dépendent du wrapper de données distantes du serveur.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.82.7" }

<div class="pgContent"><p>
   Lors de l'utilisation du module <a class="xref" href="dblink.html" title="F.12. dblink -- se connecter à d'autres bases de données PostgreSQL">dblink</a>, le nom du serveur
   distant peut être utilisé comme argument de la fonction <a class="xref" href="contrib-dblink-connect.html" title="dblink_connect"><span class="refentrytitle">dblink_connect</span></a> pour indiquer les paramètres de connexion.
   Il est nécessaire de disposer du droit <code class="literal">USAGE</code> sur le
   serveur distant pour être capable de l'utiliser de cette façon.
  </p><p>
   Si le serveur distant accepte d'envoyer le tri, il est essentiel que l'ordre
   de tri soit identique au serveur local.
  </p></div>

## Exemples { id="id-1.9.3.82.8" }

<div class="pgContent"><p>
   Créer un serveur <code class="literal">monserveur</code> qui utilise le wrapper de
   données distantes <code class="literal">postgres_fdw</code> :
   </p></div>

```sql
CREATE SERVER monserver FOREIGN DATA WRAPPER postgres_fdw OPTIONS (host 'truc', dbname 'trucdb', port '5432');
   
```

<div class="pgContent"><p>
   Voir <a class="xref" href="postgres-fdw.html" title="F.38. postgres_fdw -- accéder à des données enregistrées dans des serveurs PostgreSQL externes">postgres_fdw</a> pour plus de détails.
  </p><p>
   Créer un serveur <code class="literal">monserveur</code> qui utilise le wrapper de
   données distantes <code class="literal">pgsql</code> :
   </p></div>

```sql
CREATE SERVER monserveur FOREIGN DATA WRAPPER pgsql OPTIONS (host 'truc', dbname 'trucdb', port '5432');
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.82.9" }

<div class="pgContent"><p>
   <code class="command">CREATE SERVER</code> est conforme à ISO/IEC 9075-9 (SQL/MED).
  </p></div>

## Voir aussi { id="id-1.9.3.82.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterserver.html" title="ALTER SERVER"><span class="refentrytitle">ALTER SERVER</span></a>, <a class="xref" href="sql-dropserver.html" title="DROP SERVER"><span class="refentrytitle">DROP SERVER</span></a>, <a class="xref" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER"><span class="refentrytitle">CREATE FOREIGN DATA WRAPPER</span></a>, <a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a>, <a class="xref" href="sql-createusermapping.html" title="CREATE USER MAPPING"><span class="refentrytitle">CREATE USER MAPPING</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createsequence.html" title="CREATE SEQUENCE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE SEQUENCE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-createserver.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createstatistics.html" title="CREATE STATISTICS">CREATE STATISTICS <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-createserver.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_server.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
