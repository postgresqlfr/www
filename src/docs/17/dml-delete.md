---
title: "6.3. Supprimer des données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="dml.html">Manipulation de données</a></span> » <span class="breadcrumb-node">Supprimer des données</span><div class="supported-versions">Supported Versions: <a href="../18/dml-delete.html">18</a> / <strong>17</strong> / <a href="../16/dml-delete.html">16</a> / <a href="../15/dml-delete.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="dml-update.html" title="6.2. Actualiser les données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dml.html" title="Chapitre 6. Manipulation de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="dml-returning.html" title="6.4. Renvoyer des données provenant de lignes modifiées">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">6.2. Actualiser les données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 6.4. Renvoyer des données provenant de lignes modifiées</td></tr></table></div></div>

## 6\.3\. Supprimer des données { id="DML-DELETE" }

<div class="pgContent"><a id="id-1.5.5.5.2" class="indexterm"></a><a id="id-1.5.5.5.3" class="indexterm"></a><p>
   Les parties précédentes présentent l'ajout et la modification de données.
   Il reste à voir leur suppression quand elles ne sont plus nécessaires.
   Comme pour l'insertion, la suppression ne peut se faire que par ligne
   entière. Le SQL ne propose pas de moyen
   d'accéder à une ligne particulière. C'est pourquoi la suppression de
   lignes se fait en indiquant les conditions à remplir par les lignes à
   supprimer. S'il y a une clé primaire dans la table, alors il est
   possible d'indiquer précisément la ligne à supprimer.
   Mais on peut aussi supprimer un groupe de lignes qui remplissent une
   condition, ou même toutes les lignes d'une table en une fois.
  </p><p>
   Pour supprimer des lignes, on utilise la commande <a class="xref" href="sql-delete.html" title="DELETE"><span class="refentrytitle">DELETE</span></a> ; la syntaxe est très similaire à la
   commande <a class="xref" href="sql-update.html" title="UPDATE"><span class="refentrytitle">UPDATE</span></a>.
  </p><p>
   Par exemple, pour supprimer toutes les lignes de
   la table produits qui ont un prix de 10, on exécute :
</p><pre class="programlisting">DELETE FROM produits WHERE prix = 10;</pre><p>
  </p><p>
   En indiquant simplement :
</p><pre class="programlisting">DELETE FROM produits;</pre><p>
   on supprime toutes les lignes de la table. Attention aux mauvaises
   manipulations !
  </p></div>
