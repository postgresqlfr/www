<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>70.4. Implantation</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="gin-extensibility.html" title="70.3. Extensibilité" /><link rel="next" href="gin-tips.html" title="70.5. Conseils et astuces sur GIN" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="gin.html">Index GIN</a></span> » <span class="breadcrumb-node">Implantation</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="gin-extensibility.html" title="70.3. Extensibilité">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="gin.html" title="Chapitre 70. Index GIN">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="gin-tips.html" title="70.5. Conseils et astuces sur GIN">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">70.3. Extensibilité </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 70.5. Conseils et astuces sur GIN</td></tr></table></div><div class="sect1" id="GIN-IMPLEMENTATION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">70.4. Implantation <a href="#GIN-IMPLEMENTATION" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="gin-implementation.html#GIN-FAST-UPDATE">70.4.1. Technique GIN de mise à jour rapide</a></span></dt><dt><span class="sect2"><a href="gin-implementation.html#GIN-PARTIAL-MATCH">70.4.2. Algorithme de mise en correspondance partielle</a></span></dt></dl></div><p>
   En interne, un index <acronym class="acronym">GIN</acronym> contient un index B-tree
   construit sur des clés, où chaque clé est une partie d'un ou plusieurs
   éléments indexé (un membre d'un tableau, par exemple) et où chaque
   enregistrement d'une page feuille contient soit un pointeur vers un B-tree
   de pointeurs vers la table (un <span class="quote">« <span class="quote">posting tree</span> »</span>), ou une liste
   simple de pointeurs vers les enregistrements (une <span class="quote">« <span class="quote">posting
   list</span> »</span>) quand la liste est suffisamment courte pour tenir dans un
   seul enregistrement d'index avec la valeur de la clé. <a class="xref" href="gin-implementation.html#GIN-INTERNALS-FIGURE" title="Figure 70.1. Cœur de GIN">Figure 70.1</a> illustre ces composants d'un index GIN.
  </p><p>
   À partir de <span class="productname">PostgreSQL</span> 9.1, des valeurs NULL de
   clé peuvent être incluses dans l'index. Par ailleurs, des NULLs fictifs
   sont inclus dans l'index pour des éléments indexés qui sont NULL ou ne
   contiennent aucune clé d'après <code class="function">extractValue</code>. Cela
   permet des recherches retournant des éléments vides.
  </p><p>
   Les index multi-colonnes <acronym class="acronym">GIN</acronym> sont implantés en
   construisant un seul B-tree sur des valeurs composites (numéro de colonne,
   valeur de clé). Les valeurs de clés pour les différentes colonnes peuvent
   être de types différents.
  </p><div class="figure" id="GIN-INTERNALS-FIGURE"><p class="title"><strong>Figure 70.1. Cœur de GIN</strong></p><div class="figure-contents"><div class="mediaobject"><object type="image/svg+xml" data="gin.svg" width="100%"></object></div></div></div><br class="figure-break" /><div class="sect2" id="GIN-FAST-UPDATE"><div class="titlepage"><div><div><h3 class="title">70.4.1. Technique GIN de mise à jour rapide <a href="#GIN-FAST-UPDATE" class="id_link">#</a></h3></div></div></div><p>
    Mettre à jour un index <acronym class="acronym">GIN</acronym> a tendance à être lent en
    raison de la nature intrinsèque des index inversés : insérer ou
    mettre à jour un ligne de la table peut causer de nombreuses insertions
    dans l'index(une pour chaque clé extraite de l'élément indexé).
    <acronym class="acronym">GIN</acronym> est capable de reporter à plus tard la plupart de
    ce travail en insérant les nouveaux enregistrements dans une liste
    temporaire et non triée des entrées en attente. Quand un vacuum ou
    autoanalyze est déclenché sur la table, ou quand la fonction
    <code class="function">gin_clean_pending_list</code> est appelée, ou si la liste
    en attente devient plus importante que <a class="xref" href="runtime-config-client.html#GUC-GIN-PENDING-LIST-LIMIT">gin_pending_list_limit</a>, les entrées sont déplacées vers
    la structure de données <acronym class="acronym">GIN</acronym> principale en utilisant la
    même technique d'insertion de masse que durant la création de l'index.
    Ceci améliore grandement la vitesse de mise à jour de l'index
    <acronym class="acronym">GIN</acronym>, même en prenant en compte le surcoût engendré au
    niveau du vacuum. De plus, ce travail supplémentaire peut être attribué à
    un processus d'arrière-plan plutôt qu'à la requête en avant-plan.
   </p><p>
    Le principal défaut de cette approche est que les recherches doivent
    parcourir la liste d'entrées en attente en plus de l'index habituel, et
    que, par conséquent, une grande liste d'entrées en attente ralentira les
    recherches de manière significative. Un autre défaut est que, bien que la
    majorité des mises à jour sont rapides, une mise à jour qui rend la liste
    d'attente <span class="quote">« <span class="quote">trop grande</span> »</span> déclenchera un cycle de nettoyage
    immédiat et sera donc bien plus lente que les autres mises à jour. Une
    utilisation appropriée d'autovacuum peut minimiser ces deux problèmes.
   </p><p>
    Si la cohérence des temps de réponse est plus importante que la vitesse de
    mise à jour, l'utilisation de liste d'entrées en attente peut être
    désactivée en désactivant le paramètre de stockage
    <code class="literal">fastupdate</code> pour un index GIN. Voir <a class="xref" href="sql-createindex.html" title="CREATE INDEX"><span class="refentrytitle">CREATE INDEX</span></a> pour plus de détails.
   </p></div><div class="sect2" id="GIN-PARTIAL-MATCH"><div class="titlepage"><div><div><h3 class="title">70.4.2. Algorithme de mise en correspondance partielle <a href="#GIN-PARTIAL-MATCH" class="id_link">#</a></h3></div></div></div><p>
    GIN peut accepter des requêtes de <span class="quote">« <span class="quote">correspondances
    partielles</span> »</span>, dans lesquelles la requête ne détermine pas une
    correspondance parfaite pour une ou plusieurs clés, mais que la
    correspondance tombe à une distance suffisamment proche des valeurs de
    clé (dans l'ordre de tri des clés déterminé par la méthode d'appui
    <code class="function">compare</code>). Au lieu de retourner une valeur de clé à
    mettre en correspondance de façon exacte, la méthode
    <code class="function">extractQuery</code> retourne une valeur de clé qui est la
    limite inférieure de la plage à rechercher, et retourne l'indicateur
    <code class="literal">pmatch</code> positionné à true. La plage de clé est alors
    parcourue en utilisant la méthode <code class="function">comparePartial</code>.
    <code class="function">comparePartial</code> doit renvoyer 0 pour une clé d'index
    correspondante, une valeur négative pour une non-correspondance qui est
    toujours dans la plage de recherche, et une valeur positive si la clé
    d'index est en dehors de la plage de correspondance.
   </p></div></div></div></body></html>