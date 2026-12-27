---
title: "17.2. Obtenir les sources"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="installation.html">Procédure d'installation depuis le code source</a></span> » <span class="breadcrumb-node">Obtenir les sources</span><div class="supported-versions">Supported Versions: <a href="../18/install-getsource.html">18</a> / <strong>17</strong> / <a href="../16/install-getsource.html">16</a> / <a href="../15/install-getsource.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="install-requirements.html" title="17.1. Prérequis">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="install-make.html" title="17.3. Complilation et installation avec Autoconf et Make">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">17.1. Prérequis </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 17.3. Complilation et installation avec Autoconf et Make</td></tr></table></div></div>

## 17\.2\. Obtenir les sources { id="INSTALL-GETSOURCE" }

<div class="pgContent"><p>
   Le code source de <span class="productname">PostgreSQL</span> pour les versions
   sorties sont disponibles dans la section de téléchargement de notre site
   web : <a class="ulink" href="https://www.postgresql.org/ftp/source/" target="_top">téléchargement</a>.
   Téléchargez le fichier
   <code class="filename">postgresql-<em class="replaceable"><code>version</code></em>.tar.gz</code> ou
   le fichier
   <code class="filename">postgresql-<em class="replaceable"><code>version</code></em>.tar.bz2</code>
   qui vous intéresse, puis déballez le  </p><pre class="screen"><strong class="userinput"><code>tar xf
   postgresql-<em class="replaceable"><code>version</code></em>.tar.bz2</code></strong></pre><p>
   Cette commande crée un répertoire
   <code class="filename">postgresql-<em class="replaceable"><code>version</code></em></code> contenant
   les sources de <span class="productname">PostgreSQL</span> dans le répertoire
   courant. Placez-vous dans ce répertoire pour le reste de la procédure
   d'installation.
  </p><p>
   Les sources peuvent également être obtenues directement à partir du système
   de contrôle de version Git. Pour plus d'informations, voir <a class="xref" href="git.html" title="I.1. Récupérer les sources via Git">Section I.1</a> pour plus d'informations.
  </p></div>
