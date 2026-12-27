---
title: "11.3. Index multicolonnes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Index multicolonnes</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/indexes-multicolumn.html">17</a> / <a href="../16/indexes-multicolumn.html">16</a> / <a href="../15/indexes-multicolumn.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="indexes-types.html" title="11.2. Types d'index">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="indexes.html" title="Chapitre 11. Index">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="indexes-ordering.html" title="11.4. Index et ORDER BY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">11.2. Types d'index </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 11.4. Index et <code class="literal">ORDER BY</code></td></tr></table></div></div>

## 11\.3\. Index multicolonnes { id="INDEXES-MULTICOLUMN" }

<div class="pgContent"><a id="id-1.5.10.6.2" class="indexterm"></a><p>
   Un index peut porter sur plusieurs colonnes d'une table. Soit, par exemple,
   une table de la forme :
   </p><pre class="programlisting">CREATE TABLE test2 (
  majeur int,
  mineur int,
  nom varchar
);</pre><p>
   (cas d'un utilisateur gardant son répertoire
   <code class="filename">/dev</code> dans une base de données...)
   et que des requêtes comme :
</p><pre class="programlisting">SELECT nom FROM test2 WHERE majeur = <em class="replaceable"><code>constante</code></em> AND mineur = <em class="replaceable"><code>constante</code></em>;</pre><p>
   sont fréquemment exécutées. Il peut alors être souhaitable de définir un
   index qui porte sur les deux colonnes
   <code class="structfield">majeur</code> et
   <code class="structfield">mineur</code>. Ainsi :
</p><pre class="programlisting">CREATE INDEX test2_mm_idx ON test2 (majeur, mineur);</pre><p>
  </p><p>
   Actuellement, seuls les types d'index B-tree, GiST, GIN et BRIN supportent
   les index multicolonnes. Qu'il puisse y avoir plusieurs colonnes clés est
   indépendant de si les colonnes <code class="literal">INCLUDE</code> peuvent être
   ajoutées à l'index. Les index peuvent avoir jusqu'à 32 colonnes en
   incluant les colonnes <code class="literal">INCLUDE</code>. Cette limite peut être
   modifiée à la compilation de <span class="productname">PostgreSQL</span>. Voir
   le fichier <code class="filename">pg_config_manual.h</code>.
  </p><p>
   Un index B-tree multicolonne peut être utilisé avec des conditions de
   requêtes impliquant un sous-ensemble quelconque de colonnes de l'index.
   L'index est toutefois plus efficace lorsqu'il y a des contraintes sur les
   premières colonnes (celles de gauche). La règle exacte est la suivante :
   les contraintes d'égalité sur les premières colonnes, et toute contrainte
   d'inégalité sur la première colonne qui ne possède pas de contrainte d'égalité
   est utilisée pour limiter la partie parcourue de l'index. Les contraintes sur
   les colonnes à droite de ces colonnes sont vérifiées dans l'index donc elles
   éviteront toujours à perdre du temps à visiter la table, mais elles ne
   réduiront pas nécessairement la partie de l'index qui doit être visitée. Si un
   parcours d'index B-tree peut appliquer l'optimisation <span class="foreignphrase"><em class="foreignphrase">skip
   scan</em></span> de manière efficace, il appliquera toutes les contraintes
   de colonne lors de la navigation au travers de l'index via des recherches
   répétées d'index. Ceci peut réduire la partie à lire de l'index, même si une
   ou plusieurs colonnes (avant la colonne d'index la moins significative pour le
   prédicat de la requête) manque une contrainte d'égalité standard.
   L'optimisation <span class="foreignphrase"><em class="foreignphrase">skip scan</em></span> fonctionne en générant
   une contrainte interne d'égalité dynamique, qui correspond à toutes les
   valeurs possibles dans une colonne d'index (uniquement pour une colonne à qui
   il manque une contrainte d'égalité venant du prédicat de la requête, et
   seulement quand la contrainte générée peut être utilisée avec une constrainte
   de colonne ultérieure du prédicat de requête).
  </p><p>
   Par exemple, étant donné un index sur <code class="literal">(x, y)</code>, et une
   condition de requête <code class="literal">WHERE y = 7700</code>, un parcours d'index
   B-tree pourrait être capable d'appliquer l'optimisation <span class="foreignphrase"><em class="foreignphrase">skip
   scan</em></span>. Ceci survient généralement quand l'optimiseur de
   requête s'attend à ce que des recherches répétées de <code class="literal">WHERE x = N AND
   y = 7700</code> pour chaque valeur possible de <code class="literal">N</code> (ou
   pour chaque valeur de <code class="literal">x</code> qui est réellement enregistrée
   dans l'index) soient l'approche la plus rapides, étant donné les index
   disponibles sur la table. Cette approche est généralement réalisée uniquement
   s'il y a peu de valeurs <code class="literal">x</code> au point que l'optimiseur
   s'attend à ce que le parcours ignore une majeure partie de l'index (parce que
   la plupart des blocs feuilles ne peut pas contenir les lignes intéressantes).
   S'il existe plus de valeurs <code class="literal">x</code> distinctes, alors l'index
   complet devra être parcouru, donc dans la plupart des cas, l'optimiseur
   préférera un parcours séquentiel de la table, plutôt que d'utiliser l'index.
  </p><p>
   L'optimisation <span class="foreignphrase"><em class="foreignphrase">skip scan</em></span> peut aussi êre
   appliquée de façon sélective, lors des parcours de B-tree qui ont au moins
   quelques contraintes utiles provenant du prédicat de la requête.
  </p><p>
   Par exemple, avec un index sur <code class="literal">(a, b, c)</code> et une condition
   de requête <code class="literal">WHERE a = 5 AND b &gt;= 42 AND c &lt; 77</code>,
   l'index pourraît être parcouru de la première entrée avec
   <code class="literal">a</code> = 5 et <code class="literal">b</code> = 42 jusqu'à la dernière
   entrée avec <code class="literal">a</code> = 5. Les entrées d'index avec
   <code class="literal">c</code> &gt;= 77 n'auront jamais besoin d'être filtrées au
   niveau de latable, mais il pourrait être profitable de les ignorer dans
   l'index. Lorsque l'optimisation <span class="foreignphrase"><em class="foreignphrase">skip scan</em></span> est
   utilisée, le parcours commence une nouvelle recherche dans l'index à la fin
   du groupe <code class="literal">a</code> = 5 et <code class="literal">b</code> = N (c'est-à-dire
   de la position dans l'index où la première ligne <code class="literal">a = 5 AND b = N AND
   c &gt;= 77</code> apparaît), jusqu'au début du prochain groupe identique
   (c'est-à-dire la position dans l'index où la première ligne <code class="literal">a = 5
   AND b = N + 1</code> apparaît).
  </p><p>
   Un index GiST multicolonne peut être utilisé avec des conditions de
   requête qui impliquent un sous-ensemble quelconque de colonnes de l'index. Les
   conditions sur des colonnes supplémentaires restreignent les entrées renvoyées
   par l'index, mais la condition sur la première colonne est la plus importante
   pour déterminer la part de l'index parcourue. Un index GiST est
   relativement inefficace si sa première colonne n'a que quelques valeurs
   distinctes, même s'il y a beaucoup de valeurs distinctes dans les colonnes
   supplémentaires.
  </p><p>
   Un index multicolonne GIN peut être utilisé avec des conditions de requête
   qui impliquent tout sous-ensemble des colonnes de l'index. Contrairement à
   B-tree ou GiST, la qualité de la recherche dans l'index est identique quelles que
   soient les colonnes de l'index que la requête utilise.
  </p><p>
   Un index BRIN multicolonne peut être utilisé avec des conditions dans la
   requête qui impliquent tout sous-ensemble de colonnes dans l'index. Comme
   GIN et contrairement à B-tree ou GiST, l'efficacité de la recherche par
   l'index est la même quelles que soient les colonnes utilisées dans les conditions
   de la requête. La seule raison d'avoir plusieurs index BRIN au lieu d'un
   index BRIN multicolonne sur une table est d'avoir un paramétrage de
   stockage <code class="literal">pages_per_range</code> différent.
  </p><p>
   Chaque colonne doit évidemment être utilisée avec des opérateurs appropriés
   au type de l'index ; les clauses qui impliquent d'autres opérateurs ne
   sont pas prises en compte.
  </p><p>
   Il est préférable d'utiliser les index multicolonnes avec parcimonie. Dans la
   plupart des cas, un index sur une seule colonne est suffisant et préserve
   espace et temps. Les index de plus de trois colonnes risquent fort
   d'être inefficaces, sauf si l'utilisation de cette table est extrêmement
   stylisée. Voir aussi la <a class="xref" href="indexes-bitmap-scans.html" title="11.5. Combiner des index multiples">Section 11.5</a> et
   <a class="xref" href="indexes-index-only-scans.html" title="11.9. Parcours d'index seul et index couvrants">Section 11.9</a> pour les
   discussions sur les mérites des différentes configurations d'index.
  </p></div>
