<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>77.2. Objet fichier du manifeste de sauvegarde</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="backup-manifest-toplevel.html" title="77.1. Objet de niveau supérieur du manifeste de sauvegarde" /><link rel="next" href="backup-manifest-wal-ranges.html" title="77.3. Objet intervalle des journaux de transaction du manifeste de sauvegarde" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="backup-manifest-format.html">Format de manifeste de sauvegarde</a></span> » <span class="breadcrumb-node">Objet fichier du manifeste de sauvegarde</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="backup-manifest-toplevel.html" title="77.1. Objet de niveau supérieur du manifeste de sauvegarde">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="backup-manifest-format.html" title="Chapitre 77. Format de manifeste de sauvegarde">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="backup-manifest-wal-ranges.html" title="77.3. Objet intervalle des journaux de transaction du manifeste de sauvegarde">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">77.1. Objet de niveau supérieur du manifeste de sauvegarde </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 77.3. Objet intervalle des journaux de transaction du manifeste de sauvegarde</td></tr></table></div><div class="sect1" id="BACKUP-MANIFEST-FILES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">77.2. Objet fichier du manifeste de sauvegarde <a href="#BACKUP-MANIFEST-FILES" class="id_link">#</a></h2></div></div></div><p>
   Cet objet, décrivant un seul fichier, contient soit une clé
   <code class="literal">Path</code>, soit une clé <code class="literal">Encoded-Path</code>.
   Habituellement, la clé <code class="literal">Path</code> est présente. La chaîne de
   caractères associée est le chemin relatif du fichier à partir de la racine
   du dossier de la sauvegarde. Les fichiers localisés dans un tablespace
   défini par l'utilisateur auront un chemin dont les deux premiers composant
   sont <code class="filename">pg_tblspc</code> et l'OID du tablespace. Si le chemin
   n'est pas une chaîne de
   caractères encodée correctement en UTF-8, ou si l'utilisateur a demandé que
   tous les fichiers aient un chemin encodé, alors la clé
   <code class="literal">Encoded-Path</code> sera présente à la place. La chaîne de
   caractères associée sera la même pour l'autre clé, mais encodée comme une
   chaîne de chiffres hexadécimaux. Chaque paire de chiffres hexadécimaux dans
   la chaîne représente un unique octet.
  </p><p>
   Les deux clés suivantes sont toujours présentes :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">Size</code></span></dt><dd><p>
      La taille attendue du fichier, au format entier.
     </p></dd><dt><span class="term"><code class="literal">Last-Modified</code></span></dt><dd><p>
      La date de dernière modification du fichier vue par le serveur à la date
      de sauvegarde. Contrairement aux autres attributs présents dans la
      sauvegarde, cette clé n'est pas utilisée par <a class="xref" href="app-pgverifybackup.html" title="pg_verifybackup"><span class="refentrytitle"><span class="application">pg_verifybackup</span></span></a>. Elle est incluse uniquement à titre
      informatif.
     </p></dd></dl></div><p>
   Si la sauvegarde a été générée avec le somme de contrôle des fichiers, la
   clé suivante est présente :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">Checksum-Algorithm</code></span></dt><dd><p>
      L'algorithme de somme de contrôle utilisé pour calculer la somme de
      contrôle de ce fichier. Actuellement, il est le même pour chaque fichier
      dans le manifeste de sauvegarde, mais cela pourra changer dans une
      version future. Maintenant, les algorithmes de somme de contrôle
      supportés sont
      <code class="literal">CRC32C</code>,
      <code class="literal">SHA224</code>,
      <code class="literal">SHA256</code>,
      <code class="literal">SHA384</code> et
      <code class="literal">SHA512</code>.
     </p></dd><dt><span class="term"><code class="literal">Checksum</code></span></dt><dd><p>
      La somme de contrôle pour ce fichier, stockée comme une série de
      caractères hexadécimaux, deux pour chaque octet de la somme de contrôle.
     </p></dd></dl></div></div></div></body></html>