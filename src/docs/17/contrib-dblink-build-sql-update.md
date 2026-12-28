---
title: "dblink_build_sql_update"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_build_sql_update</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-build-sql-update.html">18</a> / <strong>17</strong> / <a href="../16/contrib-dblink-build-sql-update.html">16</a> / <a href="../15/contrib-dblink-build-sql-update.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="contrib-dblink-build-sql-delete.html" title="dblink_build_sql_delete"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> dblink_build_sql_delete</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="dblink.html" title="F.11. dblink  --  se connecter à d&#x27;autres bases de données PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/contrib-dblink-build-sql-update.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="dict-int.html" title="F.12. dict_int">F.12. dict_int <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="CONTRIB-DBLINK-BUILD-SQL-UPDATE"></a><div class="titlepage"></div><a id="id-1.11.7.22.25.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_build\_sql\_update</span>

<div class="pgContent"><p>dblink_build_sql_update — construit une instruction de mise à jour à partir d'un tuple
    local, en remplaçant les valeurs des champs de la clé primaire par celles
    fournies
   </p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_build_sql_update(text relname,
                            int2vector primary_key_attnums,
                            integer num_primary_key_atts,
                            text[] src_pk_att_vals_array,
                            text[] tgt_pk_att_vals_array) returns text
   </pre></div>

## Description { id="id-1.11.7.22.25.5" }

<div class="pgContent"><p>
    <code class="function">dblink_build_sql_update</code> peut être utile pour réaliser
    une réplication sélective d'une table locale vers une base de données
    distante. Elle sélectionne une ligne à partir de la table locale en se
    basant sur la clé primaire, puis construit une commande SQL
    <code class="command">UPDATE</code> qui duplique cette ligne, mais avec pour valeurs
    de clé primaire celles du dernier argument.
    (Pour faire une copie exacte de la ligne, on indique les mêmes valeurs
    pour les deux derniers arguments.) La commande <code class="command">UPDATE</code>
    affecte toujours tous les champs de la ligne  --  la différence
    principale entre cette instruction et <code class="function">dblink_build_sql_insert</code> est
    l'hypothèse de l'existence de la ligne cible dans la table distante.
   </p></div>

## Arguments { id="id-1.11.7.22.25.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>relname</code></em></span></dt><dd><p>
       Le nom d'une relation locale, par exemple <code class="literal">foo</code> ou
       <code class="literal">monschema.matable</code>. Ajouter des guillemets doubles
       si le nom est en casse mixte ou contient des
       caractères spéciaux, par exemple <code class="literal">"FooBar"</code> ;
       sans guillemets, la chaîne est forcée en minuscule.
      </p></dd><dt><span class="term"><em class="parameter"><code>primary_key_attnums</code></em></span></dt><dd><p>
       Les numéros des attributs (commençant à 1) des champs de la clé primaire,
       par exemple <code class="literal">1 2</code>.
      </p></dd><dt><span class="term"><em class="parameter"><code>num_primary_key_atts</code></em></span></dt><dd><p>
       Le nombre de champs de la clé primaire.
      </p></dd><dt><span class="term"><em class="parameter"><code>src_pk_att_vals_array</code></em></span></dt><dd><p>
       Les valeurs des champs de la clé primaire à utiliser pour identifier le
       tuple local. Chaque champ est représenté dans sa forme textuelle. Une
       erreur est renvoyée s'il n'y a pas de lignes locales avec ces valeurs
       de clé primaire.
      </p></dd><dt><span class="term"><em class="parameter"><code>tgt_pk_att_vals_array</code></em></span></dt><dd><p>
       Les valeurs des champs de la clé primaire à placer dans la commande
       <code class="command">UPDATE</code> résultante. Chaque champ est représenté dans
       sa forme textuelle.
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.22.25.7" }

<div class="pgContent"><p>Renvoie l'instruction SQL demandée en tant que texte.</p></div>

## Notes { id="id-1.11.7.22.25.8" }

<div class="pgContent"><p>
    À partir de <span class="productname">PostgreSQL</span> 9.0, les numéros des
    attributs dans <em class="parameter"><code>primary_key_attnums</code></em> sont interprétés
    comme des numéros logiques de colonnes correspondant à la position de la
    colonne dans <code class="literal">SELECT * FROM relation</code>. Les versions
    précédentes interprétaient les numéros comme des positions physiques de
    colonnes. Une différence existe si une des colonnes à gauche de la colonne
    indiquée a été supprimé de la table.
   </p></div>

## Exemple { id="id-1.11.7.22.25.9" }

<div class="pgContent"><pre class="screen">
SELECT dblink_build_sql_update('foo', '1 2', 2, '{"1", "a"}', '{"1", "b"}');
                   dblink_build_sql_update
-------------------------------------------------------------
 UPDATE foo SET f1='1',f2='b',f3='1' WHERE f1='1' AND f2='b'
(1 row)
   </pre><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="contrib-dblink-build-sql-delete.html" title="dblink_build_sql_delete"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> dblink_build_sql_delete</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="dblink.html" title="F.11. dblink  --  se connecter à d&#x27;autres bases de données PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/contrib-dblink-build-sql-update.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="dict-int.html" title="F.12. dict_int">F.12. dict_int <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/contrib-dblink-build-sql-update.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/dblink.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
