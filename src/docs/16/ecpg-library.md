<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>36.11. Fonctions de la Librairie</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-process.html" title="36.10. Traiter des Programmes en SQL Embarqué" /><link rel="next" href="ecpg-lo.html" title="36.12. Large Objects" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Fonctions de la Librairie</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-process.html" title="36.10. Traiter des Programmes en SQL Embarqué">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-lo.html" title="36.12. Large Objects">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">36.10. Traiter des Programmes en SQL Embarqué </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 36.12. Large Objects</td></tr></table></div><div class="sect1" id="ECPG-LIBRARY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">36.11. Fonctions de la Librairie <a href="#ECPG-LIBRARY" class="id_link">#</a></h2></div></div></div><p>
   La librairie <code class="filename">libecpg</code> contient principalement
   des fonctions <span class="quote">« <span class="quote">cachées</span> »</span> qui sont utilisée pour implémenter
   les fonctionnalités exprimées par les commandes SQL embarquées.
   Mais il y a quelques fonctions qui peuvent être appelées directement
   de façon utile. Notez que cela rendra votre code non-portable.
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     <code class="function">ECPGdebug(int <em class="replaceable"><code>on</code></em>, FILE
      *<em class="replaceable"><code>stream</code></em>)</code> active les
     traces de déboggage si appelé avec une valeur différente de 0 en
     premier argument. La trace contient tous les ordres
     <acronym class="acronym">SQL</acronym> avec toutes les variables d'entrées insérées,
     et les résultats du serveur <span class="productname">PostgreSQL</span>.
     Cela peut être très utile quand vous êtes à la recherche d'erreurs
     dans vos ordres <acronym class="acronym">SQL</acronym>.
    </p><div class="note"><h3 class="title">Note</h3><p>
      Sous Windows, si les librairies <span class="application">ecpg</span> et les
      applications sont compilées avec des options différentes, cet appel de
      fonction fera planter l'application parce que la représentation interne des
      pointeurs <code class="filename">FILE</code> diffère. En particulier,
      les options multithreaded/single-threaded, release/debug, et static/dynamic
      doivent être les mêmes pour la librairie et toutes les applications qui
      l'utilisent.
     </p></div></li><li class="listitem"><p>
     <code class="function">ECPGget_PGconn(const char *<em class="replaceable"><code>nom_connexion</code></em>)
     </code> retourne le descripteur de connexion à la base de données de la librairie
     identifié par le nom fourni. Si <em class="replaceable"><code>nom_connexion</code></em> est positionné à
     <code class="literal">NULL</code>, le descripteur de connexion courant est retourné. Si aucun
     descripteur de connexion ne peut être identifié, la fonction retourne <code class="literal">NULL</code>.
     Le descripteur de connexion retourné peut être utilisé pour appeler toute autre fonction
     de la <span class="application">libpq</span>, si nécessaire.
    </p><div class="note"><h3 class="title">Note</h3><p>
      C'est une mauvaise idée de manipuler les descripteurs de connexion à la base de donnée faits par
      <span class="application">ecpg</span> directement avec des routines de <span class="application">libpq</span>.
     </p></div></li><li class="listitem"><p>
     <code class="function">ECPGtransactionStatus(const char *<em class="replaceable"><code>nom_connexion</code></em>)</code>
     retourne l'état de la transaction courante de la connexion identifiée par <em class="replaceable"><code>nom_connexion</code></em>.
     Voyez <a class="xref" href="libpq-status.html" title="34.2. Fonctions de statut de connexion">Section 34.2</a> et la fonction de la libpq
     <a class="xref" href="libpq-status.html#LIBPQ-PQTRANSACTIONSTATUS"><code class="function">PQtransactionStatus</code></a> pour les détails
     à propos des codes d'état retournés.
    </p></li><li class="listitem"><p>
     <code class="function">ECPGstatus(int <em class="replaceable"><code>lineno</code></em>,
      const char* <em class="replaceable"><code>nom_connexion</code></em>)</code>
     retourne vrai si vous êtes connecté à une base et faux sinon.
     <em class="replaceable"><code>nom_connexion</code></em> peut valoir <code class="literal">NULL</code>
     si une seule connexion est utilisée.
    </p></li></ul></div></div></div></body></html>