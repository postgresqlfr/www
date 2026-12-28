---
title: "17.5. Initialisation post-installation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="installation.html">Procédure d'installation depuis le code source</a></span> » <span class="breadcrumb-node">Initialisation post-installation</span><div class="supported-versions">Supported Versions: <a href="../18/install-post.html">18</a> / <a href="../17/install-post.html">17</a> / <a href="../16/install-post.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="install-procedure.html" title="17.4. Procédure d&#x27;installation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 17.4. Procédure d&#x27;installation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="installation.html" title="Chapitre 17. Procédure d&#x27;installation depuis le code source"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/install-post.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="supported-platforms.html" title="17.6. Plateformes supportées">17.6. Plateformes supportées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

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
</p></div>

```sql
set path = ( /usr/local/pgsql/bin $path )
```

<div class="pgContent"><p>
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
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="install-procedure.html" title="17.4. Procédure d&#x27;installation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 17.4. Procédure d&#x27;installation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="installation.html" title="Chapitre 17. Procédure d&#x27;installation depuis le code source"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/install-post.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="supported-platforms.html" title="17.6. Plateformes supportées">17.6. Plateformes supportées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/install-post.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/installation.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
