---
title: "73.5. Fichier d'initialisation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="storage.html">Stockage physique de la base de données</a></span> » <span class="breadcrumb-node">Fichier d'initialisation</span><div class="supported-versions">Supported Versions: <a href="../18/storage-init.html">18</a> / <a href="../17/storage-init.html">17</a> / <a href="../16/storage-init.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="storage-vm.html" title="73.4. Carte de visibilité">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="storage.html" title="Chapitre 73. Stockage physique de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="storage-page-layout.html" title="73.6. Emplacement des pages de la base de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">73.4. Carte de visibilité </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 73.6. Emplacement des pages de la base de données</td></tr></table></div></div>

## 73\.5\. Fichier d'initialisation { id="STORAGE-INIT" }

<div class="pgContent"><a id="id-1.10.24.7.2" class="indexterm"></a><p>
   Chaque table non journalisée et chaque index d'une table non journalisée
   disposent d'un fichier d'initialisation. Il s'agit d'une table ou d'un index
   vide du type approprié. Quand une table non journalisée doit être
   réinitialisée à cause d'un crash, le fichier d'initialisation est copié sur
   le fichier principal, et les autres fichiers de cette table sont supprimés
   (ils seront de nouveau créés automatiquement si nécessaire).
  </p></div>
