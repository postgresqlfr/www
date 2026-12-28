---
title: "7.3. Listes de sélection"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="queries.html">Requêtes</a></span> » <span class="breadcrumb-node">Listes de sélection</span><div class="supported-versions">Supported Versions: <a href="../18/queries-select-lists.html">18</a> / <strong>17</strong> / <a href="../16/queries-select-lists.html">16</a> / <a href="../15/queries-select-lists.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="queries-table-expressions.html" title="7.2. Expressions de table"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 7.2. Expressions de table</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="queries.html" title="Chapitre 7. Requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/queries-select-lists.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="queries-union.html" title="7.4. Combiner des requêtes (UNION,
   INTERSECT, EXCEPT)">7.4. Combiner des requêtes (UNION,
   INTERSECT, EXCEPT) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 7\.3\. Listes de sélection { id="QUERIES-SELECT-LISTS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="queries-select-lists.html#QUERIES-SELECT-LIST-ITEMS">7.3.1. Éléments de la liste de sélection</a></span></dt><dt><span class="sect2"><a href="queries-select-lists.html#QUERIES-COLUMN-LABELS">7.3.2. Labels de colonnes</a></span></dt><dt><span class="sect2"><a href="queries-select-lists.html#QUERIES-DISTINCT">7.3.3. <code class="literal">DISTINCT</code></a></span></dt></dl></div><a id="id-1.5.6.7.2" class="indexterm"></a><p>
    Comme montré dans la section précédente, l'expression de table pour la
    commande <code class="command">SELECT</code> construit une table virtuelle intermédiaire
    en combinant les tables, vues, en éliminant les lignes, en groupant, etc. Cette
    table est finalement passée à la réalisation de la <em class="firstterm">liste de
     sélection</em>. Cette liste détermine les <span class="emphasis"><em>colonnes</em></span>
    de la table intermédiaire à afficher.
   </p></div>

### 7\.3\.1\. Éléments de la liste de sélection { id="QUERIES-SELECT-LIST-ITEMS" }

<div class="pgContent"><a id="id-1.5.6.7.4.2" class="indexterm"></a><p>
     La forme la plus simple de liste de sélection est <code class="literal">*</code>.
     C'est un raccourci pour indiquer toutes les colonnes que l'expression de
     table produit. Sinon, une liste de sélection est une liste d'expressions
     de valeurs séparées par des virgules (comme défini dans la <a class="xref" href="sql-expressions.html" title="4.2. Expressions de valeurs">Section 4.2</a>). Par exemple, cela pourrait être une liste des
     noms de colonnes :
     </p></div>

```sql
SELECT a, b, c FROM ...
```

<div class="pgContent"><p>
     Les noms de colonnes <code class="literal">a</code>, <code class="literal">b</code> et <code class="literal">c</code> sont
     soit les noms actuels des colonnes des tables référencées dans la clause
     <code class="literal">FROM</code>, soit les alias qui leur ont été donnés (voir l'explication
     dans <a class="xref" href="queries-table-expressions.html#QUERIES-TABLE-ALIASES" title="7.2.1.2. Alias de table et de colonne">Section 7.2.1.2</a>). L'espace de nom disponible
     dans la liste de sélection est le même que dans la clause <code class="literal">WHERE</code>
     sauf si le regroupement est utilisé, auquel cas c'est le même que dans la
     clause <code class="literal">HAVING</code>.
   </p><p>
    Si plus d'une table a une colonne du même nom, le nom de la table doit
aussi être donné, comme dans :
</p></div>

```sql
SELECT tbl1.a, tbl2.a, tbl1.b FROM ...
```

<div class="pgContent"><p>
    En travaillant avec plusieurs tables, il est aussi utile de demander toutes
    les colonnes d'une table particulière :
</p></div>

```sql
SELECT tbl1.*, tbl2.a FROM ...
```

<div class="pgContent"><p>
    Voir <a class="xref" href="rowtypes.html#ROWTYPES-USAGE" title="8.16.5. Utiliser des types composites dans les requêtes">Section 8.16.5</a> pour plus d'informations sur la
    syntaxe <em class="replaceable"><code>nom_table</code></em><code class="literal">.*</code>.
   </p><p>
    Si une expression de valeur arbitraire est utilisée dans la liste de
    sélection, il ajoute conceptuellement une nouvelle colonne virtuelle dans la
    table renvoyée. L'expression de valeur est évaluée une fois pour chaque
    ligne avec une substitution des valeurs de lignes avec les références de
    colonnes. Mais les expressions de la liste de sélection n'ont pas à
    référencer les colonnes dans l'expression de la table de la clause
    <code class="literal">FROM</code> ; elles pourraient être des expressions arithmétiques
    constantes, par exemple.
   </p></div>

### 7\.3\.2\. Labels de colonnes { id="QUERIES-COLUMN-LABELS" }

<div class="pgContent"><a id="id-1.5.6.7.5.2" class="indexterm"></a><p>
    Les entrées de la liste de sélection peuvent se voir affecter des noms
    pour la suite de l'exécution, peut-être pour référence dans une clause
    <code class="literal">ORDER BY</code> ou pour affichage par l'application cliente.
    Par exemple :
</p></div>

```sql
SELECT a AS valeur, b + c AS sum FROM ...
```

<div class="pgContent"><p>
   </p><p>
    Si aucun nom de colonne en sortie n'est spécifié en utilisant
    <code class="literal">AS</code>, le système affecte un nom de colonne par défaut.
    Pour les références de colonne simple, c'est le nom de la colonne
    référencée. Pour les appels de fonction, il s'agit du nom de la fonction.
    Pour les expressions complexes, le système générera un nom générique.
   </p><p>
    Le mot clé <code class="literal">AS</code> est habituellement optionnel mais dans
    certains cas où le nom de la colonne désirée correspond à un mot clé
    <span class="productname">PostgreSQL</span>, vous devez écrire
    <code class="literal">AS</code> ou placer le nom de la colonne entre guillemets
    doubles pour éviter toute ambiguïté.
    (<a class="xref" href="sql-keywords-appendix.html" title="Annexe C. Mots-clés SQL">Annexe C</a> affiche les mots clés qui
    nécessitent que <code class="literal">AS</code> soit utilisé comme label de
    colonne.) Par exemple, <code class="literal">FROM</code> est un de ces mots clés,
    donc ceci ne fonctionnera pas :
</p></div>

```sql
SELECT a, b + c AS somme FROM ...
     
```

<div class="pgContent"><p>
     mais ces deux-là fonctionnent :
     </p></div>

```sql
SELECT a AS from, b + c AS sum FROM ...
SELECT a "from", b + c AS sum FROM ...
     
```

<div class="pgContent"><p>
     Pour mieux vous protéger de possibles ajouts futurs de mots-clés, il est recommandé
     de toujours écrire <code class="literal">AS</code> ou de mettre le nom de colonne de
     sortie entre guillemets.
    </p><div class="note"><h3 class="title">Note</h3><p>
      Le nom des colonnes en sortie est différent ici de ce qui est fait dans la
      clause <code class="literal">FROM</code> (voir la <a class="xref" href="queries-table-expressions.html#QUERIES-TABLE-ALIASES" title="7.2.1.2. Alias de table et de colonne">Section 7.2.1.2</a>).
      Il est possible de renommer deux fois la même colonne, mais le nom affecté
      dans la liste de sélection est celui qui sera passé.
     </p></div></div>

### 7\.3\.3\. <code class="literal">DISTINCT</code> { id="QUERIES-DISTINCT" }

<div class="pgContent"><a id="id-1.5.6.7.6.2" class="indexterm"></a><a id="id-1.5.6.7.6.3" class="indexterm"></a><a id="id-1.5.6.7.6.4" class="indexterm"></a><p>
     Après le traitement de la liste de sélection, la table résultante pourrait
     être optionnellement sujette à l'élimination des lignes dupliquées. Le mot-clé
     <code class="literal">DISTINCT</code> est écrit directement après
     <code class="literal">SELECT</code> pour spécifier ceci :
     </p><pre class="synopsis">SELECT DISTINCT <em class="replaceable"><code>liste_selection</code></em> ...</pre><p>
    (au lieu de <code class="literal">DISTINCT</code>, le mot-clé <code class="literal">ALL</code> peut être
    utilisé pour spécifier le comportement par défaut, la récupération de
    toutes les lignes).
   </p><a id="id-1.5.6.7.6.6" class="indexterm"></a><p>
    Évidemment, les deux lignes sont considérées distinctes si elles diffèrent
    dans au moins une valeur de colonne. Les valeurs NULL sont considérées
    égales dans cette comparaison.
   </p><p>
    Autrement, une expression arbitraire peut déterminer quelles lignes
    doivent être considérées distinctes :
</p><pre class="synopsis">SELECT DISTINCT ON (<em class="replaceable"><code>expression</code></em> [<span class="optional">, <em class="replaceable"><code>expression</code></em> ...</span>]) <em class="replaceable"><code>liste_selection</code></em> ... </pre><p>
    Ici, <em class="replaceable"><code>expression</code></em> est une expression de valeur
    arbitraire, évaluée pour toutes les lignes. Les lignes dont toutes les
    expressions sont égales sont considérées comme dupliquées et seule la
    première ligne de cet ensemble est conservée dans la sortie. Notez que la
    <span class="quote">« <span class="quote">première ligne</span> »</span> d'un ensemble est non prévisible sauf si la
    requête est triée sur assez de colonnes pour garantir un ordre unique des
    colonnes arrivant dans le filtre <code class="literal">DISTINCT</code> (le traitement de
    <code class="literal">DISTINCT ON</code> parvient après le tri de <code class="literal">ORDER BY</code>).
   </p><p>
    La clause <code class="literal">DISTINCT ON</code> ne fait pas partie du standard SQL et est
    quelques fois considérée comme étant un mauvais style à cause de la nature
    potentiellement indéterminée de ses résultats. Avec l'utilisation judicieuse
    de <code class="literal">GROUP BY</code> et de sous-requêtes dans <code class="literal">FROM</code>, la
    construction peut être évitée, mais elle représente souvent l'alternative la
    plus agréable.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="queries-table-expressions.html" title="7.2. Expressions de table"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 7.2. Expressions de table</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="queries.html" title="Chapitre 7. Requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/queries-select-lists.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="queries-union.html" title="7.4. Combiner des requêtes (UNION,
   INTERSECT, EXCEPT)">7.4. Combiner des requêtes (UNION,
   INTERSECT, EXCEPT) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/queries-select-lists.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/queries.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
