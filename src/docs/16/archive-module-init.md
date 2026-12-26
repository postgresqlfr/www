<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>51.1. Fonctions d'initialisation</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="archive-modules.html" title="Chapitre 51. Modules d'archivage" /><link rel="next" href="archive-module-callbacks.html" title="51.2. Fonctions de support d'un module d'archivage" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="archive-modules.html">Modules d'archivage</a></span> » <span class="breadcrumb-node">Fonctions d'initialisation</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="archive-modules.html" title="Chapitre 51. Modules d'archivage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="archive-modules.html" title="Chapitre 51. Modules d'archivage">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="archive-module-callbacks.html" title="51.2. Fonctions de support d'un module d'archivage">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 51. Modules d'archivage </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.2. Fonctions de support d'un module d'archivage</td></tr></table></div><div class="sect1" id="ARCHIVE-MODULE-INIT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">51.1. Fonctions d'initialisation <a href="#ARCHIVE-MODULE-INIT" class="id_link">#</a></h2></div></div></div><a id="id-1.8.16.7.2" class="indexterm"></a><p>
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
  </p></div></div></body></html>