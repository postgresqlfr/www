<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>77.3. Objet intervalle des journaux de transaction du manifeste de sauvegarde</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="backup-manifest-files.html" title="77.2. Objet fichier du manifeste de sauvegarde" /><link rel="next" href="appendixes.html" title="Partie VIII. Annexes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="backup-manifest-format.html">Format de manifeste de sauvegarde</a></span> » <span class="breadcrumb-node">Objet intervalle des journaux de transaction du manifeste de sauvegarde</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="backup-manifest-files.html" title="77.2. Objet fichier du manifeste de sauvegarde">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="backup-manifest-format.html" title="Chapitre 77. Format de manifeste de sauvegarde">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="appendixes.html" title="Partie VIII. Annexes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">77.2. Objet fichier du manifeste de sauvegarde </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Partie VIII. Annexes</td></tr></table></div><div class="sect1" id="BACKUP-MANIFEST-WAL-RANGES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">77.3. Objet intervalle des journaux de transaction du manifeste de sauvegarde <a href="#BACKUP-MANIFEST-WAL-RANGES" class="id_link">#</a></h2></div></div></div><p>
   L'objet décrivant l'intervalle de journaux de transaction a trois
   clés :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">Timeline</code></span></dt><dd><p>
      La chronologie pour cet intervalle d'enregistrements de journaux de
      transaction, sous format entier.
     </p></dd><dt><span class="term"><code class="literal">Start-LSN</code></span></dt><dd><p>
      Le LSN à partir duquel la relecture doit démarrer sur la timeline
      indiquée pour utiliser cette sauvegarde. Le LSN est stocké sous un
      format habituellement utilisé par
      <span class="productname">PostgreSQL</span> ; une chaîne de caractères
      constituée de deux chaînes de caractères hexadécimaux séparées par un
      slash.
     </p></dd><dt><span class="term"><code class="literal">End-LSN</code></span></dt><dd><p>
      Le plus récent LSN à partir duquel la relecture sur la timeline indiquée
      peut terminer quand la sauvegarde est utilisée. Cette clé est au même
      format que <code class="literal">Start-LSN</code>.
     </p></dd></dl></div><p>
   Normalement, il n'y aura qu'un seul intervalle de journaux de transaction.
   Cependant si une sauvegarde est générée à partir d'un standby en cours de
   changement de timeline suite à une promotion, il est possible d'avoir
   plusieurs intervalles, chacun sur une différente chronologie. Il n'y aura
   jamais plusieurs intervalles de journaux de transactions présents sur la
   même chronologie.
  </p></div></div></body></html>