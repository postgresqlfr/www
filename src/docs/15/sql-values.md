---
title: "VALUES"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">VALUES</span><div class="supported-versions">Supported Versions: <a href="../18/sql-values.html">18</a> / <a href="../17/sql-values.html">17</a> / <a href="../16/sql-values.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-vacuum.html" title="VACUUM"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> VACUUM</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-values.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="reference-client.html" title="Applications client de PostgreSQL">Applications client de PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-VALUES"></a><div class="titlepage"></div><a id="id-1.9.3.185.1" class="indexterm"></a></div>

## <span class="refentrytitle">VALUES</span>

<div class="pgContent"><p>VALUES — calcule un ensemble de lignes</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
VALUES ( <em class="replaceable"><code>expression</code></em> [, ...] ) [, ...]
    [ ORDER BY <em class="replaceable"><code>expression_de_tri</code></em> [ ASC | DESC | USING <em class="replaceable"><code>operateur</code></em> ] [, ...] ]
    [ LIMIT { <em class="replaceable"><code>nombre</code></em> | ALL } ]
    [ OFFSET <em class="replaceable"><code>debut</code></em> ] [ ROW | ROWS ] ]
    [ FETCH { FIRST | NEXT } [ <em class="replaceable"><code>nombre</code></em> ] { ROW | ROWS } ONLY ]
  </pre></div>

## Description { id="id-1.9.3.185.5" }

<div class="pgContent"><p>
   <code class="command">VALUES</code> calcule une valeur de ligne ou un ensemble de
   valeurs de lignes spécifiées par des expressions. C'est généralement
   utilisé pour générer une <span class="quote">« <span class="quote">table statique</span> »</span> à l'intérieur d'une
   commande plus large mais elle peut aussi être utilisée séparément.
  </p><p>
   Quand plus d'une ligne est indiquée, toutes les lignes doivent avoir le même
   nombre d'éléments. Les types de données des colonnes de la table résultante
   sont déterminés en combinant les types explicites et les types inférés des
   expressions apparaissant dans cette colonne, en utilisant les mêmes règles
   que pour l'<code class="literal">UNION</code> (voir <a class="xref" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et constructions relatives">Section 10.5</a>).
  </p><p>
   À l'intérieur de grosses commandes, <code class="command">VALUES</code> est autorisé
   au niveau de la syntaxe partout où la commande <code class="command">SELECT</code>
   l'est. Comme la grammaire traite cette commande comme un
   <code class="command">SELECT</code>, il est possible d'utiliser les clauses
   <code class="literal">ORDER BY</code>, <code class="literal">LIMIT</code> (ou de façon
   équivalente <code class="literal">FETCH FIRST</code>) et
   <code class="literal">OFFSET</code> avec une commande <code class="command">VALUES</code>.
  </p></div>

## Paramètres { id="id-1.9.3.185.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>expression</code></em></span></dt><dd><p>
      Une constante ou une expression à calculer et à insérer à l'emplacement
      indiqué dans la table résultante (ensemble de lignes). Dans une liste
      <code class="command">VALUES</code> apparaissant en haut d'une commande
      <code class="command">INSERT</code>, une
      <em class="replaceable"><code>expression</code></em> peut être remplacée
      par <code class="literal">DEFAULT</code> pour demander l'insertion de la valeur par
      défaut de la colonne de destination. <code class="literal">DEFAULT</code> ne peut
      pas être utilisé quand <code class="command">VALUES</code> apparaît dans d'autres
      contextes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>expression_de_tri</code></em></span></dt><dd><p>
      Une expression ou un entier indiquant comment trier les lignes de
      résultat. Cette expression peut faire référence aux colonnes de
      <code class="command">VALUES</code> en tant que <code class="literal">column1</code>,
      <code class="literal">column2</code>, etc. Pour plus de détails, voir
      <a class="xref" href="sql-select.html#SQL-ORDERBY" title="Clause ORDER BY">Clause ORDER BY</a> dans la documentation <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>operateur</code></em></span></dt><dd><p>
      Un opérateur de tri. Pour plus de détails, voir
      <a class="xref" href="sql-select.html#SQL-ORDERBY" title="Clause ORDER BY">Clause ORDER BY</a> dans la documentation <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nombre</code></em></span></dt><dd><p>
      Le nombre maximum de lignes à renvoyer. Pour plus de détails, voir
      <a class="xref" href="sql-select.html#SQL-LIMIT" title="Clause LIMIT">Clause LIMIT</a> dans la documentation <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>debut</code></em></span></dt><dd><p>
      Le nombre de lignes à échapper avant de commencer à renvoyer des lignes.
      Pour plus de détails,
      <a class="xref" href="sql-select.html#SQL-LIMIT" title="Clause LIMIT">Clause LIMIT</a> dans la documentation <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.185.7" }

<div class="pgContent"><p>
   Évitez les listes <code class="command">VALUES</code> comprenant un très grand nombre
   de lignes car vous pourriez rencontrer des problèmes comme un manque de
   mémoire et/ou des performances pauvres. Un <code class="command">VALUES</code>
   apparaissant dans un <code class="command">INSERT</code> est un cas spécial (parce que
   le type des colonnes est trouvé à partir de la table cible du
   <code class="command">INSERT</code> et n'a donc pas besoin d'être deviné en parcourant
   la liste <code class="command">VALUES</code>), du coup il peut gérer des listes plus
   importantes que dans d'autres contextes.
  </p></div>

## Exemples { id="id-1.9.3.185.8" }

<div class="pgContent"><p>
   Une simple commande <code class="command">VALUES</code> :

   </p></div>

```sql
VALUES (1, 'un'), (2, 'deux'), (3, 'trois');
   
```

<div class="pgContent"><p>

   Ceci renverra une table statique comprenant deux colonnes et trois lignes.
   En fait, c'est équivalent à :

   </p></div>

```sql
SELECT 1 AS column1, 'un' AS column2
UNION ALL
SELECT 2, 'deux'
UNION ALL
SELECT 3, 'trois';
   
```

<div class="pgContent"><p>

  </p><p>
   Plus généralement, <code class="command">VALUES</code> est utilisé dans une commande
   SQL plus importante. L'utilisation la plus fréquente est dans un
   <code class="command">INSERT</code> :

   </p></div>

```sql
INSERT INTO films (code, titee, did, date_prod, genre)
    VALUES ('T_601', 'Yojimbo', 106, '1961-06-16', 'Drame');
   
```

<div class="pgContent"><p>
  </p><p>
   Dans le contexte de la commande <code class="command">INSERT</code>, les entrées
   d'une liste <code class="command">VALUES</code> peuvent être
   <code class="literal">DEFAULT</code> pour indiquer que la valeur par défaut de la
   colonne ciblée doit être utilisée :

   </p></div>

```sql
INSERT INTO films VALUES
    ('UA502', 'Bananas', 105, DEFAULT, 'Comédie', '82 minutes'),
    ('T_601', 'Yojimbo', 106, DEFAULT, 'Drame', DEFAULT);
   
```

<div class="pgContent"><p>
  </p><p>
   <code class="command">VALUES</code> peut aussi être utilisé là où un
   sous-<code class="command">SELECT</code> peut être écrit, par exemple dans une clause
   <code class="literal">FROM</code> :

   </p></div>

```sql
SELECT f.*
  FROM films f, (VALUES('MGM', 'Horreur'), ('UA', 'Sci-Fi')) AS t (studio, genre)
  WHERE f.studio = t.studio AND f.genre = t.genre;

UPDATE employes SET salaire = salaire * v.augmentation
  FROM (VALUES(1, 200000, 1.2), (2, 400000, 1.4)) AS v (no_dep, cible, augmentation)
  WHERE employees.no_dep = v.no_dep AND employees.ventes >= v.cible;
   
```

<div class="pgContent"><p>

   Notez qu'une clause <code class="literal">AS</code> est requise quand
   <code class="command">VALUES</code> est utilisé dans une clause <code class="literal">FROM</code>,
   par exemple dans un <code class="command">SELECT</code>. Il n'est pas nécessaire de
   spécifier les noms de toutes les colonnes dans une clause <code class="literal">AS</code>
   c'est une bonne pratique (les noms des colonnes par défaut pour
   <code class="command">VALUES</code> sont <code class="literal">column1</code>,
   <code class="literal">column2</code>, etc dans <span class="productname">PostgreSQL</span>
   mais ces noms pourraient être différents dans d'autres SGBD).
  </p><p>
   Quand <code class="command">VALUES</code> est utilisé dans <code class="command">INSERT</code>,
   les valeurs sont toutes automatiquement converties dans le type de données
   de la colonne destination correspondante. Quand elle est utilisée dans
   d'autres contextes, il pourrait être nécessaire de spécifier le bon type
   de données. Si les entrées sont toutes des constantes litérales entre
   guillemets, convertir la première est suffisante pour déterminer le type
   de toutes :

   </p></div>

```sql
SELECT * FROM machines
WHERE adresse_ip IN (VALUES('192.168.0.1'::inet), ('192.168.0.10'), ('192.168.1.43'));
   
```

<div class="pgContent"><p>
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Pour de simples tests <code class="literal">IN</code>, il est préférable de se baser
    sur des <a class="link" href="functions-comparisons.html#FUNCTIONS-COMPARISONS-IN-SCALAR" title="9.24.1. IN">listes de
     valeurs</a> pour <code class="literal">IN</code> que d'écrire une requête
    <code class="command">VALUES</code> comme indiquée ci-dessus. La méthode des listes
    de valeurs simples requiert moins d'écriture et est souvent plus efficace.
   </p></div></div>

## Compatibilité { id="id-1.9.3.185.9" }

<div class="pgContent"><p>
   <code class="command">VALUES</code> est conforme au standard SQL. Les clauses
   <code class="literal">LIMIT</code> et <code class="literal">OFFSET</code> sont des extensions
   <span class="productname">PostgreSQL</span> ; voir aussi <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
  </p></div>

## Voir aussi { id="id-1.9.3.185.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-insert.html" title="INSERT"><span class="refentrytitle">INSERT</span></a>, <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-vacuum.html" title="VACUUM"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> VACUUM</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-values.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="reference-client.html" title="Applications client de PostgreSQL">Applications client de PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sql-values.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/values.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
