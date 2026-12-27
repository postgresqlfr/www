---
title: "76.3. Objet intervalle des journaux de transaction du manifeste de sauvegarde"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="backup-manifest-format.html">Format de manifeste de sauvegarde</a></span> » <span class="breadcrumb-node">Objet intervalle des journaux de transaction du manifeste de sauvegarde</span><div class="supported-versions">Supported Versions: <a href="../18/backup-manifest-wal-ranges.html">18</a> / <a href="../17/backup-manifest-wal-ranges.html">17</a> / <a href="../16/backup-manifest-wal-ranges.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="backup-manifest-files.html" title="76.2. Objet fichier du manifeste de sauvegarde">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="backup-manifest-format.html" title="Chapitre 76. Format de manifeste de sauvegarde">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="appendixes.html" title="Partie VIII. Annexes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">76.2. Objet fichier du manifeste de sauvegarde </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> Partie VIII. Annexes</td></tr></table></div></div>

## 76\.3\. Objet intervalle des journaux de transaction du manifeste de sauvegarde { id="BACKUP-MANIFEST-WAL-RANGES" }

<div class="pgContent"><p>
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
  </p></div>
