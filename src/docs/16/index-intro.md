<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>11.1. Introduction</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="indexes.html" title="Chapitre 11. Index" /><link rel="next" href="indexes-types.html" title="11.2. Types d'index" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Introduction</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="indexes.html" title="Chapitre 11. Index">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="indexes.html" title="Chapitre 11. Index">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="indexes-types.html" title="11.2. Types d'index">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 11. Index </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 11.2. Types d'index</td></tr></table></div><div class="sect1" id="INDEX-INTRO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">11.1. Introduction <a href="#INDEX-INTRO" class="id_link">#</a></h2></div></div></div><p>
   Soit une table définie ainsi :
   </p><pre class="programlisting">CREATE TABLE test1 (
    id integer,
    contenu varchar
);</pre><p>
   et une application qui utilise beaucoup de requêtes de la forme :
</p><pre class="programlisting">SELECT contenu FROM test1 WHERE id = <em class="replaceable"><code>constante</code></em>;</pre><p>
   Sans préparation, le système doit lire la table
   <code class="structname">test1</code> dans son intégralité, ligne par ligne, pour
   trouver toutes les lignes qui correspondent. S'il y a beaucoup de lignes
   dans <code class="structname">test1</code>, et que seules quelques lignes
   correspondent à la requête (peut-être même zéro ou une seule), alors,
   clairement, la méthode n'est pas efficace. Mais si le système doit
   maintenir un index sur la colonne <code class="structfield">id</code>, alors il
   peut utiliser une manière beaucoup plus efficace pour trouver les lignes
   recherchées. Il se peut qu'il n'ait ainsi qu'à parcourir quelques niveaux
   d'un arbre de recherche.
  </p><p>
   Une approche similaire est utilisée dans la plupart des livres autres que
   ceux de fiction : les termes et concepts fréquemment recherchés par
   les lecteurs sont listés par ordre alphabétique à la fin du livre. Le
   lecteur qui recherche un mot particulier peut facilement parcourir l'index,
   puis aller directement à la page (ou aux pages) indiquée(s). De la même
   façon que l'auteur doit anticiper les sujets que les lecteurs risquent de
   rechercher, il est de la responsabilité du programmeur de prévoir les index
   qui sont utiles.
  </p><p>
   La commande suivante peut être utilisée pour créer un index sur la colonne
   <code class="structfield">id</code> :
</p><pre class="programlisting">CREATE INDEX test1_id_index ON test1 (id);</pre><p>
   Le nom <code class="structname">test1_id_index</code> peut être choisi
   librement, mais il est conseillé de choisir un nom qui rappelle le but
   de l'index.
  </p><p>
   Pour supprimer l'index, on utilise la commande <code class="command">DROP INDEX</code>.
   Les index peuvent être ajoutés et retirés des tables à tout moment.
  </p><p>
   Une fois un index créé, aucune intervention supplémentaire n'est
   nécessaire :
   le système met à jour l'index lorsque la table est modifiée et utilise
   l'index dans les requêtes lorsqu'il pense que c'est plus efficace qu'une
   lecture complète de la table. Il faut néanmoins lancer la commande
   <code class="command">ANALYZE</code> régulièrement pour permettre à l'optimiseur
   de requêtes de prendre les bonnes décisions.
   Voir le <a class="xref" href="performance-tips.html" title="Chapitre 14. Conseils sur les performances">Chapitre 14</a> pour comprendre quand et
   pourquoi l'optimiseur décide d'utiliser ou de ne
   <span class="emphasis"><em>pas</em></span> utiliser un index.
  </p><p>
   Les index peuvent aussi bénéficier aux commandes
   <code class="command">UPDATE</code> et <code class="command">DELETE</code> à
   conditions de recherche. De plus, les index peuvent être utilisés dans les
   jointures. Ainsi, un index défini sur une colonne qui fait partie d'une
   condition de jointure peut aussi accélérer significativement les requêtes avec
   jointures.
  </p><p>
   En général, les index <span class="productname">PostgreSQL</span> peuvent être
   utilisées pour optimiser les requêtes qui contiennent une ou plusieurs
   clauses <code class="literal">WHERE</code> ou <code class="literal">JOIN</code> de la forme

</p><pre class="synopsis">
<em class="replaceable"><code>colonne-indexee</code></em> <em class="replaceable"><code>operateur-indexable</code></em> <em class="replaceable"><code>valeur-comparaison</code></em>
</pre><p>

   Ici, la <em class="replaceable"><code>colonne-indexee</code></em> est n'importe quel colonne
   ou expression de la définition de l'index.
   L'<em class="replaceable"><code>operateur-indexable</code></em> est un opérateur qui est un
   membre de la <em class="firstterm">classe d'opérateurs</em> de l'index pour la
   colonne indexée. (Plus de détails là-dessus ci-dessous.) et la
   <em class="replaceable"><code>valeur-comparaison</code></em> peut être toute expression qui
   n'est pas volatile et ne fait pas référence à la table de l'index.
  </p><p>
   Dans certains cas, l'optimiseur de requêtes peut extraire une clause
   indexable de cette forme à partir d'une autre construction SQL. Un exemple
   simple qui, si la clause originale est

</p><pre class="synopsis">
<em class="replaceable"><code>valeur-comparaison</code></em> <em class="replaceable"><code>operateur</code></em> <em class="replaceable"><code>colonne-indexee</code></em>
</pre><p>

   alors elle peut être inversée dans une forme indexable si
   l'<em class="replaceable"><code>operateur</code></em> original a un opérateur de commutation
   qui est un membre de la classe d'opérateurs de l'index.
  </p><p>
   Créer un index sur une grosse table peut prendre beaucoup de temps. Par
   défaut, <span class="productname">PostgreSQL</span> autorise la lecture
   (<code class="command">SELECT</code>)
   sur la table pendant la création d'un index sur celle-ci, mais interdit les
   écritures (<code class="command">INSERT</code>, <code class="command">UPDATE</code>,
   <code class="command">DELETE</code>). Elles sont bloquées jusqu'à la fin de la
   construction de l'index. Dans des environnements de production, c'est
   souvent inacceptable. Il est possible d'autoriser les écritures en
   parallèle de la création d'un index, mais quelques précautions sont à
   prendre. Pour plus d'informations, voir <a class="xref" href="sql-createindex.html#SQL-CREATEINDEX-CONCURRENTLY" title="Construire des index en parallèle">Construire des index en parallèle</a>.
  </p><p>
   Après la création d'un index, le système doit le maintenir synchronisé avec
   la table. Cela rend plus lourdes les opérations de manipulation de données.
   Les index peuvent aussi empêcher la création de <a class="link" href="storage-hot.html" title="73.7. Heap-Only Tuples (HOT)">heap-only tuples</a>.  C'est pourquoi les index qui
   sont peu, voire jamais, utilisés doivent être supprimés.
  </p></div></div></body></html>