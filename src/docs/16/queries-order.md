---
title: "7.5. Tri des lignes (ORDER BY)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="queries.html">Requêtes</a></span> » <span class="breadcrumb-node">Tri des lignes (<code class="literal">ORDER BY</code>)</span><div class="supported-versions">Supported Versions: <a href="../18/queries-order.html">18</a> / <a href="../17/queries-order.html">17</a> / <strong>16</strong> / <a href="../15/queries-order.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="queries-union.html" title="7.4. Combiner des requêtes (UNION,
   INTERSECT, EXCEPT)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 7.4. Combiner des requêtes (UNION,
   INTERSECT, EXCEPT)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="queries.html" title="Chapitre 7. Requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/queries-order.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="queries-limit.html" title="7.6. LIMIT et OFFSET">7.6. LIMIT et OFFSET <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 7\.5\. Tri des lignes (<code class="literal">ORDER BY</code>) { id="QUERIES-ORDER" }

<div class="pgContent"><a id="id-1.5.6.9.2" class="indexterm"></a><a id="id-1.5.6.9.3" class="indexterm"></a><p>
   Après qu'une requête a produit une table en sortie (après que la liste de
   sélection a été traitée), elle peut être optionnellement triée. Si le tri
   n'a pas été choisi, les lignes sont renvoyées dans un ordre non spécifié.
   Dans ce cas, l'ordre réel dépendra des types de plan de parcours et de
   jointure et de l'ordre sur le disque, mais vous ne devez pas vous y fier. Un
   tri particulier en sortie peut seulement être garanti si l'étape de tri est
   choisie explicitement.
  </p><p>
   La clause <code class="literal">ORDER BY</code> spécifie l'ordre de tri :
</p><pre class="synopsis">SELECT <em class="replaceable"><code>liste_selection</code></em>
    FROM <em class="replaceable"><code>expression_table</code></em>
    ORDER BY <em class="replaceable"><code>expression_tri1</code></em> [<span class="optional">ASC | DESC</span>] [<span class="optional">NULLS { FIRST | LAST }</span>]
[<span class="optional">, <em class="replaceable"><code>expression_tri2</code></em> [<span class="optional">ASC | DESC</span>] [<span class="optional">NULLS { FIRST | LAST }</span>] ...</span>]
     </pre><p>

     Les expressions de tri peuvent être toute expression qui serait valide dans
     la liste de sélection des requêtes. Voici un exemple :
     </p></div>

```sql
SELECT a, b FROM table1 ORDER BY a + b, c;
     
```

<div class="pgContent"><p>
     Quand plus d'une expression est indiquée, les valeurs suivantes sont
     utilisées pour trier les lignes qui sont identiques aux valeurs précédentes.
     Chaque expression pourrait être suivie d'un
     <code class="literal">ASC</code> ou <code class="literal">DESC</code> optionnel pour configurer la
     direction du tri (ascendant ou descendant). L'ordre <code class="literal">ASC</code> est la
     valeur par défaut. L'ordre ascendant place les plus petites valeurs en
     premier, où <span class="quote">« <span class="quote">plus petit</span> »</span> est défini avec l'opérateur
     <code class="literal">&lt;</code>. De façon similaire, l'ordre descendant est
     déterminé avec l'opérateur <code class="literal">&gt;</code>.
     <a href="#ftn.id-1.5.6.9.5.10" class="footnote"><sup class="footnote" id="id-1.5.6.9.5.10">[6]</sup></a>
    </p><p>
     Les options <code class="literal">NULLS FIRST</code> et <code class="literal">NULLS LAST</code>
     sont utilisées pour déterminer si les valeurs NULL apparaissent avant ou
     après les valeurs non NULL après un tri. Par défaut, les valeurs NULL sont
     triées comme si elles étaient plus grandes que toute valeur non NULL.
     Autrement dit, <code class="literal">NULLS FIRST</code> est la valeur par défaut pour
     l'ordre descendant (<code class="literal">DESC</code>) et <code class="literal">NULLS LAST</code>
     est la valeur utilisée sinon.
    </p><p>
     Notez que les options de tri sont considérées indépendamment pour chaque
     colonne triée. Par exemple, <code class="literal">ORDER BY x, y DESC</code> signifie
     en fait <code class="literal">ORDER BY x ASC, y DESC</code>, ce qui est différent de
     <code class="literal">ORDER BY x DESC, y DESC</code>.
    </p><p>
     Une <em class="replaceable"><code>expression_tri</code></em> peut aussi être, à la place,
     le nom ou le numéro d'une colonne en sortie, par exemple :
     </p></div>

```sql
SELECT a + b AS sum, c FROM table1 ORDER BY sum;
SELECT a, max(b) FROM table1 GROUP BY a ORDER BY 1;
     
```

<div class="pgContent"><p>
     les deux triant par la première colonne en sortie. Notez qu'un nom de colonne
     en sortie doit être unique, il ne doit pas être utilisé dans une expression
      --  par exemple, ceci n'est <span class="emphasis"><em>pas</em></span> correct :
     </p></div>

```sql
SELECT a + b AS sum, c FROM table1 ORDER BY sum + c;          -- mauvais
     
```

<div class="pgContent"><p>
     Cette restriction est là pour réduire l'ambiguïté. Il y en a toujours si un
     élément <code class="literal">ORDER BY</code> est un simple nom qui pourrait
     correspondre soit à un nom de colonne en sortie soit à une colonne d'une
     expression de table. La colonne en sortie est utilisée dans de tels cas.
     Cela causera seulement de la confusion si vous utilisez <code class="literal">AS</code>
     pour renommer une colonne en sortie qui correspondra à un autre nom de
     colonne d'une table.
    </p><p>
     <code class="literal">ORDER BY</code> peut être appliqué au résultat d'une combinaison
     <code class="literal">UNION</code>, d'une combinaison<code class="literal">INTERSECT</code> ou
     d'une combinaison <code class="literal">EXCEPT</code>, mais, dans ce cas, il est
     seulement permis de trier par les noms ou numéros de colonnes, pas par les
     expressions.
    </p><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.id-1.5.6.9.5.10" class="footnote"><p><a href="#id-1.5.6.9.5.10" class="para"><sup class="para">[6] </sup></a>
       En fait, <span class="productname">PostgreSQL</span> utilise la <em class="firstterm">classe
        d'opérateur B-tree par défaut</em> pour le type de données de
       l'expression pour déterminer l'ordre de tri avec <code class="literal">ASC</code>
       et <code class="literal">DESC</code>.
       De façon conventionnelle, les types de données seront initialisés de
       façon à ce que les opérateurs <code class="literal">&lt;</code> et
       <code class="literal">&gt;</code> correspondent à cet ordre de tri, mais un
       concepteur des types de données définis par l'utilisateur pourrait choisir
       de faire quelque chose de différent.
      </p></div></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="queries-union.html" title="7.4. Combiner des requêtes (UNION,
   INTERSECT, EXCEPT)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 7.4. Combiner des requêtes (UNION,
   INTERSECT, EXCEPT)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="queries.html" title="Chapitre 7. Requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/queries-order.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="queries-limit.html" title="7.6. LIMIT et OFFSET">7.6. LIMIT et OFFSET <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/queries-order.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/queries.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
