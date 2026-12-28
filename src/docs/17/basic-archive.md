---
title: "F.5. basic_archive -- module d'exemple pour l'archivage des journaux de transactions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">basic_archive  --  module d'exemple pour l'archivage des journaux
  de transactions</span><div class="supported-versions">Supported Versions: <a href="../18/basic-archive.html">18</a> / <strong>17</strong> / <a href="../16/basic-archive.html">16</a> / <a href="../15/basic-archive.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="basebackup-to-shell.html" title="F.4. basebackup_to_shell  --  module d&#x27;exemple &quot;shell&quot; pour pg_basebackup"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.4. basebackup_to_shell  --  module d&#x27;exemple &quot;shell&quot; pour pg_basebackup</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/basic-archive.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="bloom.html" title="F.6. bloom  --  méthode d&#x27;accès aux index pour des filtres bloom">F.6. bloom  --  méthode d&#x27;accès aux index pour des filtres bloom <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.5\. basic\_archive \-\- module d'exemple pour l'archivage des journaux de transactions { id="BASIC-ARCHIVE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="basic-archive.html#BASIC-ARCHIVE-CONFIGURATION-PARAMETERS">F.5.1. Paramètres de configuration</a></span></dt><dt><span class="sect2"><a href="basic-archive.html#BASIC-ARCHIVE-NOTES">F.5.2. Notes</a></span></dt><dt><span class="sect2"><a href="basic-archive.html#BASIC-ARCHIVE-AUTHOR">F.5.3. Auteur</a></span></dt></dl></div><a id="id-1.11.7.16.2" class="indexterm"></a><p>
  <code class="filename">basic_archive</code> est un exemple de module d'archivage. Ce
  module copie les fichiers de segment WAL complets vers le répertoire spécifié.
  Ce n'est pas spécialement utile, mais peut servir de point de
  départ au développement de votre propre module d'archivage. Pour plus
  d'informations à propos des modules d'archivage, voir
  <a class="xref" href="archive-modules.html" title="Chapitre 49. Modules d'archivage">Chapitre 49</a>.
 </p><p>
  Pour fonctionner, ce module doit être chargé via
  <a class="xref" href="runtime-config-wal.html#GUC-ARCHIVE-LIBRARY">archive_library</a>, et <a class="xref" href="runtime-config-wal.html#GUC-ARCHIVE-MODE">archive_mode</a>
  doit être activé.
 </p></div>

### F\.5\.1\. Paramètres de configuration { id="BASIC-ARCHIVE-CONFIGURATION-PARAMETERS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="varname">basic_archive.archive_directory</code> (<code class="type">string</code>)
     <a id="id-1.11.7.16.5.2.1.1.3" class="indexterm"></a>
    </span></dt><dd><p>
      Répertoire où le serveur devra copier les fichiers de segment WAL. Ce
      répertoire doit déjà exister. La valeur par défaut est une chaîne de
      caractères vide, ce qui stoppe l'archivage des WAL ; mais si
      <a class="xref" href="runtime-config-wal.html#GUC-ARCHIVE-MODE">archive_mode</a> est activé, le serveur va se mettre à
      accumuler les fichiers en attendant qu'on lui fournisse une nouvelle valeur.
     </p></dd></dl></div><p>
   Les paramètres suivants doivent être configurés dans le fichier <code class="filename">postgresql.conf</code>.
   Une utilisation typique serait :
  </p><pre class="programlisting">
# postgresql.conf
archive_mode = 'on'
archive_library = 'basic_archive'
basic_archive.archive_directory = '/chemin/vers/repertoire_archive'
</pre></div>

### F\.5\.2\. Notes { id="BASIC-ARCHIVE-NOTES" }

<div class="pgContent"><p>
   Des arrêts brutaux du serveur peuvent laisser des fichiers temporaires avec le préfixe
   <code class="filename">archtemp</code> dans le répertoire d'archivage. Il est
   recommandé de supprimer de tels fichiers avant de redémarrer le serveur après
   un arrêt brutal. Il est tout à fait possible de les supprimer pendant
   le fonctionnement du serveur, tant qu'ils ne sont plus liés à
   aucun processus d'archivage encore en cours, bien qu'il faille tout de même
   procéder avec prudence avec ce type d'opérations.
  </p></div>

### F\.5\.3\. Auteur { id="BASIC-ARCHIVE-AUTHOR" }

<div class="pgContent"><p>
   Nathan Bossart
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="basebackup-to-shell.html" title="F.4. basebackup_to_shell  --  module d&#x27;exemple &quot;shell&quot; pour pg_basebackup"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.4. basebackup_to_shell  --  module d&#x27;exemple &quot;shell&quot; pour pg_basebackup</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/basic-archive.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="bloom.html" title="F.6. bloom  --  méthode d&#x27;accès aux index pour des filtres bloom">F.6. bloom  --  méthode d&#x27;accès aux index pour des filtres bloom <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/basic-archive.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/basic-archive.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
