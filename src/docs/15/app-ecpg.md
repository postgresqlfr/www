---
title: "ecpg"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">ecpg</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-ecpg.html">18</a> / <a href="../17/app-ecpg.html">17</a> / <a href="../16/app-ecpg.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-dropuser.html" title="dropuser"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> dropuser</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/app-ecpg.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgamcheck.html" title="pg_amcheck">pg_amcheck <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-ECPG"></a><div class="titlepage"></div><a id="id-1.9.4.8.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">ecpg</span></span>

<div class="pgContent"><p><span class="application">ecpg</span> — Préprocesseur C pour le SQL embarqué</p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.8.4.1"><code class="command">ecpg</code> [<em class="replaceable"><code>option</code></em>...]  <em class="replaceable"><code>fichier</code></em>... </p></div></div>

## Description { id="APP-ECPG-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">ecpg</code> est le préprocesseur du SQL embarqué pour les
   programmes écrits en C. Il convertit des programmes écrits en C contenant des instructions SQL
   embarqué en code C normal. Pour se faire, les appels au SQL sont remplacés par des
   appels spéciaux de fonctions. Les fichiers en sortie peuvent être traités
   par n'importe quel compilateur C.
  </p><p>
   <code class="command">ecpg</code> convertit chaque fichier en entrée, donné sur la
   ligne de commande, en un fichier C correspondant. Si le nom d'un fichier en
   entrée n'a pas d'extension, <code class="filename">.pgc</code> est supposé.
   L'extension du fichier sera remplacée par <code class="filename">.c</code> pour
   construire le nom du fichier en sortie. Mais ce nom peut aussi être
   surchargé en utilisant l'option <code class="option">-o</code>.
  </p><p>
   Si un nom de fichier en entrée est simplement <code class="literal">-</code>,
   <code class="command">ecpg</code> lit le source du programme à partir de l'entrée
   standard (et écrit sur la sortie standard, sauf si ce comportement est
   surchargé avec l'option <code class="option">-o</code>).
  </p><p>
   Cette page de référence ne décrit pas le langage SQL embarqué.
   Voir <a class="xref" href="ecpg.html" title="Chapitre 36. ECPG -- SQL embarqué en C">Chapitre 36</a> pour plus d'informations sur ce thème.
  </p></div>

## Options { id="id-1.9.4.8.6" }

<div class="pgContent"><p>
   <code class="command">ecpg</code> accepte les arguments suivants en ligne de
   commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-c</code></span></dt><dd><p>
       Engendre automatiquement du code C à partir de code SQL. Actuellement,
       cela fonctionne pour <code class="literal">EXEC SQL TYPE</code>.
      </p></dd><dt><span class="term"><code class="option">-C <em class="replaceable"><code>mode</code></em></code></span></dt><dd><p>
       Initialise un mode de compatibilité. <em class="replaceable"><code>mode</code></em>
       peut être <code class="literal">INFORMIX</code>, <code class="literal">INFORMIX_SE</code>
       ou <code class="literal">ORACLE</code>.
      </p></dd><dt><span class="term"><code class="option">-D <em class="replaceable"><code>symbole</code></em>[=<em class="replaceable"><code>valeur</code></em>]</code></span></dt><dd><p>
       Définit un symbole du préprocesseur, tout comme la directive
       <code class="command">EXEC SQL DEFINE</code> directive. Si aucune
       <em class="replaceable"><code>valeur</code></em> n'a été indiqué, le symbole
       est défini avec la valeur <code class="literal">1</code>.
      </p></dd><dt><span class="term"><code class="option">-h</code></span></dt><dd><p>
       Traite les fichiers d'en-tête. Quand cette option est utilisée,
       l'extension du fichier en sortie devient <code class="literal">.h</code>, et non
       pas <code class="literal">.c</code>, et l'extension par défaut du fichier en
       entrée est <code class="literal">.pgh</code>, et non pas <code class="literal">.pgc</code>.
       De plus, l'option <code class="option">-c</code> est forcée.
      </p></dd><dt><span class="term"><code class="option">-i</code></span></dt><dd><p>
       Les fichiers d'en-tête du système sont également analysés.
      </p></dd><dt><span class="term"><code class="option">-I <em class="replaceable"><code>répertoire</code></em></code></span></dt><dd><p>
       Spécifie un chemin d'inclusion supplémentaire, utilisé pour trouver les
       fichiers inclus via <code class="literal">EXEC SQL INCLUDE</code>. Par défaut, il
       s'agit de <code class="filename">.</code> (répertoire courant),
       <code class="filename">/usr/local/include</code>, du répertoire de fichiers entêtes de
       <span class="productname">PostgreSQL</span> défini à la compilation (par défaut :
       <code class="filename">/usr/local/pgsql/include</code>), puis de
       <code class="filename">/usr/include</code>, dans cet ordre.
      </p></dd><dt><span class="term"><code class="option">-o <em class="replaceable"><code>nom_fichier</code></em></code></span></dt><dd><p>
       Indique le nom du fichier de sortie, <em class="replaceable"><code>nom_fichier</code></em>,
       utilisé par <code class="command">ecpg</code>.
       Écrire <code class="literal">-o -</code> pour envoyer toute la sortie sur la
       sortie standard.
      </p></dd><dt><span class="term"><code class="option">-r <em class="replaceable"><code>option</code></em></code></span></dt><dd><p>
       Sélectionne un comportement en exécution. <em class="replaceable"><code>option</code></em>
       peut avoir une des valeurs suivantes :
       </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">no_indicator</code></span></dt><dd><p>
           Ne pas utiliser d'indicateurs mais utiliser à la place des valeurs
           spéciales pour représenter les valeurs NULL. Historiquement, certaines
           bases de données utilisent cette approche.
          </p></dd><dt><span class="term"><code class="option">prepare</code></span></dt><dd><p>
           Préparer toutes les instructions avant de les utiliser. Libecpg
           conservera un cache d'instructions préparées et réutilisera une
           instruction si elle est de nouveau exécutée. Si le cache est plein,
           libecpg libérera l'instruction la moins utilisée.
          </p></dd><dt><span class="term"><code class="option">questionmarks</code></span></dt><dd><p>
           Autoriser les points d'interrogation comme marqueur pour des raisons
           de compatibilité. C'était la valeur par défaut il y a longtemps.
          </p></dd></dl></div><p>
      </p></dd><dt><span class="term"><code class="option">-t</code></span></dt><dd><p>
       Active la validation automatique (autocommit) des transactions. Dans ce
       mode, chaque commande SQL est validée automatiquement, sauf si elle est à
       l'intérieur d'un bloc de transaction explicite. Dans le mode par défaut,
       les commandes ne sont validées qu'à l'exécution de
       <code class="command">EXEC SQL COMMIT</code>.
      </p></dd><dt><span class="term"><code class="option">-v</code></span></dt><dd><p>
       Affiche des informations supplémentaires dont la version et
       le chemin des entêtes.
      </p></dd><dt><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">ecpg</span> et quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">ecpg</span> et quitte.
      </p></dd></dl></div><p>
  </p></div>

## Notes { id="id-1.9.4.8.7" }

<div class="pgContent"><p>
   Lors de la compilation de fichiers C prétraités, le compilateur a
   besoin de trouver les fichiers d'en-tête <span class="application">ECPG</span>
   dans le répertoire des entêtes de <span class="productname">PostgreSQL</span>. De ce fait, il
   faut généralement utiliser l'option <code class="option">-I</code> lors de l'appel du
   compilateur (c'est-à-dire <code class="literal">-I/usr/local/pgsql/include</code>).
  </p><p>
   Les programmes C qui utilisent du SQL embarqué doivent être liés
   avec la bibliothèque <code class="filename">libecpg</code>. Cela peut peut être
   effectué, par exemple, en utilisant
   les options de l'éditeur de liens <code class="literal">-L/usr/local/pgsql/lib -lecpg</code>.
  </p><p>
   La valeur réelle des répertoires, fonction de l'installation, peut
   être obtenue par l'utilisation de la commande <a class="xref" href="app-pgconfig.html" title="pg_config"><span class="refentrytitle"><span class="application">pg_config</span></span></a>.
  </p></div>

## Exemples { id="id-1.9.4.8.8" }

<div class="pgContent"><p>
   Soit un fichier source C contenant du SQL embarqué nommé
   <code class="filename">prog1.pgc</code>. Il peut être transformé en programme exécutable à l'aide des commandes suivantes :
   </p><pre class="programlisting">ecpg prog1.pgc
cc -I/usr/local/pgsql/include -c prog1.c
cc -o prog1 prog1.o -L/usr/local/pgsql/lib -lecpg
   </pre><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-dropuser.html" title="dropuser"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> dropuser</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/app-ecpg.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgamcheck.html" title="pg_amcheck">pg_amcheck <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/app-ecpg.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/ecpg-ref.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
