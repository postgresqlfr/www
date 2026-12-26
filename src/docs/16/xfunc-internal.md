<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>38.9. Fonctions internes</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="xfunc-pl.html" title="38.8. Fonctions en langage de procédures" /><link rel="next" href="xfunc-c.html" title="38.10. Fonctions en langage C" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Fonctions internes</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="xfunc-pl.html" title="38.8. Fonctions en langage de procédures">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="extend.html" title="Chapitre 38. Étendre SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xfunc-c.html" title="38.10. Fonctions en langage C">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">38.8. Fonctions en langage de procédures </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.10. Fonctions en langage C</td></tr></table></div><div class="sect1" id="XFUNC-INTERNAL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">38.9. Fonctions internes <a href="#XFUNC-INTERNAL" class="id_link">#</a></h2></div></div></div><a id="id-1.8.3.12.2" class="indexterm"></a><p>
     Les fonctions internes sont des fonctions écrites en C qui ont été liées de
     façon statique dans le serveur <span class="productname">PostgreSQL</span>. Le
     <span class="quote">« <span class="quote">corps</span> »</span> de la définition de la fonction spécifie le nom en
     langage C de la fonction, qui n'est pas obligatoirement le même que le nom
     déclaré pour l'utilisation en SQL (pour des raisons de rétro compatibilité,
     un corps vide est accepté pour signifier que le nom de la fonction en
     langage C est le même que le nom SQL).

    </p><p>
     Normalement, toutes les fonctions internes présentes dans le serveur sont
     déclarées pendant l'initialisation du groupe de base de données
     (voir <a class="xref" href="creating-cluster.html" title="19.2. Créer un groupe de base de données">Section 19.2</a>) mais un utilisateur peut utiliser la commande
     <code class="command">CREATE FUNCTION</code> pour créer des noms d'alias
     supplémentaires pour une fonction interne. Les fonctions internes sont
     déclarées dans la commande <code class="command">CREATE FUNCTION</code> avec le nom
     de langage <code class="literal">internal</code>. Par exemple, pour créer un alias
     de la fonction <code class="function">sqrt</code> :

     </p><pre class="programlisting">CREATE FUNCTION racine_carree(double precision) RETURNS double precision    AS
'dsqrt'
LANGUAGE internal    STRICT;
     </pre><p>

     (la plupart des fonctions internes doivent être déclarées
     <span class="quote">« <span class="quote">STRICT</span> »</span>)
    </p><div class="note"><h3 class="title">Note</h3><p>
      Toutes les fonctions <span class="quote">« <span class="quote">prédéfinies</span> »</span> ne sont pas internes (au
      sens explicité ci-dessus). Quelques fonctions prédéfinies sont écrites en
      SQL.
     </p></div></div></div></body></html>