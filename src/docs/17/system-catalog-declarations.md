---
title: "67.1. Règles de déclaration de catalogue système"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="bki.html">Déclaration du catalogue système et contenu initial</a></span> » <span class="breadcrumb-node">Règles de déclaration de catalogue système</span><div class="supported-versions">Supported Versions: <a href="../18/system-catalog-declarations.html">18</a> / <strong>17</strong> / <a href="../16/system-catalog-declarations.html">16</a> / <a href="../15/system-catalog-declarations.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="bki.html" title="Chapitre 67. Déclaration du catalogue système et contenu initial"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 67. Déclaration du catalogue système et contenu initial</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="bki.html" title="Chapitre 67. Déclaration du catalogue système et contenu initial"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/system-catalog-declarations.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="system-catalog-initial-data.html" title="67.2. Données initiales du catalogue système">67.2. Données initiales du catalogue système <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 67\.1\. Règles de déclaration de catalogue système { id="SYSTEM-CATALOG-DECLARATIONS" }

<div class="pgContent"><p>
   La partie cruciale d'un fichier d'en-tête de catalogue est une définition de
   structure C décrivant l'agencement de chaque ligne dans le catalogue.  Cela
   commence avec une macro <code class="literal">CATALOG</code>, qui, pour autant que le
   compilateur C est concerné, est juste un raccourci pour <code class="literal">typedef
    struct FormData_<em class="replaceable"><code>catalogname</code></em></code>.
   Chaque champ dans cette structure donne naissance à une colonne de catalogue.
   Les champs peuvent être annotés en utilisant les macros de propriété BKI
   décrites dans <code class="filename">genbki.h</code>, par exemple pour définir une
   valeur par défaut pour un champ pour le marquer comme potentiellement NULL ou
   non. La ligne <code class="literal">CATALOG</code> peut également être annotée,
   avec d'autres macros de propriété décrites dans <code class="filename">genbki.h</code>,
   pour définir d'autres propriétés du catalogue dans son ensemble, par exemple
   s'il s'agit d'une relation partagée.
  </p><p>
   Le code de cache du catalogue système (et la plupart du code concernant le
   catalogue en général) part du principe que la partie de taille fixe de toutes
   les lignes de tous les catalogues système sont vraiment présentes, car il
   associe cette déclaration de structure C sur elles.  Ainsi, tous les champs
   de longueur variable et tous les champs potentiellement NULL doivent être
   placés à la fin, et ils ne peuvent pas être accédés comme des champs de
   structure. Par exemple, si vous essayez de positionner
   <code class="structname">pg_type</code>.<code class="structfield">typrelid</code> à
   NULL, cela échouerait quand certaines parties du code essaient de référencer
   <code class="literal">typetup-&gt;typrelid</code> (ou pire,
   <code class="literal">typetup-&gt;typelem</code>, car cela suit
   <code class="structfield">typrelid</code>).  Cela aurait pour conséquence des
   erreurs aléatoires ou même des erreurs de segmentation.
  </p><p>
   Comme protection contre ce type d'erreurs, les champs de longueur variable
   ou potentiellement NULL ne devraient pas être fait directement visibles
   pour le compilateur C. Cela se fait en les entourant de
   <code class="literal">#ifdef CATALOG_VARLEN</code> ... <code class="literal">#endif</code> (où
   <code class="literal">CATALOG_VARLEN</code> est un symbole qui n'est jamais défini).
   Cela empêche le code C d'imprudemment essayer d'accéder à des champs qui
   pourraient ne pas être là ou pourraient être à des décalage différents.
   Comme protection contre la création de lignes incorrectes, nous exigeons
   que toutes les colonnes qui devraient être non NULL soient marquées comme
   telles dans <code class="structname">pg_attribute</code>.  Le code de <span class="quote">« <span class="quote">bootstrap</span> »</span>
   marquera automatiquement les colonnes comme <code class="literal">NOT NULL</code> si
   elles sont de taille fixe et ne sont précédées d'aucune colonne potentiellement NULL
   ou à taille variable.
   Quand cette règle ne convient pas, vous pouvez forcer un marquage correct en
   utilisant les annotations <code class="literal">BKI_FORCE_NOT_NULL</code> et
   <code class="literal">BKI_FORCE_NULL</code> selon les besoins.
  </p><p>
   Le code client ne devrait pas inclure de fichier d'en-tête de catalogue
   <code class="filename">pg_xxx.h</code>, car ces fichiers peuvent contenir du code C
   qui ne compilerait pas en dehors des processus clients.  (Typiquement, cela
   arrive car ces fichiers contiennent également des déclarations pour des
   fonctions dans des fichiers de <code class="filename">src/backend/catalog/</code>.)
   À la place, le client peut inclure les en-têtes correspondantes
   <code class="filename">pg_xxx_d.h</code> générées, qui contiendront les OID définis
   par des <code class="literal">#define</code> et toute autre donnée qui peut être utile
   pour le code client.  Si vous voulez que des macros ou d'autre code soient
   visibles par le code client, écrivez <code class="literal">#ifdef
    EXPOSE_TO_CLIENT_CODE</code> ... <code class="literal">#endif</code> autour de cette
   section pour demander à <code class="filename">genbki.pl</code> de copier cette
   section dans l'en-tête <code class="filename">pg_xxx_d.h</code>.
  </p><p>
   Une petite partie des catalogues est tellement fondamentale qu'ils ne peuvent
   même pas être créés par la commande <acronym class="acronym">BKI</acronym>
   <code class="literal">create</code> qui est utilisée pour la plupart des catalogues,
   car cette commande a besoin d'écrire des informations dans ces catalogues
   pour décrire les nouveaux catalogues.  Ceux-ci sont appelés les catalogues
   <em class="firstterm">bootstrap</em>, et en définir un nécessite beaucoup de
   travail supplémentaire : vous devez manuellement préparer les entrées
   appropriées pour eux dans le contenu pré-chargé de
   <code class="structname">pg_class</code> et <code class="structname">pg_type</code>, et ces
   entrées auront besoin d'être modifiées pour les futures changements de la
   structure du catalogue.  (Les catalogues <span class="quote">« <span class="quote">bootstrap</span> »</span> nécessitent également des
   entrées pré-chargées dans <code class="structname">pg_attribute</code>, mais
   heureusement, <code class="filename">genbki.pl</code> gère maintenant cette corvée.)
   Évitez de faire des nouveaux catalogues comme catalogue <span class="quote">« <span class="quote">bootstrap</span> »</span> si cela est
   possible.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="bki.html" title="Chapitre 67. Déclaration du catalogue système et contenu initial"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 67. Déclaration du catalogue système et contenu initial</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="bki.html" title="Chapitre 67. Déclaration du catalogue système et contenu initial"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/system-catalog-declarations.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="system-catalog-initial-data.html" title="67.2. Données initiales du catalogue système">67.2. Données initiales du catalogue système <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/system-catalog-declarations.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/bki.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
