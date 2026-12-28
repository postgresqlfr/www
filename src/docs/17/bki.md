---
title: "Chapitre 67. Déclaration du catalogue système et contenu initial"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Déclaration du catalogue système et contenu initial</span><div class="supported-versions">Supported Versions: <a href="../18/bki.html">18</a> / <strong>17</strong> / <a href="../16/bki.html">16</a> / <a href="../15/bki.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="two-phase.html" title="66.4. Transactions en deux phases"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 66.4. Transactions en deux phases</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="internals.html" title="Partie VII. Internes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/bki.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="system-catalog-declarations.html" title="67.1. Règles de déclaration de catalogue système">67.1. Règles de déclaration de catalogue système <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## Chapitre 67\. Déclaration du catalogue système et contenu initial { id="BKI" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="system-catalog-declarations.html">67.1. Règles de déclaration de catalogue système</a></span></dt><dt><span class="sect1"><a href="system-catalog-initial-data.html">67.2. Données initiales du catalogue système</a></span></dt><dd><dl><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-INITIAL-DATA-FORMAT">67.2.1. Format de fichier de données</a></span></dt><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-OID-ASSIGNMENT">67.2.2. Affectation d'OID</a></span></dt><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-OID-REFERENCES">67.2.3. Recherche de référence d'OID</a></span></dt><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-AUTO-ARRAY-TYPES">67.2.4. Création automatique des types de tableau</a></span></dt><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-RECIPES">67.2.5. Recettes pour éditer les fichiers de données</a></span></dt></dl></dd><dt><span class="sect1"><a href="bki-format.html">67.3. Format des fichiers <acronym class="acronym">BKI</acronym></a></span></dt><dt><span class="sect1"><a href="bki-commands.html">67.4. Commandes <acronym class="acronym">BKI</acronym></a></span></dt><dt><span class="sect1"><a href="bki-structure.html">67.5. Structure du fichier <acronym class="acronym">BKI</acronym> de <span class="quote">« <span class="quote">bootstrap</span> »</span></a></span></dt><dt><span class="sect1"><a href="bki-example.html">67.6. Exemple BKI</a></span></dt></dl></div><p>
  <span class="productname">PostgreSQL</span> utilise de nombreux catalogues systèmes
  différents pour garder la trace de l'existence et les propriétés des objets
  des bases de données, tels que les tables et les fonctions.  Il n'y a aucune
  différence physique entre un catalogue système et une table utilisateur
  standard, mais le code C des processus clients connaît la structure et les
  propriétés de chaque catalogue, et peut les manipuler directement à un bas
  niveau.  Ainsi, par exemple, il est déconseillé de tenter de modifier la
  structure d'un catalogue à la volée ; cela casserait de nombreuses suppositions
  inscrites dans le code C sur comment les lignes du catalogues sont arrangées.
  Mais les structures des catalogues peuvent changer entre plusieurs versions
  majeures.
 </p><p>
  Les structures des catalogues sont déclarées dans des en-têtes de fichiers C
  spécialement formatées dans le répertoire
  <code class="filename">src/include/catalog/</code> du code source.
  Il existe pour chaque catalogue un fichier d'en-tête nommé d'après le catalogue
  (par exemple, <code class="filename">pg_class.h</code> pour
  <code class="structname">pg_class</code>), qui définit l'ensemble des colonnes que
  le catalogue a, ainsi que certaines autres propriétés basiques telles que son
  OID.
 </p><p>
  Beaucoup des catalogues ont des données initiales qui doivent être chargées
  à l'intérieur durant la phase de <span class="quote">« <span class="quote">bootstrap</span> »</span>
  d'<span class="application">initdb</span>, pour amener le système à un point où il
  est capable d'exécuter des ordres SQL.  (Par exemple,
  <code class="filename">pg_class.h</code> doit contenir une entrée pour lui-même, ainsi
  qu'autant d'entrées pour chacun des autres catalogues système et index.)
  Ces données initiales sont conservées dans un format éditable dans des
  fichiers de données qui sont également stockés dans le répertoire
  <code class="filename">src/include/catalog/</code>.  Par exemple,
  <code class="filename">pg_proc.dat</code> décrit toutes les lignes initiales qui
  doivent être insérées dans le catalogue <code class="structname">pg_proc</code>.
 </p><p>
  Pour créer les fichiers de catalogue et y charger ces données initiales,
  un processus client fonctionnant en mode <span class="quote">« <span class="quote">bootstrap</span> »</span> lit un fichier
  <acronym class="acronym">BKI</acronym> (Backend Interface) contenant les commandes et les
  données initiales.  Le fichier <code class="filename">postgres.bki</code> utilisé
  dans ce mode est préparé à partir des en-têtes et fichiers de données
  susmentionnés, en même temps que la création d'une distribution
  <span class="productname">PostgreSQL</span>, par un script Perl nommé
  <code class="filename">genbki.pl</code>.
  Bien qu'il soit spécifique à une version précise de
  <span class="productname">PostgreSQL</span>, <code class="filename">postgres.bki</code> ne
  dépend pas de la plateforme et est installé dans le sous-répertoire
  <code class="filename">share</code> de l'arborescence installée.
 </p><p>
  <code class="filename">genbki.pl</code> produit également des fichiers d'en-tête
  dérivés pour chaque catalogue, par exemple <code class="filename">pg_class_d.h</code>
  pour le catalogue <code class="structname">pg_class</code>.  Ce fichier contient des
  définitions de macro automatiquement générées, et peut contenir d'autres
  macros, déclarations d'énumérations, etc qui peuvent être utiles pour du code
  C client qui lit un catalogue en particulier.
 </p><p>
  La plupart des développeurs de PostgreSQL n'ont pas besoin de se préoccuper
  directement du fichier <acronym class="acronym">BKI</acronym>, mais presque toutes les
  fonctionnalités non triviales ajoutées dans les processus clients
  nécessiteront de modifier les fichiers d'en-tête de catalogue et/ou les
  fichiers de données initiales.  Le reste de ce chapitre donne des informations
  sur ce sujet, et par souci de complétude décrit le format de fichier
  <acronym class="acronym">BKI</acronym>.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="two-phase.html" title="66.4. Transactions en deux phases"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 66.4. Transactions en deux phases</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="internals.html" title="Partie VII. Internes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/bki.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="system-catalog-declarations.html" title="67.1. Règles de déclaration de catalogue système">67.1. Règles de déclaration de catalogue système <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/bki.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/bki.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
