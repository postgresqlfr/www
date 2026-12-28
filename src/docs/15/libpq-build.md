---
title: "34.21. Construire des applications avec libpq"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Construire des applications avec
   <span class="application">libpq</span></span><div class="supported-versions">Supported Versions: <a href="../18/libpq-build.html">18</a> / <a href="../17/libpq-build.html">17</a> / <a href="../16/libpq-build.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="libpq-threading.html" title="34.20. Comportement des programmes threadés"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 34.20. Comportement des programmes threadés</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 34. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/libpq-build.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-example.html" title="34.22. Exemples de programmes">34.22. Exemples de programmes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 34\.21\. Construire des applications avec <span class="application">libpq</span> { id="LIBPQ-BUILD" }

<div class="pgContent"><a id="id-1.7.3.28.2" class="indexterm"></a><p>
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="libpq-threading.html" title="34.20. Comportement des programmes threadés"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 34.20. Comportement des programmes threadés</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 34. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/libpq-build.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-example.html" title="34.22. Exemples de programmes">34.22. Exemples de programmes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/libpq-build.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/libpq.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
