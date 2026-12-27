---
title: "Chapitre 63. Journaux de transactions pour les extensions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Journaux de transactions pour les extensions</span><div class="supported-versions">Supported Versions: <a href="../18/wal-for-extensions.html">18</a> / <strong>17</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="index-cost-estimation.html" title="62.6. Fonctions d'estimation des coûts d'index">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="generic-wal.html" title="63.1. Enregistrements génériques des journaux de transactions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">62.6. Fonctions d'estimation des coûts d'index </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 63.1. Enregistrements génériques des journaux de transactions</td></tr></table></div></div>

## Chapitre 63\. Journaux de transactions pour les extensions { id="WAL-FOR-EXTENSIONS" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="generic-wal.html">63.1. Enregistrements génériques des journaux de transactions</a></span></dt><dt><span class="sect1"><a href="custom-rmgr.html">63.2. Gestionnaires de ressources WAL personnalisées</a></span></dt></dl></div><p>
   Certaines extensions, principalement les extensions qui implémentent des
   méthodes d'accès personnalisés, pourraient avoir besoin d'enregistrer des
   informations dans les journaux de transactions pour s'assurer que les
   écritures dans les fichiers de données survivront en cas de crash.
   <span class="productname">PostgreSQL</span> fournit deux façons pour que les
   extensions parviennent à ce but.
  </p><p>
   Tout d'abord, les extensions peuvent choisir d'utiliser un <a class="link" href="generic-wal.html" title="63.1. Enregistrements génériques des journaux de transactions">enregistrement WAL générique</a>, un type spécial
   d'enregistrement WAL qui décrit les modifications dans les pages d'une
   façon générique. Cette méthode est simple à implémenter et ne nécessite pas
   qu'une bibliothèque partagée de l'extension soit chargée pour appliquer les
   enregistrements. Néanmoins, les enregistrements WAL génériques seront
   ignorés lors du traitement du décodage logique.
  </p><p>
   Ensuite, les extensions peuvent choisir d'utiliser un
   <a class="link" href="custom-rmgr.html" title="63.2. Gestionnaires de ressources WAL personnalisées">gestionnaire personnalisé de ressources</a>.
   Cette méthode est plus flexible, accepte le décodage logique, et peut parfois générer des enregistrements WAL plus petits que ce qui serait possible avec des enregistrements WAL génériques. Néanmoins, il est plus
   complexe pour une extension d'implémenter un gestionnaire de ressources.
  </p></div>
