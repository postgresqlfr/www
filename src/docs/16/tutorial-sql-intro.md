<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>2.1. Introduction</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL" /><link rel="next" href="tutorial-concepts.html" title="2.2. Concepts" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-sql.html">Le langage <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Introduction</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-concepts.html" title="2.2. Concepts">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 2. Le langage <acronym class="acronym">SQL</acronym> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 2.2. Concepts</td></tr></table></div><div class="sect1" id="TUTORIAL-SQL-INTRO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">2.1. Introduction <a href="#TUTORIAL-SQL-INTRO" class="id_link">#</a></h2></div></div></div><p>
   Ce chapitre fournit un panorama sur la façon d'utiliser
   <acronym class="acronym">SQL</acronym> pour exécuter des opérations simples. Ce tutoriel
   est seulement prévu pour vous donner une introduction et n'est, en aucun
   cas, un tutoriel complet sur <acronym class="acronym">SQL</acronym>. De nombreux livres ont
   été écrits sur <acronym class="acronym">SQL</acronym>, incluant <a class="xref" href="biblio.html#MELT93" title="Understanding the New SQL">[melt93]</a> et
   <a class="xref" href="biblio.html#DATE97" title="A Guide to the SQL Standard">[date97]</a>. Certaines caractéristiques du langage de
   <span class="productname">PostgreSQL</span> sont des extensions de la norme.
  </p><p>
   Dans les exemples qui suivent, nous supposons que vous avez créé une base
   de données appelée <code class="literal">ma_base</code>, comme cela a été décrit dans
   le chapitre précédent et que vous avez été capable de lancer
   <span class="application">psql</span>.
  </p><p>
   Les exemples dans ce manuel peuvent aussi être trouvés dans le répertoire
   <code class="filename">src/tutorial/</code> de la distribution source de
   <span class="productname">PostgreSQL</span>. (Les distributions binaires de
   <span class="productname">PostgreSQL</span> pourraient ne pas fournir ces
   fichiers.) Pour utiliser ces fichiers, commencez par changer de répertoire
   et lancez <span class="application">make</span> :

   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>cd <em class="replaceable"><code>...</code></em>/src/tutorial</code></strong>
<code class="prompt">$</code> <strong class="userinput"><code>make</code></strong></pre><p>

    Ceci crée les scripts et compile les fichiers C contenant des fonctions et
    types définis par l'utilisateur. Puis, pour lancer le tutoriel, faites ce
    qui suit :

</p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>psql -s ma_base</code></strong>
<code class="computeroutput">...</code>

<code class="prompt">ma_base=&gt;</code> <strong class="userinput"><code>\i basics.sql</code></strong></pre><p>

    La commande <code class="literal">\i</code> de <code class="command">psql</code> lit les
    commandes depuis le fichier spécifié. L'option <code class="literal">-s</code> vous
    place dans un mode pas à pas qui fait une pause avant d'envoyer chaque
    instruction au serveur. Les commandes utilisées dans cette section sont
    dans le fichier <code class="filename">basics.sql</code>.
   </p></div></div></body></html>