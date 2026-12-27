---
title: "17.5. Initialisation post-installation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="installation.html">Procédure d'installation depuis le code source</a></span> » <span class="breadcrumb-node">Initialisation post-installation</span><div class="supported-versions">Supported Versions: <a href="../18/install-post.html">18</a> / <a href="../17/install-post.html">17</a> / <a href="../16/install-post.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="install-procedure.html" title="17.4. Procédure d'installation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="supported-platforms.html" title="17.6. Plateformes supportées">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">17.4. Procédure d'installation </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 17.6. Plateformes supportées</td></tr></table></div></div>

## 17\.5\. Initialisation post\-installation { id="INSTALL-POST" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="install-post.html#INSTALL-POST-SHLIBS">17.5.1. Bibliothèques partagées</a></span></dt><dt><span class="sect2"><a href="install-post.html#id-1.6.4.9.3">17.5.2. Variables d'environnement</a></span></dt></dl></div></div>

### 17\.5\.1\. Bibliothèques partagées { id="INSTALL-POST-SHLIBS" }

<div class="pgContent"><a id="id-1.6.4.9.2.2" class="indexterm"></a><p>
  Sur certains systèmes gérant des bibliothèques partagées,
  il faut spécifier comment trouver
  les nouvelles bibliothèques partagées. Les systèmes sur lesquels ce
  n'est <span class="emphasis"><em>pas</em></span> nécessaire comprennent
  <span class="systemitem">FreeBSD</span>,
  <span class="systemitem">HP-UX</span>,
  <span class="systemitem">Linux</span>,
  <span class="systemitem">NetBSD</span>, <span class="systemitem">OpenBSD</span> et
  <span class="systemitem">Solaris</span>.
 </p><p>
  La méthode pour le faire varie selon la plateforme, mais la plus
  répandue consiste à positionner la variable d'environnement
  <code class="envar">LD_LIBRARY_PATH</code> ainsi : avec les shells Bourne
  (<code class="command">sh</code>, <code class="command">ksh</code>, <code class="command">bash</code>, <code class="command">zsh</code>) :
  </p><pre class="programlisting">LD_LIBRARY_PATH=/usr/local/pgsql/lib
export LD_LIBRARY_PATH</pre><p>
    ou en <code class="command">csh</code> ou <code class="command">tcsh</code> :
</p><pre class="programlisting">setenv LD_LIBRARY_PATH /usr/local/pgsql/lib</pre><p>
    Remplacez <code class="literal">/usr/local/pgsql/lib</code> par la valeur donnée à
    <code class="option"><code class="literal">--libdir</code></code> dans l'<a class="xref" href="install-procedure.html#CONFIGURE" title="Configuration">Étape 1</a>.
    Vous pouvez mettre ces commandes dans un script de démarrage tel
    que <code class="filename">/etc/profile</code> ou <code class="filename">~/.bash_profile</code>.
    De bons conseils sur les mises en garde associées à cette
    méthode peuvent être trouvés sur
    <a class="ulink" href="http://xahlee.info/UnixResource_dir/_/ldpath.html" target="_top">http://xahlee.info/UnixResource_dir/_/ldpath.html</a>.
   </p><p>
    Sur certains systèmes, il peut être préférable de renseigner la
    variable d'environnement
    <code class="envar">LD_RUN_PATH</code> <span class="emphasis"><em>avant</em></span>
    la compilation.
   </p><p>
    Avec <span class="systemitem">Cygwin</span>, placez le répertoire
    des bibliothèques dans la variable <code class="envar">PATH</code>, ou déplacez les
    fichiers <code class="filename">.dll</code> dans le répertoire
    <code class="filename">bin</code>.
   </p><p>
    En cas de doute, référez-vous aux pages de man de votre système (peut-être
    <code class="command">ld.so</code> ou <code class="command">rld</code>). Si vous avez
    ultérieurement un message tel que
</p><pre class="screen">psql: error in loading shared libraries
libpq.so.2.1: cannot open shared object file: No such file or directory</pre><p>
    alors cette étape est vraiment nécessaire. Occupez-vous en alors.
   </p><p>
    <a id="id-1.6.4.9.2.8.1" class="indexterm"></a>
    Si votre système d'exploitation est
    <span class="systemitem">Linux</span>
    et que vous avez les accès de superutilisateur, vous pouvez exécuter :
</p><pre class="programlisting">/sbin/ldconfig /usr/local/pgsql/lib</pre><p>
    (ou le répertoire équivalent) après l'installation pour permettre à
    l'éditeur de liens de trouver les bibliothèques partagées plus rapidement.
    Référez-vous aux pages man portant sur <code class="command">ldconfig</code> pour plus
    d'informations. Pour les systèmes d'exploitation <span class="systemitem">FreeBSD</span>, <span class="systemitem">NetBSD</span> et <span class="systemitem">OpenBSD</span>,
    la commande est :
</p><pre class="programlisting">/sbin/ldconfig -m /usr/local/pgsql/lib</pre><p>
    Les autres systèmes d'exploitation ne sont pas connus pour avoir de
    commande équivalente.
   </p></div>

### 17\.5\.2\. Variables d'environnement { id="id-1.6.4.9.3" }

<div class="pgContent"><a id="id-1.6.4.9.3.2" class="indexterm"></a><p>
    Si l'installation a été réalisée dans
    <code class="filename">/usr/local/pgsql</code> ou à un autre chemin hors des
    répertoires où par défaut sont recherchés les exécutables, vous devez ajouter
    <code class="filename">/usr/local/pgsql/bin</code> (ou le répertoire fourni à
    <code class="option"><code class="literal">--bindir</code></code> au moment de l'<a class="xref" href="install-procedure.html#CONFIGURE" title="Configuration">Étape 1</a>)
    dans votre <code class="envar">PATH</code>. À strictement parler, ce n'est pas une obligation, mais
    cela rendra l'utilisation de <span class="productname">PostgreSQL</span> plus confortable.
   </p><p>
    Pour ce faire, ajoutez ce qui suit dans le fichier d'initialisation de
    votre shell, comme
    <code class="filename">~/.bash_profile</code> (ou <code class="filename">/etc/profile</code>, si vous voulez
    que tous les utilisateurs l'aient) :
</p><pre class="programlisting">PATH=/usr/local/pgsql/bin:$PATH
export PATH</pre><p>
    Si vous utilisez le <code class="command">csh</code> ou le <code class="command">tcsh</code>, alors utilisez
    la commande :
</p><pre class="programlisting">set path = ( /usr/local/pgsql/bin $path )</pre><p>
   </p><p>
    <a id="id-1.6.4.9.3.5.1" class="indexterm"></a>
    Pour que votre système trouve la documentation <span class="application">man</span>,
    il vous faut ajouter des lignes telles que celles qui suivent à votre
    fichier d'initialisation du shell, à moins que vous installiez ces pages
    dans un répertoire où elles sont recherchées normalement :
</p><pre class="programlisting">MANPATH=/usr/local/pgsql/share/man:$MANPATH
export MANPATH</pre><p>
   </p><p>
    Les variables d'environnement <code class="envar">PGHOST</code> et <code class="envar">PGPORT</code>
    indiquent aux applications clientes l'hôte et le port du serveur de base.
    Elles surchargent les valeurs utilisées lors de la compilation. Si vous
    exécutez des applications clientes à distance, alors il est plus pratique que
    tous les utilisateurs prévoyant d'utiliser la base de données
    paramètrent <code class="envar">PGHOST</code>. Ce n'est pas une
    obligation, cependant, la configuration peut être communiquée via les
    options de lignes de commande à la plupart des programmes clients.
   </p></div>
