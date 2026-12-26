<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>34.21. Construire des applications avec libpq</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="libpq-threading.html" title="34.20. Comportement des programmes threadés" /><link rel="next" href="libpq-example.html" title="34.22. Exemples de programmes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Construire des applications avec
   <span class="application">libpq</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-threading.html" title="34.20. Comportement des programmes threadés">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 34. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-example.html" title="34.22. Exemples de programmes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">34.20. Comportement des programmes threadés </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 34.22. Exemples de programmes</td></tr></table></div><div class="sect1" id="LIBPQ-BUILD"><div class="titlepage"><div><div><h2 class="title" style="clear: both">34.21. Construire des applications avec
   <span class="application">libpq</span> <a href="#LIBPQ-BUILD" class="id_link">#</a></h2></div></div></div><a id="id-1.7.3.28.2" class="indexterm"></a><p>
   Pour construire (c'est-à-dire compiler et lier) un programme utilisant
   <span class="application">libpq</span>, vous avez besoin de faire tout ce qui
   suit :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Ajoutez le fichier d'en-tête <code class="filename">libpq-fe.h</code> :
      </p><pre class="programlisting">#include &lt;libpq-fe.h&gt;
      </pre><p>
      Si vous ne le faites pas, alors vous obtiendrez normalement des messages
      d'erreurs similaires à :
      </p><pre class="screen">foo.c: In function `main':
       foo.c:34: `PGconn' undeclared (first use in this function)
       foo.c:35: `PGresult' undeclared (first use in this function)
       foo.c:54: `CONNECTION_BAD' undeclared (first use in this function)
       foo.c:68: `PGRES_COMMAND_OK' undeclared (first use in this function)
       foo.c:95: `PGRES_TUPLES_OK' undeclared (first use in this function)
      </pre><p>
     </p></li><li class="listitem"><p>
      Faites pointer votre compilateur sur le répertoire où les fichiers d'en-tête
      de <span class="productname">PostgreSQL</span> ont été installés, en lui
      fournissant l'option <code class="literal">-I<em class="replaceable"><code>répertoire</code></em>
      </code> (dans certains cas, le compilateur cherchera dans le
      répertoire en question par défaut, donc vous pouvez omettre cette
      option). Par exemple, votre ligne de commande de compilation devrait
      ressembler à ceci :
      </p><pre class="programlisting">cc -c -I/usr/local/pgsql/include testprog.c
      </pre><p>
      Si vous utilisez des makefiles, alors ajoutez cette option à la variable
      <code class="varname">CPPFLAGS</code> :
      </p><pre class="programlisting">CPPFLAGS += -I/usr/local/pgsql/include
      </pre><p>
     </p><p>
      S'il y a une chance que votre programme soit compilé par
      d'autres utilisateurs, alors vous ne devriez pas coder en dur
      l'emplacement du répertoire. À la place, vous pouvez exécuter l'outil
      <code class="command">pg_config</code><a id="id-1.7.3.28.3.2.2.2.2" class="indexterm"></a> pour trouver
      où sont placés les fichiers d'en-tête sur le système local :
      </p><pre class="screen"><code class="prompt">$</code> pg_config --includedir
      <code class="computeroutput">/usr/local/include</code>
      </pre><p>
     </p><p>
      Si vous avez installé <code class="command">pkg-config</code>
      <a id="id-1.7.3.28.3.2.2.3.2" class="indexterm"></a>, vous pouvez lancer à la place :
      </p><pre class="screen">
       <code class="prompt">$</code> pkg-config --cflags libpq
       <code class="computeroutput">-I/usr/local/include</code>
      </pre><p>
      Notez que l'option <code class="option">-I</code> sera déjà précisée au début du chemin.
     </p><p>
      Une erreur dans la spécification de la bonne option au compilateur
      résultera en un message d'erreur tel que
      </p><pre class="screen">testlibpq.c:8:22: libpq-fe.h: No such file or directory
      </pre><p>
     </p></li><li class="listitem"><p>
      Lors de l'édition des liens du programme final, spécifiez l'option
      <code class="literal">-lpq</code> de façon à ce que
      les bibliothèques <span class="application">libpq</span> soient intégrées, ainsi
      que l'option <code class="literal">-L<em class="replaceable"><code>répertoire</code></em></code>
      pour faire pointer le compilateur vers le répertoire où les bibliothèques
      <span class="application">libpq</span> résident. (Là encore le compilateur
      cherchera certains répertoires par défaut). Pour une portabilité maximale,
      placez l'option <code class="option">-L</code> avant l'option <code class="option">-lpq</code>.
      Par exemple :
      </p><pre class="programlisting">cc -o testprog testprog1.o testprog2.o -L/usr/local/pgsql/lib -lpq
      </pre><p>
     </p><p>
      Vous pouvez aussi récupérer le répertoire des bibliothèques en utilisant
      <code class="command">pg_config</code> :
      </p><pre class="screen"><code class="prompt">$</code> pg_config --libdir
       <code class="computeroutput">/usr/local/pgsql/lib</code>
      </pre><p>
     </p><p>
      Ou utiliser de nouveau <code class="command">pkg-config</code> :
      </p><pre class="screen">
       <code class="prompt">$</code> pkg-config --libs libpq
       <code class="computeroutput">-L/usr/local/pgsql/lib -lpq</code>
      </pre><p>
      Notez aussi que cela affiche les options complètes, pas seulement le
      chemin.
     </p><p>
      Les messages d'erreurs liés à des problèmes de ce style
      pourraient ressembler à ce qui suit.
      </p><pre class="screen">testlibpq.o: In function `main':
       testlibpq.o(.text+0x60): undefined reference to `PQsetdbLogin'
       testlibpq.o(.text+0x71): undefined reference to `PQstatus'
       testlibpq.o(.text+0xa4): undefined reference to `PQerrorMessage'
      </pre><p>
      Ceci signifie que vous avez oublié <code class="option">-lpq</code>.
      </p><pre class="screen">/usr/bin/ld: cannot find -lpq
      </pre><p>
      Ceci signifie que vous avez oublié l'option <code class="option">-L</code> ou que
      vous n'avez pas indiqué le bon répertoire.
     </p></li></ul></div><p>
  </p></div></div></body></html>