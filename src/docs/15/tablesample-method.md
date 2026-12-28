---
title: "Chapitre 60. Écrire une méthode d'échantillonnage de table"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Écrire une méthode d'échantillonnage de table</span><div class="supported-versions">Supported Versions: <a href="../18/tablesample-method.html">18</a> / <a href="../17/tablesample-method.html">17</a> / <a href="../16/tablesample-method.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="fdw-row-locking.html" title="59.5. Le verrouillage de ligne dans les wrappers de données distantes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 59.5. Le verrouillage de ligne dans les wrappers de données distantes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="internals.html" title="Partie VII. Internes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/tablesample-method.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tablesample-support-functions.html" title="60.1. Fonctions de support d&#x27;une méthode d&#x27;échantillonnage">60.1. Fonctions de support d&#x27;une méthode d&#x27;échantillonnage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## Chapitre 60\. Écrire une méthode d'échantillonnage de table { id="TABLESAMPLE-METHOD" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="tablesample-support-functions.html">60.1. Fonctions de support d'une méthode d'échantillonnage</a></span></dt></dl></div><a id="id-1.10.11.2" class="indexterm"></a><a id="id-1.10.11.3" class="indexterm"></a><p>
  L'implémentation de la clause <code class="literal">TABLESAMPLE</code> de
  <span class="productname">PostgreSQL</span> supporte l'utilisation de
  méthodes personnalisées d'échantillonnage de table, en plus des
  méthodes <code class="literal">BERNOULLI</code> et <code class="literal">SYSTEM</code>
  qui sont requises par le standard SQL. La méthode d'échantillonnage
  détermine les lignes de la table sélectionnées lorsque
  la clause <code class="literal">TABLESAMPLE</code> est utilisée.
 </p><p>
  Au niveau SQL, une méthode d'échantillonnage de table est représentée
  par une simple fonction, classiquement implémentée en C, et qui a
  la signature suivante :
  </p><pre class="programlisting">
method_name(internal) RETURNS tsm_handler
  </pre><p>
  Le nom de la fonction est le même que le nom de la méthode
  apparaissant dans la clause <code class="literal">TABLESAMPLE</code>. L'argument
  <code class="type">internal</code> est factice (il a toujours une valeur de
  zéro) qui sert uniquement à interdire que cette fonction soit
  appelée directement à partir d'une commande SQL. Le résultat
  de cette fonction doit être une structure allouée avec palloc
  de type <code class="type">TsmRoutine</code>, qui contient des pointeurs de
  fonction supportant la méthode d'échantillonnage. Ces fonctions
  sont des fonctions C pleines et entières qui ne sont ni visibles ni
  appellables au niveau SQL. Les fonctions de support sont décrites
  dans le <a class="xref" href="tablesample-support-functions.html" title="60.1. Fonctions de support d'une méthode d'échantillonnage">Section 60.1</a>.
 </p><p>
  En plus des pointeurs de fonction, la structure <code class="type">TsmRoutine</code>
  doit fournir ces champs additionnels :
 </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">List *parameterTypes</code></span></dt><dd><p>
     Il s'agit d'une liste d'OID contenant les OID des types de
     données du ou des paramètre(s) qui seront acceptés par la
     clause <code class="literal">TABLESAMPLE</code> lorsque cette méthode
     d'échantillonnage sera utilisée. Par exemple, pour les méthodes
     incluses, cette liste contient un simple élément avec la valeur
     <code class="literal">FLOAT4OID</code>, qui représente le pourcentage
     d'échantillonnage. Les méthodes d'échantillonnage personnalisées
     peuvent avoir des paramètres en plus ou différents.
    </p></dd><dt><span class="term"><code class="literal">bool repeatable_across_queries</code></span></dt><dd><p>
     Si <code class="literal">true</code>, la méthode d'échantillonnage
     peut renvoyer des échantillons identiques pour des requêtes
     successives, si les mêmes paramètres et la valeur de graine de la
     clause <code class="literal">REPEATABLE</code> sont fournis à chaque fois et
     que le contenu de la table n'a pas changé. Lorsque positionné à
     <code class="literal">false</code>, la clause <code class="literal">REPEATABLE</code>
     n'est pas acceptée comme valable pour la méthode
     d'échantillonnage.
    </p></dd><dt><span class="term"><code class="literal">bool repeatable_across_scans</code></span></dt><dd><p>
     Si <code class="literal">true</code>, la méthode d'échantillonnage peut
     renvoyer des échantillons identiques pour des parcours successifs
     dans la même requête (en supposant des paramètres, une graine
     et une image de la base inchangés). Lorsque positionné à
     <code class="literal">false</code>, le planificateur ne sélectionnera pas
     des plans qui requièrent de parcourir la table échantillonnée
     plus d'une fois, dans la mesure où ceci pourrait entraîner des
     résultats de sortie incohérents.
    </p></dd></dl></div><p>
  La structure <code class="type">TsmRoutine</code> est déclarée dans le
  fichier <code class="filename">src/include/access/tsmapi.h</code>, auquel il
  convient de se référer pour des détails supplémentaires.
 </p><p>
  Les méthodes d'échantillonnage de table incluses dans
  la distribution standard sont de bonnes références
  pour écrire la vôtre. Jeter un œil dans le répertoire
  <code class="filename">src/backend/access/tablesample</code> de l'arbre
  des sources pour les méthodes incluses, et dans le répertoire
  <code class="filename">contrib</code> pour des méthodes additionnelles.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="fdw-row-locking.html" title="59.5. Le verrouillage de ligne dans les wrappers de données distantes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 59.5. Le verrouillage de ligne dans les wrappers de données distantes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="internals.html" title="Partie VII. Internes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/tablesample-method.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tablesample-support-functions.html" title="60.1. Fonctions de support d&#x27;une méthode d&#x27;échantillonnage">60.1. Fonctions de support d&#x27;une méthode d&#x27;échantillonnage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/tablesample-method.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/tablesample-method.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
