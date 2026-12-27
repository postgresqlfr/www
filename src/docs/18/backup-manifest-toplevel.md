---
title: "70.1. Objet de niveau supérieur du manifeste de sauvegarde"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="backup-manifest-format.html">Format de manifeste de sauvegarde</a></span> » <span class="breadcrumb-node">Objet de niveau supérieur du manifeste de sauvegarde</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/backup-manifest-toplevel.html">17</a> / <a href="../16/backup-manifest-toplevel.html">16</a> / <a href="../15/backup-manifest-toplevel.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="backup-manifest-format.html" title="Chapitre 70. Format de manifeste de sauvegarde">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="backup-manifest-format.html" title="Chapitre 70. Format de manifeste de sauvegarde">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="backup-manifest-files.html" title="70.2. Objet fichier du manifeste de sauvegarde">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 70. Format de manifeste de sauvegarde </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 70.2. Objet fichier du manifeste de sauvegarde</td></tr></table></div></div>

## 70\.1\. Objet de niveau supérieur du manifeste de sauvegarde { id="BACKUP-MANIFEST-TOPLEVEL" }

<div class="pgContent"><p>
   Le document JSON du manifeste de sauvegarde contient les clés suivantes.
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">PostgreSQL-Backup-Manifest-Version</code></span></dt><dd><p>
      La valeur associée est un entier. À partir de
      <span class="productname">PostgreSQL</span> <code class="literal">17</code>,
      la valeur est <code class="literal">2</code> ; pour les anciennes versions,
      la valeur est <code class="literal">1</code>.
     </p></dd><dt><span class="term"><code class="literal">System-Identifier</code></span></dt><dd><p>
      L'identifiant système de la base de données de l'instance
      <span class="productname">PostgreSQL</span> où cette sauvegarde a été prise.
      Ce champ est présent seulement quand
      <code class="literal">PostgreSQL-Backup-Manifest-Version</code> vaut
      <code class="literal">2</code>.
     </p></dd><dt><span class="term"><code class="literal">Files</code></span></dt><dd><p>
      La valeur associée est toujours une liste d'objets, chacun décrivant un
      fichier présent dans la sauvegarde. Aucune entrée n'est présente dans
      cette liste pour les fichiers de journaux de transactions nécessaires
      pour utiliser la sauvegarde ou pour le manifeste de sauvegarde lui même.
      La structure de chaque objet de la liste est décrite dans <a class="xref" href="backup-manifest-files.html" title="70.2. Objet fichier du manifeste de sauvegarde">Section 70.2</a>.
     </p></dd><dt><span class="term"><code class="literal">WAL-Ranges</code></span></dt><dd><p>
      La valeur associée est toujours une liste d'objets, chacun décrivant un
      intervalle d'enregistrements de journaux de transaction chronologiques
      pour utiliser la sauvegarde. La structure de ces objets est décrite dans
      <a class="xref" href="backup-manifest-wal-ranges.html" title="70.3. Objet intervalle des journaux de transaction du manifeste de sauvegarde">Section 70.3</a>.
     </p></dd><dt><span class="term"><code class="literal">Manifest-Checksum</code></span></dt><dd><p>
      Cette clé est toujours présente sur la dernière ligne du fichier
      manifeste de sauvegarde. La valeur associée est une somme de contrôle
      SHA-256 de toutes les lignes précédentes. La méthode de somme de contrôle
      est utilisée ici pour permettre aux clients d'effectuer l'analyse
      incrémentale du manifeste. Même si le contrôle de somme SHA-256 est
      significativement plus coûteux qu'une somme de contrôle CRC-32C, le
      manifeste doit normalement être suffisamment petit pour que le calcul
      supplémentaire ne soit pas significatif.
     </p></dd></dl></div></div>
