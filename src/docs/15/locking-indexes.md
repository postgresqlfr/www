---
title: "13.7. Verrous et index"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="mvcc.html">Contrôle d'accès simultané</a></span> » <span class="breadcrumb-node">Verrous et index</span><div class="supported-versions">Supported Versions: <a href="../18/locking-indexes.html">18</a> / <a href="../17/locking-indexes.html">17</a> / <a href="../16/locking-indexes.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="mvcc-caveats.html" title="13.6. Avertissements">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="performance-tips.html" title="Chapitre 14. Conseils sur les performances">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">13.6. Avertissements </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 14. Conseils sur les performances</td></tr></table></div></div>

## 13\.7\. Verrous et index { id="LOCKING-INDEXES" }

<div class="pgContent"><a id="id-1.5.12.10.2" class="indexterm"></a><p>
   Bien que <span class="productname">PostgreSQL</span> fournisse un accès en
   lecture/écriture non bloquant aux données de la table, l'accès en
   lecture/écriture non bloquant n'est pas proposé pour chaque méthode
   d'accès aux index implémentés dans <span class="productname">PostgreSQL</span>.
   Les différents types d'index sont gérés ainsi :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">
      Index B-tree, <acronym class="acronym">GiST</acronym> et <acronym class="acronym">SP-GiST</acronym>
     </span></dt><dd><p>
       Des verrous partagés/exclusifs au niveau page à court terme sont
       utilisés pour les accès en lecture/écriture. Les verrous sont
       relâchés immédiatement après que chaque ligne d'index est
       lue ou insérée. Ces types d'index fournissent la plus grande
       concurrence d'accès, sans condition de verrous mortels.
      </p></dd><dt><span class="term">
      Index hash
     </span></dt><dd><p>
       Des verrous partagés/exclusifs au niveau des blocs de hachage sont
       utilisés pour l'accès en lecture/écriture. Les verrous sont relâchés
       après qu'un bloc a été traité entièrement. Les verrous au niveau bloc
       fournissent une meilleur concurrence d'accès que les verrous au
       niveau index, mais les verrous mortels sont possibles, car les
       verrous sont détenus plus longtemps que l'opération sur l'index.
      </p></dd><dt><span class="term">
      Index <acronym class="acronym">GIN</acronym>
     </span></dt><dd><p>
       Des verrous partagés/exclusifs au niveau page à court terme sont
       utilisés pour les accès en lecture/écriture. Les verrous sont
       relâchés immédiatement après que chaque ligne d'index est
       lue ou insérée. Cependant, notez que l'insertion d'une valeur indexée
       par GIN produit généralement plusieurs insertions de clés d'index
       par ligne, donc GIN peut avoir un travail important à réaliser
       pour l'insertion d'une seule valeur.
      </p></dd></dl></div><p>
  </p><p>
   Actuellement, les index B-tree offrent les meilleures performances pour les
   applications concurrentes. Comme ils ont plus de fonctionnalités que les
   index hash, ils sont le type d'index recommandé pour les applications
   concurrentes qui ont besoin d'indexer des données scalaires. Lors du
   traitement de données non scalaires, les index B-tree ne sont pas utiles.
   Les index GiST, SP-GiST ou GIN doivent être utilisés à la place.
  </p><p>
   L'accès interne aux catalogues systèmes n'est pas réalisée en utilisant le
   niveau d'isolation de la transaction courante. Cela signifie que les objets
   nouvellement créés d'une base, comme les tables, sont visibles aux
   transactions Repeatable Read et Serializable, même si les lignes qu'elles
   contiennent ne le sont pas. À l'inverse, les requêtes qui examinent
   explicitement les catalogues systèmes ne voient pas les lignes représentant
   les objets nouvellement créés en concurrence, dans les plus hauts niveaux
   d'isolation.
  </p></div>
