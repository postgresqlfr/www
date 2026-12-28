---
title: "DELETE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DELETE</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-delete.html">17</a> / <a href="../16/sql-delete.html">16</a> / <a href="../15/sql-delete.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-declare.html" title="DECLARE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> DECLARE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-delete.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-discard.html" title="DISCARD">DISCARD <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-DELETE"></a><div class="titlepage"></div><a id="id-1.9.3.100.1" class="indexterm"></a></div>

## <span class="refentrytitle">DELETE</span>

<div class="pgContent"><p>DELETE — Supprimer des lignes d'une table</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">[ WITH [ RECURSIVE ] <em class="replaceable"><code>requête_with</code></em> [, ...] ]
DELETE FROM [ ONLY ] <em class="replaceable"><code>nom_table</code></em> [ * ] [ [ AS ] <em class="replaceable"><code>alias</code></em> ]
    [ USING <em class="replaceable"><code>element_from</code></em> ]
    [ WHERE <em class="replaceable"><code>condition</code></em> | WHERE CURRENT OF <em class="replaceable"><code>nom_curseur</code></em> ]
    [ RETURNING [ WITH ( { OLD | NEW } AS <em class="replaceable"><code>alias_sortie</code></em> [, ...] ) ]
                { * | <em class="replaceable"><code>output_expression</code></em> [ [ AS ] <em class="replaceable"><code>nom_sortie</code></em> ] } [, ...] ]
  </pre></div>

## Description { id="id-1.9.3.100.5" }

<div class="pgContent"><p>
   <code class="command">DELETE</code> supprime de la table spécifiée les lignes qui satisfont la clause
   <code class="literal">WHERE</code>. Si la clause
   <code class="literal">WHERE</code> est absente, toutes les lignes de la table sont
   supprimées. Le résultat est une table valide, mais vide.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    <a class="link" href="sql-truncate.html" title="TRUNCATE"><code class="command">TRUNCATE</code></a> fournit un
    mécanisme plus rapide de suppression de l'ensemble des lignes d'une table.
   </p></div><p>
   Il existe deux façons de supprimer des lignes d'une table en utilisant
   les informations d'autres tables de la base de données :
   les sous-sélections ou la spécification de tables supplémentaires dans la
   clause <code class="literal">USING</code>. La technique la plus appropriée dépend des
   circonstances.
  </p><p>
   La clause <code class="literal">RETURNING</code> optionnelle fait que
   <code class="command">DELETE</code> calcule et renvoie le(s) valeur(s) basée(s) sur
   chaque ligne en cours de suppression. Toute expression utilisant les
   colonnes de la table et/ou les colonnes de toutes les tables mentionnées
   dans <code class="literal">USING</code> peut être calculée. La syntaxe de la liste
   <code class="literal">RETURNING</code> est identique à celle de la commande
   <code class="command">SELECT</code>.
  </p><p>
   Il est nécessaire de posséder le droit <code class="literal">DELETE</code> sur la table
   pour en supprimer des lignes, et le droit <code class="literal">SELECT</code> sur toute
   table de la clause <code class="literal">USING</code> et sur toute table dont les valeurs sont lues
   dans la <em class="replaceable"><code>condition</code></em>.
  </p></div>

## Paramètres { id="id-1.9.3.100.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>requête_with</code></em></span></dt><dd><p>
      La clause <code class="literal">WITH</code> vous permet de spécifier une ou
      plusieurs sous-requêtes qui peuvent être référencées par nom dans la
      requête<code class="command">DELETE</code>. Voir <a class="xref" href="queries-with.html" title="7.8. Requêtes WITH (Common Table Expressions)">Section 7.8</a> et
      <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a> pour les détails.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la table dans
      laquelle il faut supprimer des lignes. Si <code class="literal">ONLY</code> est
      indiqué avant le nom de la table, les lignes supprimées ne concernent
      que la table nommée. Si <code class="literal">ONLY</code> n'est pas indiquée,
      les lignes supprimées font partie de la table nommée et de ses tables
      filles. En option, <code class="literal">*</code> peut être ajouté après le nom
      de la table pour indiquer explicitement que les tables filles
      doivent être inclues.
     </p></dd><dt><span class="term"><em class="replaceable"><code>alias</code></em></span></dt><dd><p>
      Un nom de substitution pour la table cible. Quand un alias est fourni,
      il cache complètement le nom réel de la table. Par exemple, avec
      <code class="literal">DELETE FROM foo AS f</code>, le reste de l'instruction
      <code class="command">DELETE</code> doit référencer la table avec
      <code class="literal">f</code> et non plus <code class="literal">foo</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>element_from</code></em></span></dt><dd><p>
      Une expression de table, qui permet de faire apparaître des colonnes
      d'autres tables dans la condition <code class="literal">WHERE</code>. Cela utilise
      la même syntaxe que la clause <a class="xref" href="sql-select.html#SQL-FROM" title="Clause FROM">Clause FROM</a> d'une instruction
      <code class="command">SELECT</code> ; par exemple, un alias peut être
      spécifié pour un nom de table. Ne pas répéter la table cible comme un
      <em class="replaceable"><code>element_from</code></em> sauf si vous
      souhaitez configurer une jointure avec elle-même (auquel cas elle doit
      apparaître avec un alias dans <em class="replaceable"><code>element_from</code></em>).
     </p></dd><dt><span class="term"><em class="replaceable"><code>condition</code></em></span></dt><dd><p>
      Une expression retournant une valeur de type
      <code class="type">boolean</code>.
      Seules les lignes pour lesquelles cette expression renvoie
      <code class="literal">true</code> seront supprimées.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_curseur</code></em></span></dt><dd><p>
      Le nom du curseur à utiliser dans une condition <code class="literal">WHERE CURRENT
       OF</code>. La ligne à supprimer est la dernière ligne récupérée avec
      ce curseur. Le curseur doit être une requête sans regroupement
      sur la table cible du <code class="command">DELETE</code>.
      Notez que <code class="literal">WHERE CURRENT OF</code> ne peut pas se voir ajouter
      de condition booléenne. Voir <a class="xref" href="sql-declare.html" title="DECLARE"><span class="refentrytitle">DECLARE</span></a> pour plus d'informations sur l'utilisation
      des curseurs avec <code class="literal">WHERE CURRENT OF</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>alias_sortie</code></em></span></dt><dd><p>
      Un nom de substitut optionnel pour les lignes <code class="literal">OLD</code> ou
      <code class="literal">NEW</code> dans la liste <code class="literal">RETURNING</code>.
     </p><p>
      Par défaut, les anciennes valeurs de la table cible peuvent être
      récupérées en écrivant <code class="literal">OLD.<em class="replaceable"><code>nom_colonne</code></em></code> ou
      <code class="literal">OLD.*</code>, et les nouvelles valeurs peuvent être récupérées
      en écrivant <code class="literal">NEW.<em class="replaceable"><code>nom_colonne</code></em></code> ou
      <code class="literal">NEW.*</code>. Quand un alias est fourni, ces noms sont cachés
      et les anciennes et nouvelles lignes doivent être désignées en utilisant
      l'alias. Par exemple, <code class="literal">RETURNING WITH (OLD AS o, NEW AS n) o.*,
      n.*</code>.
     </p><p>
      Un nom de colonne ou <code class="literal">*</code> peut être qualifié en utilisant
      <code class="literal">OLD</code> ou <code class="literal">NEW</code>, ou le <em class="replaceable"><code>alias_sortie</code></em> correspondant pour
      <code class="literal">OLD</code> ou <code class="literal">NEW</code>, pour récupérer les
      anciennes ou nouvelles valeurs. Un nom de colonne non qualifié ou
      <code class="literal">*</code> ou un nom de colonne qualifié ou <code class="literal">*</code>
      en utilisant le nom de la table cible ou son alias renverra les anciennes
      valeurs.
     </p><p>
      Pour un simple <code class="command">DELETE</code>, toutes les nouvelles valeurs
      seront <code class="literal">NULL</code>. Néanmoins, si une règle <code class="literal">ON
      DELETE</code> cause à la place l'exécution d'un
      <code class="command">INSERT</code> ou d'un <code class="command">UPDATE</code>, les
      nouvelles valeurs pourraient être différentes de <code class="literal">NULL</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>expression_sortie</code></em></span></dt><dd><p>
      Une expression à calculer et renvoyée par la commande <code class="command">DELETE</code>
      après chaque suppression de ligne. L'expression peut utiliser tout nom de
      colonne de la table nommée <em class="replaceable"><code>nom_table</code></em> ou des
      tables listées dans la clause <code class="literal">USING</code>.
      Indiquez <code class="literal">*</code> pour que toutes les colonnes soient renvoyées.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_sortie</code></em></span></dt><dd><p>
      Un nom à utiliser pour une colonne renvoyée.
     </p></dd></dl></div></div>

## Sorties { id="id-1.9.3.100.7" }

<div class="pgContent"><p>
   En cas de succès, une commande <code class="command">DELETE</code> renvoie une information de
   la forme
   </p><pre class="screen">DELETE <em class="replaceable"><code>nombre</code></em>
   </pre><p>
   Le <em class="replaceable"><code>nombre</code></em> correspond au nombre
   de lignes supprimées. Notez que ce nombre peut être inférieur au nombre de
   lignes qui satisfont la <em class="replaceable"><code>condition</code></em>
   lorsque les lignes ont été supprimées via un trigger <code class="literal">BEFORE DELETE</code>.
   Si <em class="replaceable"><code>nombre</code></em>
   vaut 0, aucune ligne n'a été supprimée par cette requête (ce qui n'est pas considéré comme
   une erreur).
  </p><p>
   Si la commande <code class="command">DELETE</code> contient une clause
   <code class="literal">RETURNING</code>, le résultat sera similaire à celui d'une
   instruction <code class="command">SELECT</code> contenant les colonnes et les valeurs
   définies dans la liste <code class="literal">RETURNING</code>, à partir de la liste
   des lignes supprimées par la commande.
  </p></div>

## Notes { id="id-1.9.3.100.8" }

<div class="pgContent"><p>
   <span class="productname">PostgreSQL</span> autorise les références à des colonnes
   d'autres tables dans la condition <code class="literal">WHERE</code> par la spécification des autres
   tables dans la clause <code class="literal">USING</code>. Par exemple, pour
   supprimer tous les films produits par un producteur donné :
   </p></div>

```sql
DELETE FROM films USING producteurs
  WHERE id_producteur = producteurs.id AND producteurs.nom = 'foo';
   
```

<div class="pgContent"><p>

   Pour l'essentiel, une jointure est établie entre <code class="structname">films</code>
   et <code class="structname">producteurs</code> avec toutes les lignes jointes marquées pour
   suppression. Cette syntaxe n'est pas standard. Une façon plus standard de procéder
   consiste à utiliser une sous-selection :
   </p></div>

```sql
DELETE FROM films
  WHERE id_producteur IN (SELECT id FROM producteur WHERE nom = 'foo');
   
```

<div class="pgContent"><p>
   Dans certains cas, la jointure est plus facile à écrire ou plus rapide à
   exécuter que la sous-sélection.
  </p></div>

## Exemples { id="id-1.9.3.100.9" }

<div class="pgContent"><p>
   Supprimer tous les films qui ne sont pas des films musicaux :
   </p></div>

```sql
DELETE FROM films WHERE genre <> 'Comédie musicale';
   
```

<div class="pgContent"><p>
  </p><p>
   Effacer toutes les lignes de la table <code class="literal">films</code> :
   </p></div>

```sql
DELETE FROM films;
   
```

<div class="pgContent"><p>
  </p><p>
   Supprimer les tâches terminées tout en renvoyant le détail complet
   des lignes supprimées :
   </p></div>

```sql
DELETE FROM taches WHERE statut = 'DONE' RETURNING *;
   
```

<div class="pgContent"><p>
  </p><p>
   Supprimer la ligne de <code class="structname">taches</code> sur lequel est
   positionné le curseur <code class="literal">c_taches</code> :
   </p></div>

```sql
DELETE FROM taches WHERE CURRENT OF c_taches;
```

<div class="pgContent"><p>
  </p><p>
   Bien qu'il n'existe pas de clause <code class="literal">LIMIT</code> pour
   <code class="command">DELETE</code>, il est possible d'obtenir un effet similaire
   en utilisant la méthode décrite dans <a class="link" href="sql-update.html#UPDATE-LIMIT">la
   documentation de <code class="command">UPDATE</code></a> :
</p></div>

```sql
WITH delete_batch AS (
  SELECT l.ctid FROM user_logs AS l
    WHERE l.status = 'archived'
    ORDER BY l.creation_date
    FOR UPDATE
    LIMIT 10000
)
DELETE FROM user_logs AS dl
  USING delete_batch AS del
  WHERE dl.ctid = del.ctid;
```

<div class="pgContent"><p>
   Cette utilisation de <code class="structfield">ctid</code> est correcte
   parce que la requête est exécutée de façon répétée, évitant le
   problème des <code class="structfield">ctid</code> modifiés.
  </p></div>

## Compatibilité { id="id-1.9.3.100.10" }

<div class="pgContent"><p>
   Cette commande est conforme au standard SQL, à l'exception des clauses
   <code class="literal">USING</code> et <code class="literal">RETURNING</code>, qui sont
   des extensions de <span class="productname">PostgreSQL</span>, comme la
   possibilité d'utiliser la clause <code class="literal">WITH</code> avec
   <code class="command">DELETE</code>.
  </p></div>

## Voir aussi { id="id-1.9.3.100.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-truncate.html" title="TRUNCATE"><span class="refentrytitle">TRUNCATE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-declare.html" title="DECLARE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> DECLARE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-delete.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-discard.html" title="DISCARD">DISCARD <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-delete.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/delete.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
