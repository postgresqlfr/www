---
title: "CREATE MATERIALIZED VIEW"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE MATERIALIZED VIEW</span><div class="supported-versions">Supported Versions: <a href="../18/sql-creatematerializedview.html">18</a> / <strong>17</strong> / <a href="../16/sql-creatematerializedview.html">16</a> / <a href="../15/sql-creatematerializedview.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createlanguage.html" title="CREATE LANGUAGE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE LANGUAGE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-creatematerializedview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createoperator.html" title="CREATE OPERATOR">CREATE OPERATOR <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATEMATERIALIZEDVIEW"></a><div class="titlepage"></div><a id="id-1.9.3.71.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE MATERIALIZED VIEW</span>

<div class="pgContent"><p>CREATE MATERIALIZED VIEW — définir une nouvelle vue matérialisée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CREATE MATERIALIZED VIEW [ IF NOT EXISTS ] <em class="replaceable"><code>nom_table</code></em>
    [ (<em class="replaceable"><code>nom_colonne</code></em> [, ...] ) ]
    [ USING <em class="replaceable"><code>méthode</code></em> ]
    [ WITH ( <em class="replaceable"><code>paramètre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] ) ]
    [ TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em> ]
    AS <em class="replaceable"><code>requête</code></em>
    [ WITH [ NO ] DATA ]
  </pre></div>

## Description { id="id-1.9.3.71.5" }

<div class="pgContent"><p>
   <code class="command">CREATE MATERIALIZED VIEW</code> définit une vue matérialisée à
   partir d'une requête. La requête est exécutée et utilisée pour peupler la
   vue à l'exécution de la commande (sauf si la clause <code class="command">WITH NO DATA</code>
   est utilisé) et peut être rafraichi plus tard en utilisant <code class="command">REFRESH
   MATERIALIZED VIEW</code>.
  </p><p>
   <code class="command">CREATE MATERIALIZED VIEW</code> est similaire à
   <code class="command">CREATE TABLE AS</code>, sauf qu'il se rappelle aussi de la
   requête utilisée pour initialiser la vue pour qu'elle puisse être
   rafraichie à la demande. Une vue matérialisée a plusieurs propriétés
   communes avec une table mais il n'y a pas de support pour les vues
   matérialisées temporaires.
  </p><p>
   <code class="command">CREATE MATERIALIZED VIEW</code> nécessite le droit
   <code class="literal">CREATE</code> sur le schéma utilisé par la vue matérialisée.
  </p></div>

## Paramètres { id="id-1.9.3.71.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Ne renvoie pas une erreur si une vue matérialisée portant le même nom
      existe déjà. Un message d'avertissement est renvoyé dans ce cas. Notez
      qu'il n'y a aucune garantie que la vue matérialisée existante ressemble
      à celle qui aurait dû être créée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom de la vue matérialisée (potentiellement qualifié du schéma) à
      créer.  Le nom doit être distinct du nom des autres relations (table,
      séquence, index, vue, vue matérialisée, ou table externe) du même schéma.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Le nom d'une colonne dans la nouvelle vue matérialisée. Si les noms des
      colonnes ne sont pas fournis, ils sont pris des noms de colonne en sortie
      de la requête.
     </p></dd><dt><span class="term"><code class="literal">USING <em class="replaceable"><code>méthode</code></em></code></span></dt><dd><p>
      Cette clause optionnelle indique la méthode d'accès à la table à utiliser
      pour stocker le contenu de la nouvelle vue matérialisée ; la méthode doit être
      une méthode d'accès de type <code class="literal">TABLE</code>. Voir <a class="xref" href="tableam.html" title="Chapitre 61. Définition de l'interface des méthodes d'accès aux tables">Chapitre 61</a> pour plus d'informations. Si cette option n'est pas spécifiée,
      la méthode d'accès par défaut à la table est choisie pour la nouvelle vue
      matérialisée. Voir <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TABLE-ACCESS-METHOD">default_table_access_method</a>
      pour plus d'informations.
     </p></dd><dt><span class="term"><code class="literal">WITH ( <em class="replaceable"><code>paramètre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )</code></span></dt><dd><p>
      Cette clause indique les paramètres de stockage optionnels pour la nouvelle
      vue matérialisée ; voir <a class="xref" href="sql-createtable.html#SQL-CREATETABLE-STORAGE-PARAMETERS" title="Paramètres de stockage">Paramètres de stockage</a>
      dans la documentation de <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour plus
      d'informations. Tous les paramètres acceptés par <code class="literal">CREATE
      TABLE</code> sont aussi acceptés par <code class="literal">CREATE
      MATERIALIZED VIEW</code>.
      Voir <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour plus d'informations.
     </p></dd><dt><span class="term"><code class="literal">TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em></code></span></dt><dd><p>
      <em class="replaceable"><code>nom_tablespace</code></em> est le nom du
      tablespace dans lequel la nouvelle vue matérialisée sera créée. S'il
      n'est pas indiqué, <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TABLESPACE">default_tablespace</a> est consulté.
     </p></dd><dt><span class="term"><em class="replaceable"><code>query</code></em></span></dt><dd><p>
      Une commande <a class="link" href="sql-select.html" title="SELECT"><code class="command">SELECT</code></a>,
      <a class="link" href="sql-select.html#SQL-TABLE" title="Commande TABLE"><code class="command">TABLE</code></a>,
      ou <a class="link" href="sql-values.html" title="VALUES"><code class="command">VALUES</code></a>.
      Cette requête sera exécutée dans une opération restreinte au niveau
      sécurité. En particulier, les appels aux fonctions qui elles-même
      créent des tables temporaires échoueront. De plus, pendant que la requête
      est en cours d'exécution, le <a class="xref" href="runtime-config-client.html#GUC-SEARCH-PATH">search_path</a> est modifié
      temporairement en <code class="literal">pg_catalog, pg_temp</code>.
     </p></dd><dt><span class="term"><code class="literal">WITH [ NO ] DATA</code></span></dt><dd><p>
      Cette clause indique si la vue matérialisée doit être peuplée ou non lors
      de sa création. Si elle ne l'est pas, la vue matérialisée sera marquée
      comme non parcourable et ne pourra pas être lu jusqu'à ce que
      <code class="command">REFRESH MATERIALIZED VIEW</code> soit utilisé.
     </p></dd></dl></div></div>

## Compatibilité { id="id-1.9.3.71.7" }

<div class="pgContent"><p>
   <code class="command">CREATE MATERIALIZED VIEW</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.71.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altermaterializedview.html" title="ALTER MATERIALIZED VIEW"><span class="refentrytitle">ALTER MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-createtableas.html" title="CREATE TABLE AS"><span class="refentrytitle">CREATE TABLE AS</span></a>, <a class="xref" href="sql-createview.html" title="CREATE VIEW"><span class="refentrytitle">CREATE VIEW</span></a>, <a class="xref" href="sql-dropmaterializedview.html" title="DROP MATERIALIZED VIEW"><span class="refentrytitle">DROP MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-refreshmaterializedview.html" title="REFRESH MATERIALIZED VIEW"><span class="refentrytitle">REFRESH MATERIALIZED VIEW</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createlanguage.html" title="CREATE LANGUAGE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE LANGUAGE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-creatematerializedview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createoperator.html" title="CREATE OPERATOR">CREATE OPERATOR <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-creatematerializedview.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_materialized_view.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
