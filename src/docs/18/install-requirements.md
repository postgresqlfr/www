---
title: "17.1. Prérequis"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="installation.html">Procédure d'installation depuis le code source</a></span> » <span class="breadcrumb-node">Prérequis</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/install-requirements.html">17</a> / <a href="../16/install-requirements.html">16</a> / <a href="../15/install-requirements.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="installation.html" title="Chapitre 17. Procédure d&#x27;installation depuis le code source"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 17. Procédure d&#x27;installation depuis le code source</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="installation.html" title="Chapitre 17. Procédure d&#x27;installation depuis le code source"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/install-requirements.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="install-getsource.html" title="17.2. Obtenir les sources">17.2. Obtenir les sources <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 17\.1\. Prérequis { id="INSTALL-REQUIREMENTS" }

<div class="pgContent"><p>
   En général, les plateformes Unix modernes sont capables
   d'exécuter <span class="productname">PostgreSQL</span>.
   Les plateformes sur lesquelles des tests ont été effectués sont décrites
   dans la <a class="xref" href="supported-platforms.html" title="17.6. Plateformes supportées">Section 17.6</a> ci-après.
  </p><p>
   Les logiciels suivants sont nécessaires pour compiler
   <span class="productname">PostgreSQL</span> :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <a id="id-1.6.4.4.3.2.1.1.1" class="indexterm"></a>

      <acronym class="acronym">GNU</acronym> <span class="application">make</span> version 3.81 (ou
      une version plus récente) est nécessaire ; les autres programmes
      <span class="application">make</span> ou les versions plus anciennes de
      <acronym class="acronym">GNU</acronym> <span class="application">make</span> <span class="emphasis"><em>ne</em></span>
      fonctionnent <span class="emphasis"><em>pas</em></span>.
      (<acronym class="acronym">GNU</acronym> <span class="application">make</span> est parfois installé sous le nom
      <code class="filename">gmake</code>). Pour
      connaître la version utilisée, saisir
</p><pre class="screen"><strong class="userinput"><code>make --version</code></strong></pre><p>
     </p></li><li class="listitem"><p>
      <a id="id-1.6.4.4.3.2.2.1.1" class="indexterm"></a>

      Alternativement, <span class="productname">PostgreSQL</span> peut être installé en
      utilisant <a class="ulink" href="https://mesonbuild.com/" target="_top">Meson</a>.
      C'est la seule option pour compiler <span class="productname">PostgreSQL</span> sur
      Windows en utilisant <span class="productname">Visual Studio</span>. Pour les autres
      plateformes, l'utilisation de <span class="application">Meson</span> est actuellement
      expérimentale. Si vous choisissez
      d'utiliser <span class="application">Meson</span>, alors vous n'avez pas besoin de
      <acronym class="acronym">GNU</acronym> <span class="application">make</span>, mais les autres prérequis
      ci-dessous sont toujours nécessaires.
     </p><p>
      La version minimale requise de <span class="application">Meson</span> est 0.54.
     </p></li><li class="listitem"><p>
      Il est nécessaire d'avoir un compilateur C
      <acronym class="acronym">ISO</acronym>/<acronym class="acronym">ANSI</acronym> (au minimum compatible
      avec C99). Une version récente de
      <span class="productname">GCC</span> est recommandée, mais
      <span class="productname">PostgreSQL</span> est connu pour compiler avec de
      nombreux compilateurs de différents vendeurs.
     </p></li><li class="listitem"><p>
      <span class="application">tar</span> est requis pour déballer la distribution
      des sources, associé à <span class="application">gzip</span> ou
      <span class="application">bzip2</span>.
     </p></li><li class="listitem"><p>
      <a id="id-1.6.4.4.3.2.5.1.1" class="indexterm"></a>
      <a id="id-1.6.4.4.3.2.5.1.2" class="indexterm"></a>
      <a id="id-1.6.4.4.3.2.5.1.3" class="indexterm"></a>
      <a id="id-1.6.4.4.3.2.5.1.4" class="indexterm"></a>

      <span class="application">Flex</span> et <span class="application">Bison</span>
      sont requis. D'autres
      programmes, comme <span class="application">lex</span> et
      <span class="application">yacc</span> ne peuvent pas être utilisés.
      <span class="application">Bison</span> doit être au moins en version 2.3.
     </p></li><li class="listitem"><p>
      <a id="id-1.6.4.4.3.2.6.1.1" class="indexterm"></a>

      <span class="application">Perl</span> 5.14 ou ultérieur est nécessaire lors du
      processus de construction ainsi que pour exécuter certaines suites de
      tests. (Ce prérequis est séparé du prérequis pour la construction de
      <span class="application">PL/Perl</span> ; voir ci-dessous.)
     </p></li><li class="listitem"><p>
      <a id="id-1.6.4.4.3.2.7.1.1" class="indexterm"></a>
      <a id="id-1.6.4.4.3.2.7.1.2" class="indexterm"></a>

      La bibliothèque <acronym class="acronym">GNU</acronym> <span class="productname">Readline</span> est
      utilisée par défaut. Elle permet à <span class="application">psql</span>
      (l'interpréteur de ligne de commandes SQL de PostgreSQL) de se souvenir de
      chaque commande saisie, et permet d'utiliser les flèches du clavier
      pour rappeler et éditer les commandes précédentes. C'est très
      pratique et fortement recommandé.
      Si vous n'en voulez pas, vous devrez renseigner l'option
      <code class="option">--without-readline</code> lors de l'appel à
      la commande <code class="filename">configure</code>. Une alternative possible est
      l'utilisation de la bibliothèque <code class="filename">libedit</code> sous licence
      BSD, développée au départ sur <span class="productname">NetBSD</span>. La
      bibliothèque <code class="filename">libedit</code> est compatible
      GNU <span class="productname">Readline</span>, et est utilisée si cette dernière
      n'est pas trouvée, ou si l'option <code class="option">--with-libedit-preferred</code>
      est fournie à <code class="filename">configure</code>. Si vous utilisez une
      distribution Linux à base de paquets, et que ceux de
      <code class="literal">readline</code> et <code class="literal">readline-devel</code> sont
      séparés, il faut impérativement installer les deux.
     </p></li><li class="listitem"><p>
      <a id="id-1.6.4.4.3.2.8.1.1" class="indexterm"></a>

      La bibliothèque de compression <span class="productname">zlib</span> est
      utilisée par défaut. Si vous n'en voulez pas, il faut préciser
      <code class="option">--without-zlib</code> à
      <code class="filename">configure</code>. Cela a pour conséquence de désactiver le
      support des archives compressées dans <span class="application">pg_dump</span> et
      <span class="application">pg_restore</span>.
     </p></li><li class="listitem"><p>
      La bibliothèque ICU est utilisée par défaut.
      Si vous ne voulez pas l'utiliser, alors vous devez
      préciser l'option <code class="option">--without-icu</code> à
      <code class="filename">configure</code>. Utiliser cette option désactive le support
      de la fonctionnalité de collation ICU (voir <a class="xref" href="collation.html" title="23.2. Support des collations">Section 23.2</a>).
     </p><p>
      Le support ICU nécessite l'installation du paquet
      <span class="productname">ICU4C</span>.  La version minimale requise est
      actuellement <span class="productname">ICU4C</span> 4.2.
     </p><p>
      Par défaut,
      <span class="productname">pkg-config</span><a id="id-1.6.4.4.3.2.9.3.2" class="indexterm"></a>
      sera utilisé pour trouver les options requises de compilation. Ceci est
      supporté pour <span class="productname">ICU4C</span> version 4.6 et supérieure.
      Pour les versions plus anciennes, les variables <code class="envar">ICU_CFLAGS</code>
      et <code class="envar">ICU_LIBS</code> doivent être précisées à
      <code class="filename">configure</code>, comme dans cet exemple :
      </p><pre class="programlisting">./configure ... ICU_CFLAGS='-I/some/where/include' ICU_LIBS='-L/some/where/lib -licui18n -licuuc -licudata' </pre><p>
      (Si <span class="productname">ICU4C</span> est dans le chemin de recherche pas
      défaut pour le compilateur, alors vous devez toujours préciser des chaines
      non vides afin d'éviter d'utiliser <span class="productname">pkg-config</span>,
      par exemple : <code class="literal">ICU_CFLAGS=' '</code>.)
     </p></li></ul></div><p>
  </p><p>
   Les paquets suivants sont optionnels. S'ils ne sont pas obligatoires lors
   d'une compilation par défaut de <span class="productname">PostgreSQL</span>,
   ils le deviennent lorsque certaines options sont utilisées, comme cela
   est expliqué par la suite.

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Pour compiler le langage procédural <span class="application">PL/Perl</span>,
      une installation complète de <span class="productname">Perl</span>,
      comprenant la bibliothèque <code class="filename">libperl</code> et les
      fichiers d'en-tête est nécessaire.
      La version minimale requise est <span class="productname">Perl</span> 5.14.
     </p><p>
      Comme <span class="application">PL/Perl</span> est une bibliothèque partagée,
      la bibliothèque <a id="id-1.6.4.4.4.2.1.2.2" class="indexterm"></a>
      <code class="filename">libperl</code> doit aussi être partagée sur la plupart des
      plateformes. C'est désormais le choix par défaut dans les versions
      récentes de <span class="productname">Perl</span>, mais ce ne l'était pas
      dans les versions plus anciennes ; dans tous les cas, c'est du ressort de
      celui qui a installé Perl chez vous.
      <code class="filename">configure</code> échouera si la
      compilation de <span class="application">PL/Perl</span> est sélectionnée, mais
      qu'il ne trouve pas une bibliothèque partagée
      <code class="filename">libperl</code>.
      Dans ce cas, vous devrez recompiler et
      installer <span class="productname">Perl</span> manuellement pour être capable
      de compiler <span class="application">PL/Perl</span>. Lors du processus de
      configuration pour <span class="productname">Perl</span>, demandez une
      bibliothèque partagée.
     </p><p>
      Si vous avez l'intention d'avoir plus qu'une utilisation occasionnelle
      de <span class="application">PL/Perl</span>, vous devez vous assurer que
      l'installation de <span class="productname">Perl</span> a été faite avec
      l'option <code class="literal">usemultiplicity</code> activée (<code class="literal">perl
      -V</code> vous indiquera si c'est le cas).
     </p></li><li class="listitem"><p>
      Pour compiler le langage de programmation serveur <span class="application">PL/Python</span>,
      il faut que <span class="productname">Python</span> soit installé avec les
      fichiers d'en-tête et le module <span class="application">distutils</span>. La
      version minimum requise est <span class="productname">Python</span> 3.6.8.
     </p><p>
      Puisque <span class="application">PL/Python</span> doit être une bibliothèque
      partagée, la bibliothèque
      <a id="id-1.6.4.4.4.2.2.2.2" class="indexterm"></a>
      <code class="filename">libpython</code> doit l'être aussi sur la plupart des
      plateformes. Ce n'est pas le cas des installations par défaut de
      <span class="productname">Python</span> compilées à partir des sources, mais
      une bibliothèque partagée est disponible dans de nombreuses
      distributions de systèmes d'exploitation. <code class="filename">configure</code>
      échouera si la compilation de <span class="application">PL/Python</span> est
      sélectionnée et qu'il ne peut pas trouver une bibliothèque partagée
      <code class="filename">libpython</code>.
      Cela peut impliquer que vous deviez
      soit installer des paquets supplémentaires, soit recompiler
      (une partie de) votre installation <span class="productname">Python</span> pour
      fournir cette bibliothèque partagée. Lors de la compilation à partir
      des sources, lancez le <code class="filename">configure</code> de <span class="productname">Python</span>
      avec l'option <code class="literal">--enable-shared</code>.
     </p></li><li class="listitem"><p>
      Pour compiler le langage procédural
      <span class="application">PL/Tcl</span>, <span class="productname">Tcl</span> doit bien sûr
      être installé. La version minimale requise est <span class="productname">Tcl</span> 8.4.
     </p></li><li class="listitem"><p>
      Pour activer le support de langage natif (<acronym class="acronym">NLS</acronym>), qui
      permet d'afficher les messages d'un programme dans une langue autre que l'anglais,
      une implémentation de l'<acronym class="acronym">API</acronym>
      <span class="application">Gettext</span> est nécessaire.
      Certains systèmes d'exploitation
      l'intègrent (par exemple, <span class="systemitem">Linux</span>,
      <span class="systemitem">NetBSD</span>,
      <span class="systemitem">Solaris</span>) ;
      pour d'autres systèmes, un paquet additionnel peut être téléchargé sur
      <a class="ulink" href="https://www.gnu.org/software/gettext/" target="_top">https://www.gnu.org/software/gettext/</a>.
      Si vous utilisez l'implémentation <span class="application">Gettext</span> des
      bibliothèques C <acronym class="acronym">GNU</acronym>, certains utilitaires nécessiteront
      le paquet <span class="productname">GNU Gettext</span>.
      Il n'est pas nécessaire dans les autres implémentations.
     </p></li><li class="listitem"><p>
      Vous aurez besoin de <span class="productname">OpenSSL</span>, si vous voulez
      utiliser du chiffrement pour vos connexions clientes.
      <span class="productname">OpenSSL</span> est aussi requis pour la génération
      de nombres aléatoires sur les plateformes qui n'ont pas
      <code class="filename">/dev/urandom</code> (sauf Windows). La version minimale
      requise est la 1.1.1.
     </p><p>
      De plus, <span class="productname">LibreSSL</span> est accepté en utilisant la
      couche de compatibilité <span class="productname">OpenSSL</span>. La version
      minimale requise est la 3.4 (provenant d'<span class="systemitem">OpenBSD</span>
      version 7.0).
     </p></li><li class="listitem"><p>
      Vous avez besoin de <span class="application">MIT Kerberos</span> (pour GSSAPI),
      <span class="productname">OpenLDAP</span>, et/ou <span class="application">PAM</span>
      pour bénéficier de l'authentification en utilisant ces services.
     </p></li><li class="listitem"><p>
      Vous avez besoin de <span class="productname">Curl</span> pour construire un
      module qui implémente le
      <a class="link" href="libpq-oauth.html" title="32.20. Support d'OAuth">flux OAuth Device
      Authorization</a> pour les applications clientes.
     </p></li><li class="listitem"><p>
      Vous avez besoin de <span class="productname">LZ4</span> si vous voulez
      disposer de la compression de données avec cette méthode ; voir
      <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TOAST-COMPRESSION">default_toast_compression</a> et
      <a class="xref" href="runtime-config-wal.html#GUC-WAL-COMPRESSION">wal_compression</a>.
     </p></li><li class="listitem"><p>
      Vous avez besoin de <span class="productname">Zstandard</span> si vous voulez
      disposer de la compression de données avec cette méthode ; voir
      <a class="xref" href="runtime-config-wal.html#GUC-WAL-COMPRESSION">wal_compression</a>.
      La version minimale requise est 1.4.0.
     </p></li><li class="listitem"><p>
      Pour compiler la documentation <span class="productname">PostgreSQL</span>,
      il existe un ensemble de prérequis séparé ; voir
      <a class="xref" href="docguide-toolsets.html" title="J.2. Ensemble d'outils">Section J.2</a>.
     </p></li></ul></div><p>
  </p><p>
   Si vous avez besoin de récupérer un paquet <acronym class="acronym">GNU</acronym>, vous le trouverez
   sur votre site miroir local de <acronym class="acronym">GNU</acronym> (voir
   <a class="ulink" href="https://www.gnu.org/order/ftp.html" target="_top">https://www.gnu.org/order/ftp.html</a> pour la liste) ou sur
   <a class="ulink" href="ftp://ftp.gnu.org/gnu/" target="_top">ftp://ftp.gnu.org/gnu/</a>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="installation.html" title="Chapitre 17. Procédure d&#x27;installation depuis le code source"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 17. Procédure d&#x27;installation depuis le code source</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="installation.html" title="Chapitre 17. Procédure d&#x27;installation depuis le code source"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/install-requirements.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="install-getsource.html" title="17.2. Obtenir les sources">17.2. Obtenir les sources <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/install-requirements.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/installation.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
