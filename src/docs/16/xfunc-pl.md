<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>38.8. Fonctions en langage de procédures</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="xfunc-volatility.html" title="38.7. Catégories de volatilité des fonctions" /><link rel="next" href="xfunc-internal.html" title="38.9. Fonctions internes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Fonctions en langage de procédures</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="xfunc-volatility.html" title="38.7. Catégories de volatilité des fonctions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="extend.html" title="Chapitre 38. Étendre SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xfunc-internal.html" title="38.9. Fonctions internes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">38.7. Catégories de volatilité des fonctions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.9. Fonctions internes</td></tr></table></div><div class="sect1" id="XFUNC-PL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">38.8. Fonctions en langage de procédures <a href="#XFUNC-PL" class="id_link">#</a></h2></div></div></div><p>
     <span class="productname">PostgreSQL</span> autorise l'écriture de fonctions
     définies par l'utilisateur dans d'autres langages que SQL et C. Ces autres
     langages sont appelés des <em class="firstterm">langages de procédure</em>
     (<acronym class="acronym">PL</acronym>). Les langages de procédures ne sont pas compilés dans le
     serveur <span class="productname">PostgreSQL</span> ; ils sont fournis comme
     des modules chargeables. Voir le <a class="xref" href="xplang.html" title="Chapitre 42. Langages de procédures">Chapitre 42</a> et les chapitres
     suivants pour plus d'informations.
    </p><p>
     Il y a actuellement quatre langages de procédures disponibles dans la
     distribution <span class="productname">PostgreSQL</span> standard :
     <span class="application">PL/pgSQL</span>, <span class="application">PL/Tcl</span>,
     <span class="application">PL/Perl</span> et <span class="application">PL/Python</span>.

     Référez-vous au <a class="xref" href="xplang.html" title="Chapitre 42. Langages de procédures">Chapitre 42</a> pour plus d'informations. D'autres
     langages peuvent être définis par les utilisateurs. Les bases du
     développement d'un nouveau langage de procédures sont traitées dans le <a class="xref" href="plhandler.html" title="Chapitre 58. Écrire un gestionnaire de langage procédural">Chapitre 58</a>.
    </p></div></div></body></html>