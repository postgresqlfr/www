---
title: "pg_config"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_config</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-pgconfig.html">18</a> / <strong>17</strong> / <a href="../16/app-pgconfig.html">16</a> / <a href="../15/app-pgconfig.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-pgcombinebackup.html" title="pg_combinebackup"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_combinebackup</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/app-pgconfig.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgdump.html" title="pg_dump">pg_dump <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-PGCONFIG"></a><div class="titlepage"></div><a id="id-1.9.4.13.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_config</span></span>

<div class="pgContent"><p>pg_config — récupèrer des informations sur la version installée de
   <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.13.4.1"><code class="command">pg_config</code> [<em class="replaceable"><code>option</code></em>...]</p></div></div>

## Description { id="id-1.9.4.13.5" }

<div class="pgContent"><p>
   L'outil <span class="application">pg_config</span> affiche les paramètres de configuration de
   la version installée de <span class="productname">PostgreSQL</span>. Il peut, par
   exemple, d'être utilisé par des paquets logiciels qui souhaitent s'interfacer
   avec <span class="productname">PostgreSQL</span> pour faciliter la recherche des fichiers
   d'entêtes requis et des bibliothèques.
  </p></div>

## Options { id="id-1.9.4.13.6" }

<div class="pgContent"><p>
   Pour utiliser <span class="application">pg_config</span>, une ou plusieurs des
   options suivantes doivent être fournies :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">--bindir</code></span></dt><dd><p>
       Afficher l'emplacement des exécutables utilisateur. Par exemple,
       pour trouver le programme <code class="command">psql</code>. C'est aussi
       normalement l'emplacement du programme <code class="filename">pg_config</code>.
      </p></dd><dt><span class="term"><code class="option">--docdir</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers de documentation.
      </p></dd><dt><span class="term"><code class="option">--htmldir</code></span></dt><dd><p>
       Affiche l'emplacement des fichiers de documentation HTML.
      </p></dd><dt><span class="term"><code class="option">--includedir</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers d'entêtes C des interfaces clientes.
      </p></dd><dt><span class="term"><code class="option">--pkgincludedir</code></span></dt><dd><p>
       Afficher l'emplacement des autres fichiers d'entête C.
      </p></dd><dt><span class="term"><code class="option">--includedir-server</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers d'entêtes C pour la programmation du
       serveur.
      </p></dd><dt><span class="term"><code class="option">--libdir</code></span></dt><dd><p>
       Afficher l'emplacement des bibliothèques.
      </p></dd><dt><span class="term"><code class="option">--pkglibdir</code></span></dt><dd><p>
       Afficher l'emplacement des modules chargeables dynamiquement ou celui que
       le serveur peut parcourir pour les trouver. (D'autres fichiers de données
       dépendant de l'architecture peuvent aussi être installés dans ce
       répertoire.)
      </p></dd><dt><span class="term"><code class="option">--localedir</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers de support de la locale (c'est une
       chaîne vide si le support de la locale n'a pas été configuré lors de
       la construction de <span class="productname">PostgreSQL</span>).
      </p></dd><dt><span class="term"><code class="option">--mandir</code></span></dt><dd><p>
       Afficher l'emplacement des pages de manuel.
      </p></dd><dt><span class="term"><code class="option">--sharedir</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers de support qui ne dépendent pas de
       l'architecture.
      </p></dd><dt><span class="term"><code class="option">--sysconfdir</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers de configuration du système.
      </p></dd><dt><span class="term"><code class="option">--pgxs</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers makefile d'extensions.
      </p></dd><dt><span class="term"><code class="option">--configure</code></span></dt><dd><p>
       Afficher les options passées au script <code class="filename">configure</code>
       lors de la configuration de <span class="productname">PostgreSQL</span> en vue
       de sa construction. Cela peut être utilisé pour reproduire une
       configuration identique ou pour trouver les options avec lesquelles un
       paquet binaire a été construit. (Néanmoins, les paquets binaires
       contiennent souvent des correctifs personnalisés par le vendeur.)
       Voir aussi les exemples ci-dessous.
      </p></dd><dt><span class="term"><code class="option">--cc</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">CC</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Cela affiche le
       compilateur C utilisé.
      </p></dd><dt><span class="term"><code class="option">--cppflags</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">CPPFLAGS</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Cela affiche les
       options du compilateur C nécessaires pour l'exécution du préprocesseur
       (typiquement, les options <code class="literal">-I</code>).
      </p></dd><dt><span class="term"><code class="option">--cflags</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">CFLAGS</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Cela affiche les
       options du compilateur C.
      </p></dd><dt><span class="term"><code class="option">--cflags_sl</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">CFLAGS_SL</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Cela affiche les
       options supplémentaires du compilateur C utilisées pour
       construire les bibliothèques partagées.
      </p></dd><dt><span class="term"><code class="option">--ldflags</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">LDFLAGS</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Cela affiche les
       options de l'éditeur de liens.
      </p></dd><dt><span class="term"><code class="option">--ldflags_ex</code></span></dt><dd><p>
       Afficher la valeur de la variable <code class="varname">LDFLAGS_EX</code>
       utilisée lors de la construction de
       <span class="productname">PostgreSQL</span>. Cela affiche les options de
       l'éditeur de liens uniquement pour la construction des exécutables.
      </p></dd><dt><span class="term"><code class="option">--ldflags_sl</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">LDFLAGS_SL</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Cela affiche les
       options de l'éditeur de liens utilisées pour construire seulement les
       bibliothèques partagées.
      </p></dd><dt><span class="term"><code class="option">--libs</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">LIBS</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Elle contient
       habituellement les options <code class="literal">-l</code> pour les bibliothèques
       externes auxquelles <span class="productname">PostgreSQL</span> est lié.
      </p></dd><dt><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Afficher la version de <span class="productname">PostgreSQL</span>.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche de l'aide à propos des arguments en ligne de commande avec
       <span class="application">pg_config</span>, puis quitte.
      </p></dd></dl></div><p>

   Si plusieurs options sont données, l'information est affichée dans cet ordre,
   un élément par ligne. Si aucune option n'est donnée, toutes les informations
   disponibles sont affichées avec des étiquettes.
  </p></div>

## Notes { id="id-1.9.4.13.7" }

<div class="pgContent"><p>
   Les options <code class="option">--docdir</code>, <code class="option">--pkgincludedir</code>,
   <code class="option">--localedir</code>, <code class="option">--mandir</code>,
   <code class="option">--sharedir</code>, <code class="option">--sysconfdir</code>,
   <code class="option">--cc</code>, <code class="option">--cppflags</code>,
   <code class="option">--cflags</code>, <code class="option">--cflags_sl</code>,
   <code class="option">--ldflags</code>, <code class="option">--ldflags_sl</code>
   et <code class="option">--libs</code> sont apparues avec <span class="productname">PostgreSQL</span>
   8.1.
   L'option <code class="option">--htmldir</code> n'est disponible qu'à partir de
   <span class="productname">PostgreSQL</span> 8.4.
   The option <code class="option">--ldflags_ex</code> was added in <span class="productname">PostgreSQL</span> 9.0.
  </p></div>

## Exemple { id="id-1.9.4.13.8" }

<div class="pgContent"><p>
   Reproduire la configuration de construction de l'installation actuelle
   de PostgreSQL :
   </p><pre class="programlisting">eval ./configure `pg_config --configure`
   </pre><p>
   La sortie de <code class="literal">pg_config --configure</code> contient les guillemets
   du shell de sorte que les arguments contenant des espaces soient
   représentés correctement. Du coup, il est nécessaire d'utiliser
   <code class="literal">eval</code> pour obtenir des résultats corrects.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-pgcombinebackup.html" title="pg_combinebackup"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_combinebackup</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/app-pgconfig.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgdump.html" title="pg_dump">pg_dump <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/app-pgconfig.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/pg_config-ref.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
