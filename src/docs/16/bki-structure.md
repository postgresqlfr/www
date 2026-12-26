<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>75.5. Structure du fichier BKI de « bootstrap »</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="bki-commands.html" title="75.4. Commandes BKI" /><link rel="next" href="bki-example.html" title="75.6. Exemple BKI" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="bki.html">Déclaration du catalogue système et contenu initial</a></span> » <span class="breadcrumb-node">Structure du fichier <acronym class="acronym">BKI</acronym> de <span class="quote">« <span class="quote">bootstrap</span> »</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="bki-commands.html" title="75.4. Commandes BKI">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="bki.html" title="Chapitre 75. Déclaration du catalogue système et contenu initial">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="bki-example.html" title="75.6. Exemple BKI">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">75.4. Commandes <acronym class="acronym">BKI</acronym> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 75.6. Exemple BKI</td></tr></table></div><div class="sect1" id="BKI-STRUCTURE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">75.5. Structure du fichier <acronym class="acronym">BKI</acronym> de <span class="quote">« <span class="quote">bootstrap</span> »</span> <a href="#BKI-STRUCTURE" class="id_link">#</a></h2></div></div></div><p>
   La commande <code class="literal">open</code> ne peut pas être utilisée avant que les
   tables qu'elle utilise n'existent et n'aient des entrées pour la table à
   ouvrir. (Ces tables minimales sont <code class="structname">pg_class</code>,
   <code class="structname">pg_attribute</code>, <code class="structname">pg_proc</code> et
   <code class="structname">pg_type</code>.) Pour permettre le remplissage de ces
   tables elles-mêmes,
   <code class="literal">create</code> utilisé avec l'option <code class="literal">bootstrap</code>
   ouvre implicitement la table créée pour l'insertion de données.
  </p><p>
   De la même façon, les commandes <code class="literal">declare index</code> et
   <code class="literal">declare toast</code> ne peuvent pas être utilisées tant que
   les catalogues systèmes dont elles ont besoin n'ont pas été créés et remplis.
  </p><p>
   Du coup, la structure du fichier <code class="filename">postgres.bki</code> doit
   être :
   </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
      <code class="literal">create bootstrap</code> une des tables critiques
     </p></li><li class="listitem"><p>
      <code class="literal">insert</code> les données décrivant au moins les tables critiques
     </p></li><li class="listitem"><p>
      <code class="literal">close</code>
     </p></li><li class="listitem"><p>
      À répéter pour les autres tables critiques.
     </p></li><li class="listitem"><p>
      <code class="literal">create</code> (sans <code class="literal">bootstrap</code>) une table non critique
     </p></li><li class="listitem"><p>
      <code class="literal">open</code>
     </p></li><li class="listitem"><p>
      <code class="literal">insert</code> les données souhaitées
     </p></li><li class="listitem"><p>
      <code class="literal">close</code>
     </p></li><li class="listitem"><p>
      À répéter pour les autres tables non critiques.
     </p></li><li class="listitem"><p>
      Définir les index et les tables TOAST.
     </p></li><li class="listitem"><p>
      <code class="literal">build indices</code>
     </p></li></ol></div><p>
  </p><p>
   Il existe, sans doute, d'autres dépendances d'ordre non documentées.
  </p></div></div></body></html>