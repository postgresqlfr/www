<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>Chapitre 50. Tracer la progression de la réplication</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="logicaldecoding-two-phase-commits.html" title="49.10. Support du Two-phase commit pour le décodage logique" /><link rel="next" href="archive-modules.html" title="Chapitre 51. Modules d'archivage" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-node">Tracer la progression de la réplication</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logicaldecoding-two-phase-commits.html" title="49.10. Support du Two-phase commit pour le décodage logique">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="server-programming.html" title="Partie V. Programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="archive-modules.html" title="Chapitre 51. Modules d'archivage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">49.10. Support du Two-phase commit pour le décodage logique </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 51. Modules d'archivage</td></tr></table></div><div class="chapter" id="REPLICATION-ORIGINS"><div class="titlepage"><div><div><h2 class="title">Chapitre 50. Tracer la progression de la réplication</h2></div></div></div><a id="id-1.8.15.2" class="indexterm"></a><a id="id-1.8.15.3" class="indexterm"></a><p>
  Les origines de réplication ont pour but de rendre plus simple les solutions
  de réplication logique utilisant le <a class="link" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)">décodage
   logique</a>. Elles fournissent une solution à deux problèmes
  habituels :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     comment suivre la progression de la
     réplication de manière fiable ;
    </p></li><li class="listitem"><p>
     comment modifier le comportement de la réplication basée sur l'origine
     d'une ligne ; par exemple pour empêcher les boucles dans les
     configurations de réplication bidirectionnelle.
    </p></li></ul></div><p>
 </p><p>
  Les origines de réplication n'ont que deux propriétés, un nom et un
  identifiant. Le nom, qui doit être utilisé pour faire référence à l'origine entre
  les systèmes, est une donnée libre de type <code class="type">text</code>. Il doit être
  utilisé d'une façon qui rend improbable les conflits entre des origines de
  réplication créées par différentes solutions de réplication, par exemple en
  préfixant le nom avec celui de la solution de réplication. L'identifiant est utilisé
  seulement pour éviter d'avoir à stocker la version longue dans les
  situations où l'espace consommé est critique. Il ne doit jamais être partagé
  entre plusieurs systèmes.
 </p><p>
  Les origines de réplication peuvent être créées en utilisant la fonction
  <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-CREATE"><code class="function">pg_replication_origin_create()</code></a>,
  supprimées avec la fonction <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-DROP"><code class="function">pg_replication_origin_drop()</code></a>
  et consultées dans le catalogue système <a class="link" href="catalog-pg-replication-origin.html" title="53.44. pg_replication_origin"><code class="structname">pg_replication_origin</code></a>.
 </p><p>
  Une partie non triviale de la construction d'une solution de réplication est
  le suivi de la progression de la réplication d'une manière fiable.
  Quand le processus d'application des modifications ou l'instance complète
  meurt, il doit être possible de savoir jusqu'où les données ont été
  répliquées. Les solutions naïves, comme la mise à jour d'une ligne pour chaque
  transaction rejouée, ont leurs problèmes, comme une surcharge à l'exécution et
  une fragmentation de la base de données.
 </p><p>
  En utilisant l'infrastructure d'origine de réplication, une session peut
  être marquée comme rejouant depuis un nœud distant (en utilisant la
  fonction <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-SESSION-SETUP">
   <code class="function">pg_replication_origin_session_setup()</code></a>).
  De plus, le <acronym class="acronym">LSN</acronym> et l'horodatage de la validation de toute
  transaction source peuvent être configurés, transaction par transaction, en
  utilisant <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-XACT-SETUP">
   <code class="function">pg_replication_origin_xact_setup()</code></a>. Si cela est
  fait, la progression de la réplication sera conservée de manière pérenne, même
  en cas de crash. La progression du rejeu pour toutes les origines de
  réplication peut être visualisée dans la vue <a class="link" href="view-pg-replication-origin-status.html" title="54.18. pg_replication_origin_status">
   <code class="structname">pg_replication_origin_status</code></a>. Le
  progrès d'une origine précise, par exemple lors de la reprise de la
  réplication, peut se faire en utilisant la fonction <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-PROGRESS">
   <code class="function">pg_replication_origin_progress()</code></a> pour
  toute origine ou la fonction <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-SESSION-PROGRESS">
   <code class="function">pg_replication_origin_session_progress()</code></a>
  pour l'origine configurée dans la session courante.
 </p><p>
  Dans les topologies de réplication plus complexes que la réplication d'un
  système vers un autre système, un autre problème peut être
  la difficulté d'éviter la réplication de lignes déjà rejouées. Ceci peut mener
  à des cycles et une mauvaise efficacité dans la réplication. Les origines de
  réplication fournissent un mécanisme optionnel pour reconnaître et empêcher
  cela. Lorsqu'elles sont configurées en utilisant les fonctions évoquées
  dans le paragraphe précédent, chaque modification et chaque transaction
  passée aux fonctions de rappel (<span class="foreignphrase"><em class="foreignphrase">callbacks</em></span>)
  des plugins en sortie (voir <a class="xref" href="logicaldecoding-output-plugin.html" title="49.6. Plugins de sortie de décodage logique">Section 49.6</a>)
  générées par la session sont
  tracées avec l'origine de réplication de la session qui les a générées. Ceci
  permet de les traiter différemment par le plugin de sortie, et par exemple
  d'ignorer toutes les lignes qui ne proviennent pas de l'origine. De plus, la
  fonction de rappel <a class="link" href="logicaldecoding-output-plugin.html#LOGICALDECODING-OUTPUT-PLUGIN-FILTER-ORIGIN" title="49.6.4.7. Fonction de filtre sur l'origine">
   <code class="function">filter_by_origin_cb</code></a> peut être utilisée
  pour filtrer le flux de modifications de décodage logique basé sur la
  source. Bien que moins flexible, le filtre via cette fonction est
  considérablement plus efficace que le filtre d'un plugin de sortie.
 </p></div></div></body></html>