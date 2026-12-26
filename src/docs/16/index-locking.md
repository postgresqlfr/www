<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>64.4. Considérations sur le verrouillage d'index</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="index-scanning.html" title="64.3. Parcours d'index" /><link rel="next" href="index-unique-checks.html" title="64.5. Vérification de l'unicité par les index" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="indexam.html">Définition de l'interface des méthodes d'accès aux index</a></span> » <span class="breadcrumb-node">Considérations sur le verrouillage d'index</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="index-scanning.html" title="64.3. Parcours d'index">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="indexam.html" title="Chapitre 64. Définition de l'interface des méthodes d'accès aux index">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="index-unique-checks.html" title="64.5. Vérification de l'unicité par les index">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">64.3. Parcours d'index </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 64.5. Vérification de l'unicité par les index</td></tr></table></div><div class="sect1" id="INDEX-LOCKING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">64.4. Considérations sur le verrouillage d'index <a href="#INDEX-LOCKING" class="id_link">#</a></h2></div></div></div><p>
   Les méthodes d'accès aux index doivent gérer des mises à jour
   concurrentes de l'index par plusieurs processus.
   Le système principal de <span class="productname">PostgreSQL</span> obtient
   <code class="literal">AccessShareLock</code> sur l'index lors d'un parcours d'index et
   <code class="literal">RowExclusiveLock</code> lors de sa mise à jour (ce qui inclut le
   <code class="command">VACUUM</code> simple). Comme ces types de
   verrous ne sont pas conflictuels, la méthode d'accès est responsable de la
   finesse du verrouillage dont elle a besoin. Un verrou de type
   <code class="literal">ACCESS EXCLUSIVE</code> sur l'intégralité de l'index entier
   n'est posé qu'à la création de l'index, sa destruction ou lors d'un
   <code class="literal">REINDEX</code> (un verrou <code class="literal">SHARE UPDATE
   EXCLUSIVE</code> est pris à la place avec l'option
   <code class="literal">CONCURRENTLY</code>).
  </p><p>
   Construire un type d'index qui supporte les mises à jour concurrentes
   requiert une analyse complète et subtile. Pour les
   types d'index B-tree et hash, on peut lire les implications sur les décisions
   de conception dans
   <code class="filename">src/backend/access/nbtree/README</code> et
   <code class="filename">src/backend/access/hash/README</code>.
  </p><p>
   En plus des besoins de cohérence interne de l'index, les mises à jour
   concurrentes créent des problèmes de cohérence entre la table parente
   (<span class="foreignphrase"><em class="foreignphrase">heap</em></span>)
   et l'index. Comme <span class="productname">PostgreSQL</span> sépare les accès
   et les mises à
   jour de la table et ceux de l'index, il existe des fenêtres temporelles
   pendant lesquelles l'index et l'en-tête peuvent être incohérents. Ce problème
   est géré avec les règles suivantes :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      une nouvelle entrée dans la table est effectuée avant son entrée
      dans l'index. (Un parcours d'index concurrent peut alors ne pas
      voir l'entrée dans la table. Ce n'est pas gênant dans la mesure où un
      lecteur de l'index ne s'intéresse pas à une ligne non validée. Voir
      <a class="xref" href="index-unique-checks.html" title="64.5. Vérification de l'unicité par les index">Section 64.5</a>) ;
     </p></li><li class="listitem"><p>
      lorsqu'une entrée de la table va être supprimée (par <code class="command">VACUUM</code>),
      on doit d'abord supprimer toutes les entrées d'index ;
     </p></li><li class="listitem"><p>
      un parcours d'index doit maintenir
      un lien sur la page d'index contenant le dernier élément renvoyé par
      <code class="function">amgettuple</code>, et <code class="function">ambulkdelete</code> ne peut
      supprimer des entrées de pages liées à d'autres processus. La
      raison figure ci-dessous.
     </p></li></ul></div><p>

   Sans la troisième règle, il serait possible qu'un lecteur d'index voit
   une entrée dans l'index juste avant qu'elle ne soit supprimée par un
   <code class="command">VACUUM</code> et arrive à l'entrée correspondante de
   la table après sa suppression par le <code class="command">VACUUM</code>.
   Cela ne pose aucun problème sérieux si cet élément
   est toujours inutilisé quand le lecteur l'atteint, car tout emplacement
   vide est ignoré par <code class="function">heap_fetch()</code>. Mais que se passe-t-il si
   un troisième moteur a déjà ré-utilisé l'emplacement de l'élément pour quelque
   chose d'autre ? Lors de l'utilisation d'un instantané (<span class="foreignphrase"><em class="foreignphrase">snapshot</em></span>) compatible MVCC, il n'y
   a pas de problème car le nouvel occupant de l'emplacement est certain d'être
   trop récent pour apparaître dans l'instantané.
   En revanche, avec un
   instantané non-compatible MVCC (tel que <code class="literal">SnapshotAny</code>), une
   ligne qui ne correspond pas aux clés de parcours peut être acceptée ou
   retournée. Ce scénario peut être évité en imposant que les clés de parcours
   soient re-confrontées à la table dans tous les cas, mais cela est
   trop coûteux. À la place, un lien sur une page d'index est utilisé comme
   <span class="foreignphrase"><em class="foreignphrase">proxy</em></span> pour indiquer que le
   lecteur peut être <span class="quote">« <span class="quote">en route</span> »</span> depuis l'entrée
   d'index vers l'entrée de table correspondante. Bloquer <code class="function">ambulkdelete</code>
   sur un tel lien assure que <code class="command">VACUUM</code> ne peut pas supprimer
   l'entrée de la table avant que le lecteur n'en ait terminé avec elle. Cette
   solution est peu coûteuse en temps d'exécution, et n'ajoute de surcharge du
   fait du blocage que dans les rares cas où il y a vraiment un conflit.
  </p><p>
   Cette solution requiert que les parcours d'index soient
   <span class="quote">« <span class="quote">synchrones</span> »</span> : chaque ligne de la table doit être récupérée
   immédiatement après récupération de l'entrée d'index correspondante.
   Cela est coûteux pour plusieurs raisons. Un parcours <span class="quote">« <span class="quote">asynchrone</span> »</span>,
   où l'on récupère de nombreux TID depuis l'index et où l'on ne visite la table
   que plus tard, requiert moins de
   surcharge de verrouillage de l'index et autorise un modèle d'accès à
   la table plus efficace. D'après l'analyse ci-dessus,
   l'approche synchrone doit être utilisée pour les instantanés non compatibles avec
   MVCC, mais un parcours asynchrone est possible pour une requête utilisant
   un instantané MVCC.
  </p><p>
   Dans un parcours d'index <code class="function">amgetbitmap</code>, la méthode d'accès
   ne bloque l'index pour aucune des lignes
   renvoyées. C'est pourquoi de tels parcours ne sont fiables
   qu'avec les instantanés compatibles MVCC.
  </p><p>
   Quand le drapeau <code class="structfield">ampredlocks</code> n'est pas en place,
   tout parcours par cette méthode d'accès au sein d'une transaction
   sérialisable acquerra un verrou prédicat non bloquant sur l'index
   complet. Ceci génèrera un conflit de lecture/écriture à l'insertion d'une
   ligne dans cet index par une transaction sérialisable concurrente. Si
   certains motifs de tels conflits sont détectés dans un
   ensemble de transactions sérialisables concurrentes, une de ces transactions
   peut être annulée pour protéger l'intégrité des données. Quand le
   drapeau est en place, il indique que la méthode d'accès
   implémente un verrou prédicat plus fin, qui tend à réduire la fréquence
   d'annulation de telles requêtes.
  </p></div></div></body></html>