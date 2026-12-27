---
title: "F.32. pg_surgery -- réaliser des opérations bas niveau sur les données des relations"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_surgery  --  réaliser des opérations bas niveau sur les données
  des relations</span><div class="supported-versions">Supported Versions: <a href="../18/pgsurgery.html">18</a> / <strong>17</strong> / <a href="../16/pgsurgery.html">16</a> / <a href="../15/pgsurgery.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pgstattuple.html" title="F.31. pgstattuple  --  obtenir des statistiques au niveau ligne">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pgtrgm.html" title="F.33. pg_trgm  -- &#10;  support de la similarité de texte en utilisant la correspondance de trigrammes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.31. pgstattuple  --  obtenir des statistiques au niveau ligne </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> F.33. pg_trgm  -- 
  support de la similarité de texte en utilisant la correspondance de trigrammes</td></tr></table></div></div>

## F\.32\. pg\_surgery \-\- réaliser des opérations bas niveau sur les données des relations { id="PGSURGERY" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgsurgery.html#PGSURGERY-FUNCS">F.32.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="pgsurgery.html#PGSURGERY-AUTHORS">F.32.2. Auteurs</a></span></dt></dl></div><a id="id-1.11.7.43.2" class="indexterm"></a><p>
  Le module <code class="filename">pg_surgery</code> fournit différentes fonctions pour
  réaliser des opérations sur une relation endommagée. Ces fonctions sont
  dangereuses de par leur concept et les utiliser pourrait corrompre
  (ou corrompre encore plus) votre base de données. Par exemple, ces
  fonctions peuvent facilement être utilisées pour rendre une table
  incohérente avec ses propres index, causant des violations de contraintes
  <code class="literal">UNIQUE</code> ou <code class="literal">FOREIGN KEY</code>, voire même de
  rendre des lignes visibles qui, lorsqu'elles sont lues, vont causer un
  crash du serveur de bases de données. Vous devez faire très attention en
  les utilisant. Leur utilisation doit rester pour les cas désespérés.
 </p></div>

### F\.32\.1\. Fonctions { id="PGSURGERY-FUNCS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="function">heap_force_kill(regclass, tid[]) returns void</code>
    </span></dt><dd><p>
      <code class="function">heap_force_kill</code> marque les pointeurs de lignes
      <span class="quote">« <span class="quote">utilisées</span> »</span> comme <span class="quote">« <span class="quote">mortes</span> »</span> sans examiner les
      lignes. Le but de cette fonction est de forcer la suppression de lignes
      autrement inaccessibles. Par exemple :
</p><pre class="programlisting">
test=&gt; select * from t1 where ctid = '(0, 1)';
ERROR:  could not access status of transaction 4007513275
DETAIL:  Could not open file "pg_xact/0EED": No such file or directory.

test=# select heap_force_kill('t1'::regclass, ARRAY['(0, 1)']::tid[]);
 heap_force_kill 
-----------------
 
(1 row)

test=# select * from t1 where ctid = '(0, 1)';
(0 rows)

</pre><p>
    </p></dd><dt><span class="term">
     <code class="function">heap_force_freeze(regclass, tid[]) returns void</code>
    </span></dt><dd><p>
      <code class="function">heap_force_freeze</code> marque les lignes comme gelées
      sans examiner les données des lignes. Le but de cette fonction est de
      rendre accessibles des lignes qui étaient auparavant inaccessibles à
      cause de la corruption des informations de visibilité, ou qui
      empêchaient la réussite d'un vacuum sur la table à cause de corruption
      sur les informations de visibilité. Par exemple :
</p><pre class="programlisting">
test=&gt; vacuum t1;
ERROR:  found xmin 507 from before relfrozenxid 515
CONTEXT:  while scanning block 0 of relation "public.t1"

test=# select ctid from t1 where xmin = 507;
 ctid  
-------
 (0,3)
(1 row)

test=# select heap_force_freeze('t1'::regclass, ARRAY['(0, 3)']::tid[]);
 heap_force_freeze 
-------------------
 
(1 row)

test=# select ctid from t1 where xmin = 2;
 ctid
-------
 (0,3)
(1 row)

</pre><p>
    </p></dd></dl></div></div>

### F\.32\.2\. Auteurs { id="PGSURGERY-AUTHORS" }

<div class="pgContent"><p>
   Ashutosh Sharma <code class="email">&lt;<a class="email" href="mailto:ashu.coek88@gmail.com">ashu.coek88@gmail.com</a>&gt;</code>
  </p></div>
