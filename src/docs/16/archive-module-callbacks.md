---
title: "51.2. Fonctions de support d'un module d'archivage"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="archive-modules.html">Modules d'archivage</a></span> » <span class="breadcrumb-node">Fonctions de support d'un module d'archivage</span><div class="supported-versions">Supported Versions: <a href="../18/archive-module-callbacks.html">18</a> / <a href="../17/archive-module-callbacks.html">17</a> / <strong>16</strong> / <a href="../15/archive-module-callbacks.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="archive-module-init.html" title="51.1. Fonctions d'initialisation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="archive-modules.html" title="Chapitre 51. Modules d'archivage">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="reference.html" title="Partie VI. Référence">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">51.1. Fonctions d'initialisation </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Partie VI. Référence</td></tr></table></div></div>

## 51\.2\. Fonctions de support d'un module d'archivage { id="ARCHIVE-MODULE-CALLBACKS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="archive-module-callbacks.html#ARCHIVE-MODULE-STARTUP">51.2.1. Fonction de rappel au démarrage</a></span></dt><dt><span class="sect2"><a href="archive-module-callbacks.html#ARCHIVE-MODULE-CHECK">51.2.2. Fonction de vérification</a></span></dt><dt><span class="sect2"><a href="archive-module-callbacks.html#ARCHIVE-MODULE-ARCHIVE">51.2.3. Fonction d'archivage</a></span></dt><dt><span class="sect2"><a href="archive-module-callbacks.html#ARCHIVE-MODULE-SHUTDOWN">51.2.4. Fonction d'arrêt</a></span></dt></dl></div><p>
   Les fonctions de support d'archivage définissent le comportement d'archivage proprement
   dit du module. Le serveur les appellera suivant les besoins pour traiter chaque
   fichier segment WAL individuellement.
  </p></div>

### 51\.2\.1\. Fonction de rappel au démarrage { id="ARCHIVE-MODULE-STARTUP" }

<div class="pgContent"><p>
    La fonction de rappel <code class="function">startup_cb</code> est appelée peu après
    le chargement du module. Ce rappel peut être utilisé pour effectuer
    toute initialisation requise. Si le module d'archivage comprend des états,
    il est possible de les stocker en
    utilisant <code class="structfield">state-&gt;private_data</code>.

</p><pre class="programlisting">
typedef void (*ArchiveStartupCB) (ArchiveModuleState *state);
</pre><p>
   </p></div>

### 51\.2\.2\. Fonction de vérification { id="ARCHIVE-MODULE-CHECK" }

<div class="pgContent"><p>
    La fonction de support <code class="function">check_configured_cb</code> est appelée pour
    déterminer si le module est pleinement configuré et prêt à traiter des
    fichiers segment WAL (par exemple, si ses paramètres de configuration sont
    définis avec des valeurs valides). Si la fonction
    <code class="function">check_configured_cb</code> n'est pas définie, le serveur
    présumera que le module est configuré.

</p><pre class="programlisting">
typedef bool (*ArchiveCheckConfiguredCB) (ArchiveModuleState *state);
</pre><p>

    Si <code class="literal">true</code> est renvoyé, le serveur procédera à l'archivage
    en appelant la fonction <code class="function">archive_file_cb</code>. Si
    <code class="literal">false</code> est renvoyé, l'archivage ne sera pas effectué, et
    l'archiver émettra le message suivant dans les traces du serveur :
</p><pre class="screen">WARNING:  archive_mode enabled, yet archiving is not configured</pre><p>
    Dans ce dernier cas, le serveur appellera périodiquement cette fonction, et
    l'archivage ne sera effectué que lorsque le booléen <code class="literal">true</code> sera
    renvoyé.
   </p></div>

### 51\.2\.3\. Fonction d'archivage { id="ARCHIVE-MODULE-ARCHIVE" }

<div class="pgContent"><p>
    La fonction <code class="function">archive_file_cb</code> est appelée pour archiver un
    fichier segment WAL individuel.

</p><pre class="programlisting">
typedef bool (*ArchiveFileCB) (ArchiveModuleState *state, const char *file, const char *path);
</pre><p>

    Si la valeur <code class="literal">true</code> est renvoyée, le serveur procédera comme si le
    fichier était archivé avec succès, ce qui peut inclure de recycler ou supprimer
    le fichier segment WAL original. Si la valeur <code class="literal">false</code> est renvoyée, le
    serveur conservera le fichier segment WAL original et réessayera de
    l'archiver plus tard.
    <em class="replaceable"><code>file</code></em> contiendra juste le nom du fichier du segment WAL à
    archiver, alors que <code class="literal">path</code> contiendra le chemin complet du
    fichier segment WAL (nom du fichier inclus).
   </p></div>

### 51\.2\.4\. Fonction d'arrêt { id="ARCHIVE-MODULE-SHUTDOWN" }

<div class="pgContent"><p>
    La fonction <code class="function">shutdown_cb</code> est appelée quand le processus
    archiver s'arrête (par exemple, après une erreur) ou si la valeur de
    <a class="xref" href="runtime-config-wal.html#GUC-ARCHIVE-LIBRARY">archive_library</a> change. Si la fonction
    <code class="function">shutdown_cb</code> n'est pas définie, aucune action spécifique
    ne sera entreprise lors de ces situations.
    Si le module d'archivage gère des états, ce rappel devrait les libérer pour éviter
    des fuites mémoire.

</p><pre class="programlisting">
typedef void (*ArchiveShutdownCB) (ArchiveModuleState *state);
</pre><p>
   </p></div>
