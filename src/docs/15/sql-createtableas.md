---
title: "CREATE TABLE AS"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE TABLE AS</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createtableas.html">18</a> / <a href="../17/sql-createtableas.html">17</a> / <a href="../16/sql-createtableas.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createtable.html" title="CREATE TABLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE TABLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-createtableas.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createtablespace.html" title="CREATE TABLESPACE">CREATE TABLESPACE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATETABLEAS"></a><div class="titlepage"></div><a id="id-1.9.3.86.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE TABLE AS</span>

<div class="pgContent"><p>CREATE TABLE AS — Définir une nouvelle table à partir des résultats d'une
   requête</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">+CREATE [ [ GLOBAL | LOCAL ] { TEMPORARY | TEMP } | UNLOGGED ] TABLE [ IF NOT EXISTS ] <em class="replaceable"><code>nom_table</code></em>
    [ (<em class="replaceable"><code>nom_colonne</code></em> [, ...] ) ]
    [ USING <em class="replaceable"><code>method</code></em> ]
    [ WITH ( <em class="replaceable"><code>parametre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] ) | WITHOUT OIDS ]
    [ ON COMMIT { PRESERVE ROWS | DELETE ROWS | DROP } ]
    [ TABLESPACE <em class="replaceable"><code>nom_espace_logique</code></em> ]
    AS <em class="replaceable"><code>requête</code></em>
    [ WITH [ NO ] DATA ]
  </pre></div>

## Description { id="id-1.9.3.86.5" }

<div class="pgContent"><p>
   <code class="command">CREATE TABLE AS</code> crée une table et y insère les
   données récupérées par une commande <code class="command">SELECT</code>. Les
   colonnes de la table ont les noms et les types de
   données associés aux colonnes en sortie du <code class="command">SELECT</code>
   (les noms des colonnes peuvent toutefois être surchargés).
  </p><p>
   <code class="command">CREATE TABLE AS</code> semble posséder des similitudes avec la création
   d'une vue mais est, en fait, assez différente : elle crée une nouvelle
   table et n'évalue la requête qu'une seule fois, pour le chargement initial de la nouvelle table.
   Les modifications ultérieures de la table source ne sont pas prises en compte. Au contraire,
   une vue réévalue l'instruction <code class="command">SELECT</code> de définition à chaque appel.
  </p><p>
   <code class="command">CREATE TABLE AS</code> nécessite le droit
   <code class="literal">CREATE</code> sur le schéma utilisé par la table.
  </p></div>

## Paramètres { id="id-1.9.3.86.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">GLOBAL</code> ou <code class="literal">LOCAL</code></span></dt><dd><p>
      Ignoré. Ces mots clés sont obsolètes, ils ne sont conservés que pour la
      compatibilité (cf. <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a>).
     </p></dd><dt><span class="term"><code class="literal">TEMPORARY</code> ou <code class="literal">TEMP</code></span></dt><dd><p>
      Si spécifié, la table est temporaire
      (cf. <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a>).
     </p></dd><dt><span class="term"><code class="literal">UNLOGGED</code></span></dt><dd><p>
      Si spécifié, la table est créée comme une table non tracée dans les
      journaux de transactions. Voir <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour
      plus de détails.
     </p></dd><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Ne renvoie pas une erreur si une relation de même nom existe déjà. Un
      message d'avertissement est renvoyé dans ce cas et la table n'est pas
      modifiée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom de la table à créer (éventuellement qualifié du nom du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Le nom d'une colonne dans la nouvelle table. Si les noms de colonnes ne
      sont pas précisés, ils sont issus des noms des colonnes en sortie de la
      requête.
     </p></dd><dt><span class="term"><code class="literal">USING <em class="replaceable"><code>méthode</code></em></code></span></dt><dd><p>
      Cette clause optionnelle indique la méthode d'accès à la table à utiliser
      pour stocker le contenu de la nouvelle table ; la méthode doit être
      une méthode d'accès de type <code class="literal">TABLE</code>. Voir <a class="xref" href="tableam.html" title="Chapitre 63. Définition de l'interface des méthodes d'accès aux tables">Chapitre 63</a> pour plus d'informations. Si cette option n'est pas spécifiée,
      la méthode d'accès par défaut à la table est choisie pour la nouvelle table.
      Voir <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TABLE-ACCESS-METHOD">default_table_access_method</a>
      pour plus d'informations.
     </p></dd><dt><span class="term"><code class="literal">WITH ( <em class="replaceable"><code>paramètre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )</code></span></dt><dd><p>
      Cette clause indique les paramètres de stockage optionnels pour la
      nouvelle table ; voir <a class="xref" href="sql-createtable.html#SQL-CREATETABLE-STORAGE-PARAMETERS" title="Paramètres de stockage">Paramètres de stockage</a> pour plus d'informations.
      Par souci de rétrocompatibilité, la clause <code class="literal">WITH</code> pour une
      table peut aussi inclure <code class="literal">OIDS=FALSE</code> pour spécifier que
      les lignes de la table ne doivent pas comporter d'OID (object identifiers),
      <code class="literal">OIDS=TRUE</code> n'étant plus supporté.
     </p></dd><dt><span class="term"><code class="literal">WITHOUT OIDS</code></span></dt><dd><p>
      Cette clause est une syntaxe rétrocompatible pour déclarer une table
      <code class="literal">WITHOUT OIDS</code>. La création d'une table <code class="literal">WITH
       OIDS</code> n'est plus supportée.
     </p></dd><dt><span class="term"><code class="literal">ON COMMIT</code></span></dt><dd><p>
      Le comportement des tables temporaires à la fin d'un bloc de transaction
      est contrôlable en utilisant <code class="literal">ON COMMIT</code>. Voici les
      trois options :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">PRESERVE ROWS</code></span></dt><dd><p>
          Aucune action spéciale n'est effectuée à la fin de la transaction.
          C'est le comportement par défaut.
         </p></dd><dt><span class="term"><code class="literal">DELETE ROWS</code></span></dt><dd><p>
          Toutes les lignes de la table temporaire seront supprimées à la fin de
          chaque bloc de transaction. Habituellement, un <a class="link" href="sql-truncate.html" title="TRUNCATE"><code class="command">TRUNCATE</code></a> automatique est
          effectué à chaque COMMIT.
         </p></dd><dt><span class="term"><code class="literal">DROP</code></span></dt><dd><p>
          La table temporaire sera supprimée à la fin du bloc de transaction
          en cours.
         </p></dd></dl></div><p>
     </p></dd><dt><span class="term"><code class="literal">TABLESPACE <em class="replaceable"><code>nom_espace_logique</code></em></code></span></dt><dd><p>
      L'<em class="replaceable"><code>nom_espace_logique</code></em> est le nom
      du tablespace dans lequel est créée la nouvelle table. S'il n'est
      pas indiqué, <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TABLESPACE">default_tablespace</a> est consulté, sauf
      si la table est temporaire auquel cas <a class="xref" href="runtime-config-client.html#GUC-TEMP-TABLESPACES">temp_tablespaces</a>
      est utilisé.
     </p></dd><dt><span class="term"><em class="replaceable"><code>requête</code></em></span></dt><dd><p>
      Une commande <a class="link" href="sql-select.html" title="SELECT"><code class="command">SELECT</code></a>,
      <a class="link" href="sql-select.html#SQL-TABLE" title="Commande TABLE"><code class="command">TABLE</code></a>, ou
      <a class="link" href="sql-values.html" title="VALUES"><code class="command">VALUES</code></a>,
      voire un <a class="link" href="sql-execute.html" title="EXECUTE"><code class="command">EXECUTE</code></a> qui exécute un
      <code class="command">SELECT</code> préparé, <code class="command">TABLE</code> ou une
      requête <code class="command">VALUES</code>.
     </p></dd><dt><span class="term"><code class="literal">WITH [ NO ] DATA</code></span></dt><dd><p>
      Cette clause indique si les données produites par la requêtes doivent
      être copiées dans la nouvelle table. Si non, seule la structure de la
      table est copiée. La valeur par défaut est de copier les données.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.86.7" }

<div class="pgContent"><p>
   Cette commande est fonctionnellement équivalente à
   <a class="xref" href="sql-selectinto.html" title="SELECT INTO"><span class="refentrytitle">SELECT INTO</span></a>. Elle lui est
   cependant préférée car elle présente moins de risques de confusion avec les autres utilisations
   de la syntaxe <code class="command">SELECT INTO</code>. De plus,
   <code class="command">CREATE TABLE AS</code> offre plus de fonctionnalités
   que <code class="command">SELECT INTO</code>.
  </p></div>

## Exemples { id="id-1.9.3.86.8" }

<div class="pgContent"><p>
   Créer une table <code class="literal">films_recent</code> contenant les
   entrées récentes de la table <code class="literal">films</code> :

   </p></div>

```sql
CREATE TABLE films_recent AS
  SELECT * FROM films WHERE date_prod >= '2006-01-01';
   
```

<div class="pgContent"><p>
  </p><p>
   Pour copier une table complètement, la forme courte utilisant la clause
   <code class="literal">TABLE</code> peut aussi être utilisée :

   </p></div>

```sql
CREATE TABLE films2 AS
  TABLE films;
   
```

<div class="pgContent"><p>
  </p><p>
   Créer une nouvelle table temporaire <code class="literal">films_recents</code> consistant
   des seules entrées récentes provenant de la table <code class="literal">films</code> en
   utilisant une instruction préparée. La nouvelle table sera
   supprimée à la validation (COMMIT) :

   </p></div>

```sql
PREPARE films_recents(date) AS
  SELECT * FROM films WHERE date_prod > $1;
CREATE TEMP TABLE films_recents ON COMMIT DROP AS
  EXECUTE films_recents('2002-01-01');
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.86.9" }

<div class="pgContent"><p>
   <code class="command">CREATE TABLE AS</code> est conforme au standard
   <acronym class="acronym">SQL</acronym>. Voici les extensions non standard :

   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: disc; "><li class="listitem"><p>
      Le standard requiert des parenthèses autour de la clause de la
      sous-requête ; elles sont optionnelles dans <span class="productname">PostgreSQL</span>.
     </p></li><li class="listitem"><p>
      Dans le standard, la clause <code class="literal">WITH [ NO ] DATA</code> est requise
      alors que PostgreSQL la rend optionnelle.
     </p></li><li class="listitem"><p>
      <span class="productname">PostgreSQL</span> gère les tables temporaires d'une
      façon bien différente de celle du standard ; voir
      <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour
      les détails.
     </p></li><li class="listitem"><p>
      La clause <code class="literal">WITH</code> est une extension
      <span class="productname">PostgreSQL</span> ; les paramètres de stockage
      ne sont dans le standard.
     </p></li><li class="listitem"><p>
      Le concept <span class="productname">PostgreSQL</span> des tablespaces ne
      fait pas partie du standard. Du coup, la clause <code class="literal">TABLESPACE</code>
      est une extension.
     </p></li></ul></div><p>
  </p></div>

## Voir aussi { id="id-1.9.3.86.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW"><span class="refentrytitle">CREATE MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a>, <a class="xref" href="sql-execute.html" title="EXECUTE"><span class="refentrytitle">EXECUTE</span></a>, <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>, <a class="xref" href="sql-selectinto.html" title="SELECT INTO"><span class="refentrytitle">SELECT INTO</span></a>, <a class="xref" href="sql-values.html" title="VALUES"><span class="refentrytitle">VALUES</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createtable.html" title="CREATE TABLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE TABLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-createtableas.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createtablespace.html" title="CREATE TABLESPACE">CREATE TABLESPACE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sql-createtableas.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_table_as.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
