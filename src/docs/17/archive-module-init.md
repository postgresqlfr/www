---
title: "49.1. Fonctions d'initialisation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="archive-modules.html">Modules d'archivage</a></span> » <span class="breadcrumb-node">Fonctions d'initialisation</span><div class="supported-versions">Supported Versions: <a href="../18/archive-module-init.html">18</a> / <strong>17</strong> / <a href="../16/archive-module-init.html">16</a> / <a href="../15/archive-module-init.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="archive-modules.html" title="Chapitre 49. Modules d'archivage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="archive-modules.html" title="Chapitre 49. Modules d'archivage">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="archive-module-callbacks.html" title="49.2. Fonctions de support d'un module d'archivage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 49. Modules d'archivage </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 49.2. Fonctions de support d'un module d'archivage</td></tr></table></div></div>

## 49\.1\. Fonctions d'initialisation { id="ARCHIVE-MODULE-INIT" }

<div class="pgContent"><a id="id-1.8.16.7.2" class="indexterm"></a><p>
   Une bibliothèque d'archivage est chargée en appelant dynamiquement une bibliothèque
   partagée dont le nom de base est fourni par le paramètre
   <a class="xref" href="runtime-config-wal.html#GUC-ARCHIVE-LIBRARY">archive_library</a>. Le chemin habituel de recherche des bibliothèques
   est utilisé pour localiser cette bibliothèque. Pour fournir les
   fonctions de support nécessaires au module d'archivage et pour indiquer que la bibliothèque
   est en fait un module d'archivage, une fonction
   <code class="function">_PG_archive_module_init</code> doit y être fournie.
   Le résultat de la fonction doit être un pointeur vers une structure de type
   <code class="structname">ArchiveModuleCallbacks</code>, qui contient tout
   ce que le code principal a besoin de savoir pour utiliser le module d'archivage.
   La valeur de retour doit être conservée pendant la durée de vie du serveur,
   ce qui est généralement effectué en la définissant comme une variable
   <code class="literal">static const</code> dans le périmètre global.

</p><pre class="programlisting">
typedef struct ArchiveModuleCallbacks
{
    ArchiveStartupCB startup_cb;
    ArchiveCheckConfiguredCB check_configured_cb;
    ArchiveFileCB archive_file_cb;
    ArchiveShutdownCB shutdown_cb;
} ArchiveModuleCallbacks;
typedef const ArchiveModuleCallbacks *(*ArchiveModuleInit) (void);
</pre><p>

   Seule la fonction de support <code class="function">archive_file_cb</code> est requise. Les
   autres sont optionnelles.
  </p></div>
