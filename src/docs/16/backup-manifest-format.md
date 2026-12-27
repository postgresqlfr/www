---
title: "Chapitre 77. Format de manifeste de sauvegarde"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Format de manifeste de sauvegarde</span><div class="supported-versions">Supported Versions: <a href="../18/backup-manifest-format.html">18</a> / <a href="../17/backup-manifest-format.html">17</a> / <strong>16</strong> / <a href="../15/backup-manifest-format.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="planner-stats-security.html" title="76.3. Statistiques de l'optimiseur et sécurité">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="backup-manifest-toplevel.html" title="77.1. Objet de niveau supérieur du manifeste de sauvegarde">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">76.3. Statistiques de l'optimiseur et sécurité </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 77.1. Objet de niveau supérieur du manifeste de sauvegarde</td></tr></table></div></div>

## Chapitre 77\. Format de manifeste de sauvegarde { id="BACKUP-MANIFEST-FORMAT" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="backup-manifest-toplevel.html">77.1. Objet de niveau supérieur du manifeste de sauvegarde</a></span></dt><dt><span class="sect1"><a href="backup-manifest-files.html">77.2. Objet fichier du manifeste de sauvegarde</a></span></dt><dt><span class="sect1"><a href="backup-manifest-wal-ranges.html">77.3. Objet intervalle des journaux de transaction du manifeste de sauvegarde</a></span></dt></dl></div><a id="id-1.10.28.2" class="indexterm"></a><p>
  Le manifeste de sauvegarde généré par <a class="xref" href="app-pgbasebackup.html" title="pg_basebackup"><span class="refentrytitle"><span class="application">pg_basebackup</span></span></a>
  est conçu initialement pour vérifier la sauvegarde avec <a class="xref" href="app-pgverifybackup.html" title="pg_verifybackup"><span class="refentrytitle"><span class="application">pg_verifybackup</span></span></a>. Cependant, d'autres outils peuvent lire le
  manifeste de sauvegarde et utiliser les informations contenues pour leurs
  propres besoins. À cette fin, ce chapitre décrit le format du fichier
  manifeste de sauvegarde.
 </p><p>
  Un manifeste de sauvegarde est un document JSON encodé en UTF-8. (Même si en
  général, il est recommandé que les documents JSON soient en Unicode,
  PostgreSQL permet l'utilisation des types de données <code class="type">json</code> et
  <code class="type">jsonb</code> avec tout type d'encodage serveur supporté. Il n'y a,
  cependant, pas ce type d'exception pour le manifeste de sauvegarde.) Le
  document JSON est toujours un objet ; les clés présentes dans cet
  objet sont décrites dans la section suivante.
 </p></div>
