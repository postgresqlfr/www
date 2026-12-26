<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>7.6. LIMIT et OFFSET</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="queries-order.html" title="7.5. Tri des lignes (ORDER BY)" /><link rel="next" href="queries-values.html" title="7.7. Listes VALUES" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="queries.html">Requêtes</a></span> » <span class="breadcrumb-node"><code class="literal">LIMIT</code> et <code class="literal">OFFSET</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="queries-order.html" title="7.5. Tri des lignes (ORDER BY)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="queries.html" title="Chapitre 7. Requêtes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="queries-values.html" title="7.7. Listes VALUES">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">7.5. Tri des lignes (<code class="literal">ORDER BY</code>) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 7.7. Listes <code class="literal">VALUES</code></td></tr></table></div><div class="sect1" id="QUERIES-LIMIT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">7.6. <code class="literal">LIMIT</code> et <code class="literal">OFFSET</code> <a href="#QUERIES-LIMIT" class="id_link">#</a></h2></div></div></div><a id="id-1.5.6.10.2" class="indexterm"></a><a id="id-1.5.6.10.3" class="indexterm"></a><p>
     <code class="literal">LIMIT</code> et <code class="literal">OFFSET</code> vous permettent de retrouver seulement
     une portion des lignes générées par le reste de la requête :
     </p><pre class="synopsis">SELECT <em class="replaceable"><code>liste_selection</code></em>
    FROM <em class="replaceable"><code>expression_table</code></em>
    [<span class="optional"> ORDER BY ...</span>]
    [<span class="optional"> LIMIT { <em class="replaceable"><code>nombre</code></em> | ALL } </span>] [<span class="optional">OFFSET <em class="replaceable"><code>nombre</code></em></span>]</pre><p>
  </p><p>
   Si un nombre limite est donné, pas plus que ce nombre de lignes ne sera renvoyé
   (mais peut-être moins si la requête récupère moins de lignes). <code class="literal">LIMIT
   ALL</code> revient à ne pas spécifier la clause <code class="literal">LIMIT</code>.
  </p><p>
   <code class="literal">OFFSET</code> indique de passer ce nombre de lignes avant de renvoyer
   les lignes restantes. <code class="literal">OFFSET 0</code> revient à oublier la clause
   <code class="literal">OFFSET</code>, tout comme <code class="literal">OFFSET</code> avec un argument
   NULL.
  </p><p>
   Si à la fois <code class="literal">OFFSET</code> et <code class="literal">LIMIT</code>
   apparaissent, alors les <code class="literal">OFFSET</code> lignes sont laissées avant de
   commencer le renvoi des <code class="literal">LIMIT</code> lignes.
  </p><p>
   Lors de l'utilisation de <code class="literal">LIMIT</code>, il est important d'utiliser une
   clause <code class="literal">ORDER BY</code> contraignant les lignes résultantes dans un ordre
   unique. Sinon, vous obtiendrez un sous-ensemble non prévisible de lignes de
   la requête. Vous pourriez demander les lignes de 10 à 20, mais dans quel
   ordre ? L'ordre est inconnu si vous ne spécifiez pas <code class="literal">ORDER
   BY</code>.
  </p><p>
   L'optimiseur de requêtes prend <code class="literal">LIMIT</code> en compte lors de la
   génération des plans de requêtes, de façon à ce que vous obteniez
   différents plans (avec différents ordres de lignes) suivant ce que vous
   donnez à <code class="literal">LIMIT</code> et <code class="literal">OFFSET</code>. Du coup, utiliser des
   valeurs <code class="literal">LIMIT</code>/<code class="literal">OFFSET</code> différentes pour sélectionner
   des sous-ensembles différents d'un résultat de requête <span class="emphasis"><em>donnera des
   résultats inconsistants</em></span> sauf si vous forcez un ordre de
   résultat prévisible avec <code class="literal">ORDER BY</code>. Ceci n'est pas un bogue ;
   c'est une conséquence inhérente au fait que le SQL ne promette pas de
   délivrer les résultats d'une requête dans un ordre particulier sauf si
   <code class="literal">ORDER BY</code> est utilisé pour contraindre l'ordre.
  </p><p>
   Les lignes passées par une clause <code class="literal">OFFSET</code> devront toujours être
   traitées à l'intérieur du serveur ; du coup, un <code class="literal">OFFSET</code>
   important peut être inefficace.
  </p></div></div></body></html>