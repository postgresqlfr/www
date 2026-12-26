<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>36.16. Mode de compatibilité Oracle</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-informix-compat.html" title="36.15. Mode de Compatibilité Informix" /><link rel="next" href="ecpg-develop.html" title="36.17. Fonctionnement Interne" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Mode de compatibilité <span class="productname">Oracle</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-informix-compat.html" title="36.15. Mode de Compatibilité Informix">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-develop.html" title="36.17. Fonctionnement Interne">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">36.15. Mode de Compatibilité <span class="productname">Informix</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 36.17. Fonctionnement Interne</td></tr></table></div><div class="sect1" id="ECPG-ORACLE-COMPAT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">36.16. Mode de compatibilité <span class="productname">Oracle</span> <a href="#ECPG-ORACLE-COMPAT" class="id_link">#</a></h2></div></div></div><p>
  <code class="command">ecpg</code> peut être exécuté dans un <em class="firstterm">mode de
  compatibilité Oracle</em>. Si ce mode est actif, il essaie de se
  comporter comme si c'était du <span class="productname">Pro*C</span> Oracle.
 </p><p>
  En fait, ce mode change le comportement d'<code class="command">ecpg</code> de trois
  façons :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Remplit les tableaux de caractères recevant des types chaîne de caractères
     avec des espaces à la fin pour obtenir la longueur indiquée
    </p></li><li class="listitem"><p>
     Un octet zéro termine ces tableaux de caractères, et configure la variable
     indicateur si la troncature survient
    </p></li><li class="listitem"><p>
     Configure l'indicateur null à <code class="literal">-1</code> quand les tableaux de
     caractères reçoivent des types de chaînes de caractères vides
    </p></li></ul></div><p>
 </p></div></div></body></html>