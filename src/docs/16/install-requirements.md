<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>17.1. Prérequis</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source" /><link rel="next" href="install-getsource.html" title="17.2. Obtenir les sources" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="installation.html">Procédure d'installation depuis le code source</a></span> » <span class="breadcrumb-node">Prérequis</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="install-getsource.html" title="17.2. Obtenir les sources">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 17. Procédure d'installation depuis le code source </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 17.2. Obtenir les sources</td></tr></table></div><div class="sect1" id="INSTALL-REQUIREMENTS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">17.1. Prérequis <a href="#INSTALL-REQUIREMENTS" class="id_link">#</a></h2></div></div></div><p>
   En général, les plateformes Unix modernes sont capables
   d'exécuter <span class="productname">PostgreSQL</span>.
   Les plateformes sur lesquelles des tests ont été effectués sont décrites
   dans la <a class="xref" href="supported-platforms.html" title="17.6. Plateformes supportées">Section 17.6</a> ci-après.
  </p><p>
   Les logiciels suivants sont nécessaires pour compiler
   <span class="productname">PostgreSQL</span> :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <a id="id-1.6.4.5.3.2.1.1.1" class="indexterm"></a>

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
      <a id="id-1.6.4.5.3.2.2.1.1" class="indexterm"></a>

      Alternativement, <span class="productname">PostgreSQL</span> peut être installé en
      utilisant <a class="ulink" href="https://mesonbuild.com/" target="_top">Meson</a>. Ceci est
      actuellement expérimental et ne fonctionne uniquement qu'en générant à partir
      d'un dépôt Git (et non pas d'une archive tar de la distribution). Si vous choisissez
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
      <a id="id-1.6.4.5.3.2.5.1.1" class="indexterm"></a>
      <a id="id-1.6.4.5.3.2.5.1.2" class="indexterm"></a>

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
      <a id="id-1.6.4.5.3.2.6.1.1" class="indexterm"></a>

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
      de la fonctionnalité de collation ICU (voir <a class="xref" href="collation.html" title="24.2. Support des collations">Section 24.2</a>).
     </p><p>
      Le support ICU nécessite l'installation du paquet
      <span class="productname">ICU4C</span>.  La version minimale requise est
      actuellement <span class="productname">ICU4C</span> 4.2.
     </p><p>
      Par défaut,
      <span class="productname">pkg-config</span><a id="id-1.6.4.5.3.2.7.3.2" class="indexterm"></a>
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
      la bibliothèque <a id="id-1.6.4.5.4.2.1.2.2" class="indexterm"></a>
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
      version minimum requise est <span class="productname">Python</span> 3.2.
     </p><p>
      Puisque <span class="application">PL/Python</span> doit être une bibliothèque
      partagée, la bibliothèque
      <a id="id-1.6.4.5.4.2.2.2.2" class="indexterm"></a>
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
      requise est la 1.0.1.
     </p></li><li class="listitem"><p>
      Vous avez besoin de <span class="application">MIT Kerberos</span> (pour GSSAPI),
      <span class="productname">OpenLDAP</span>, et/ou <span class="application">PAM</span>
      pour bénéficier de l'authentification en utilisant ces services.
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
   Si vous compilez depuis une arborescence <acronym class="acronym">Git</acronym> et
   non d'un paquet des sources publié, ou pour faire du développement au
   niveau serveur, les paquets suivants seront également nécessaires :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <a id="id-1.6.4.5.5.2.1.1.1" class="indexterm"></a>
      <a id="id-1.6.4.5.5.2.1.1.2" class="indexterm"></a>
      <a id="id-1.6.4.5.5.2.1.1.3" class="indexterm"></a>
      <a id="id-1.6.4.5.5.2.1.1.4" class="indexterm"></a>

      GNU <span class="application">Flex</span> et <span class="application">Bison</span>
      sont nécessaires pour compiler à partir d'un export du Git, ou si vous avez changé
      les fichiers de définition de l'analyseur ou du « scanner ».
      Au besoin, les versions nécessaires sont <span class="application">Flex</span> 2.5.35 ou
      ultérieure et <span class="application">Bison</span> 2.3 ou ultérieure.
      D'autres programmes <span class="application">lex</span> et
      <span class="application">yacc</span> ne peuvent pas être utilisés.
     </p></li><li class="listitem"><p>
      <a id="id-1.6.4.5.5.2.2.1.1" class="indexterm"></a>

      <span class="application">Perl</span> 5.14 ou ultérieur est aussi nécessaire pour
      compiler les sources du Git, ou si vous avez changé les fichiers en entrée pour
      n'importe laquelle des étapes qui utilisent des scripts Perl.
      Sous Windows, <span class="application">Perl</span> est
      nécessaire dans tous les cas. <span class="application">Perl</span> est aussi
      nécessaire pour lancer certains jeux de tests.
     </p></li></ul></div><p>
  </p><p>
   Si vous avez besoin de récupérer un paquet <acronym class="acronym">GNU</acronym>, vous le trouverez
   sur votre site miroir local de <acronym class="acronym">GNU</acronym> (voir
   <a class="ulink" href="https://www.gnu.org/order/ftp.html" target="_top">https://www.gnu.org/order/ftp.html</a> pour la liste) ou sur
   <a class="ulink" href="ftp://ftp.gnu.org/gnu/" target="_top">ftp://ftp.gnu.org/gnu/</a>.
  </p></div></div></body></html>