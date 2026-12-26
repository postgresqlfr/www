<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>38.3. Fonctions utilisateur</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="extend-type-system.html" title="38.2. Le système des types de PostgreSQL" /><link rel="next" href="xproc.html" title="38.4. Procédures utilisateur" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Fonctions utilisateur</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="extend-type-system.html" title="38.2. Le système des types de PostgreSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="extend.html" title="Chapitre 38. Étendre SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xproc.html" title="38.4. Procédures utilisateur">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">38.2. Le système des types de <span class="productname">PostgreSQL</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.4. Procédures utilisateur</td></tr></table></div><div class="sect1" id="XFUNC"><div class="titlepage"><div><div><h2 class="title" style="clear: both">38.3. Fonctions utilisateur <a href="#XFUNC" class="id_link">#</a></h2></div></div></div><a id="id-1.8.3.6.2" class="indexterm"></a><p>
  <span class="productname">PostgreSQL</span> propose quatre types de
  fonctions :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     fonctions en langage de requête (fonctions écrites en <acronym class="acronym">SQL</acronym>,
     <a class="xref" href="xfunc-sql.html" title="38.5. Fonctions en langage de requêtes (SQL)">Section 38.5</a>)
    </p></li><li class="listitem"><p>
     fonctions en langage procédural (fonctions écrites, par exemple, en
     <span class="application">PL/pgSQL</span> ou <span class="application">PL/Tcl</span>,
     <a class="xref" href="xfunc-pl.html" title="38.8. Fonctions en langage de procédures">Section 38.8</a>)
    </p></li><li class="listitem"><p>
     fonctions internes (<a class="xref" href="xfunc-internal.html" title="38.9. Fonctions internes">Section 38.9</a>)
    </p></li><li class="listitem"><p>
     fonctions en langage C (<a class="xref" href="xfunc-c.html" title="38.10. Fonctions en langage C">Section 38.10</a>)
    </p></li></ul></div><p>
 </p><p>
  Chaque type de fonction peut accepter comme arguments (paramètres) des types
  de base, des types composites ou une combinaison de ceux-ci. De plus, chaque
  sorte de fonction peut renvoyer un type de base ou un type composite. Les
  fonctions pourraient aussi être définies pour renvoyer des ensembles de valeurs
  de base ou de valeurs composites.
 </p><p>
  De nombreuses sortes de fonctions peuvent accepter ou renvoyer certains
  pseudo-types (comme les types polymorphes) mais avec des fonctionnalités
  variées.
  Consultez la description de chaque type de fonction pour plus de détails.
 </p><p>
  Il est plus facile de définir des fonctions <acronym class="acronym">SQL</acronym> aussi
  allons-nous commencer par celles-ci. La plupart des concepts présentés pour
  les fonctions <acronym class="acronym">SQL</acronym> seront aussi gérés par les autres types
  de fonctions.
 </p><p>
  Lors de la lecture de ce chapitre, il peut être utile de consulter la page
  de référence de la commande <a class="link" href="sql-createfunction.html" title="CREATE FUNCTION"><code class="command">CREATE
  FUNCTION</code></a> pour mieux
  comprendre les exemples. Quelques exemples extraits de ce chapitre peuvent
  être trouvés dans les fichiers <code class="filename">funcs.sql</code> et
  <code class="filename">funcs.c</code> du répertoire du tutoriel de la distribution
  source de <span class="productname">PostgreSQL</span>.
 </p></div></div></body></html>