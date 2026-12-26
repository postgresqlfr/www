<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>N.1. Quand les couleurs sont utilisées</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="color.html" title="Annexe N. Support des couleurs" /><link rel="next" href="color-which.html" title="N.2. Configurer les couleurs" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="color.html">Support des couleurs</a></span> » <span class="breadcrumb-node">Quand les couleurs sont utilisées</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="color.html" title="Annexe N. Support des couleurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="color.html" title="Annexe N. Support des couleurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="color-which.html" title="N.2. Configurer les couleurs">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Annexe N. Support des couleurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> N.2. Configurer les couleurs</td></tr></table></div><div class="sect1" id="COLOR-WHEN"><div class="titlepage"><div><div><h2 class="title" style="clear: both">N.1. Quand les couleurs sont utilisées <a href="#COLOR-WHEN" class="id_link">#</a></h2></div></div></div><p>
   Pour utiliser la sortie colorée, affecter la variable d’environnement
   <code class="envar">PG_COLOR</code><a id="id-1.11.15.4.2.2" class="indexterm"></a>
   comme suit :

   </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
      Si la valeur est <code class="literal">always</code>, alors les couleurs sont
      utilisées.
     </p></li><li class="listitem"><p>
      Si la valeur est <code class="literal">auto</code> et que le flux de sortie
      standard d'erreur est associé à un périphérique terminal, alors la
      couleur est utilisée.
     </p></li><li class="listitem"><p>
      Autrement, la couleur n'est pas utilisée.
     </p></li></ol></div><p>
  </p></div></div></body></html>