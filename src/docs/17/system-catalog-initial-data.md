---
title: "67.2. Données initiales du catalogue système"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="bki.html">Déclaration du catalogue système et contenu initial</a></span> » <span class="breadcrumb-node">Données initiales du catalogue système</span><div class="supported-versions">Supported Versions: <a href="../18/system-catalog-initial-data.html">18</a> / <strong>17</strong> / <a href="../16/system-catalog-initial-data.html">16</a> / <a href="../15/system-catalog-initial-data.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="system-catalog-declarations.html" title="67.1. Règles de déclaration de catalogue système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 67.1. Règles de déclaration de catalogue système</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="bki.html" title="Chapitre 67. Déclaration du catalogue système et contenu initial"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/system-catalog-initial-data.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="bki-format.html" title="67.3. Format des fichiers BKI">67.3. Format des fichiers BKI <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 67\.2\. Données initiales du catalogue système { id="SYSTEM-CATALOG-INITIAL-DATA" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-INITIAL-DATA-FORMAT">67.2.1. Format de fichier de données</a></span></dt><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-OID-ASSIGNMENT">67.2.2. Affectation d'OID</a></span></dt><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-OID-REFERENCES">67.2.3. Recherche de référence d'OID</a></span></dt><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-AUTO-ARRAY-TYPES">67.2.4. Création automatique des types de tableau</a></span></dt><dt><span class="sect2"><a href="system-catalog-initial-data.html#SYSTEM-CATALOG-RECIPES">67.2.5. Recettes pour éditer les fichiers de données</a></span></dt></dl></div><p>
   Chaque catalogue qui a des données initiales créées manuellement (certains
   n'en ont pas) a un fichier <code class="literal">.dat</code> correspondant qui contient
   ses données initiales dans un format éditable.
  </p></div>

### 67\.2\.1\. Format de fichier de données { id="SYSTEM-CATALOG-INITIAL-DATA-FORMAT" }

<div class="pgContent"><p>
    Chaque fichier <code class="literal">.dat</code> contient des structures de données
    Perl littérales qui sont simplement évaluées pour produire une structure
    de données en mémoire qui consiste en un tableau de références de hash, un
    par ligne de catalogue.  Un extrait de <code class="filename">pg_database.dat</code>
    légèrement modifié va vous décrire les fonctionnalités principales :
   </p><pre class="programlisting">
[

# A comment could appear here.
{ oid =&gt; '1', oid_symbol =&gt; 'Template1DbOid',
  descr =&gt; 'database\'s default template',
  datname =&gt; 'template1', encoding =&gt; 'ENCODING',
  datlocprovider =&gt; 'LOCALE_PROVIDER', datistemplate =&gt; 't',
  datallowconn =&gt; 't', dathasloginevt =&gt; 'f', datconnlimit =&gt; '-1', datfrozenxid =&gt; '0',
  datminmxid =&gt; '1', dattablespace =&gt; 'pg_default', datcollate =&gt; 'LC_COLLATE',
  datctype =&gt; 'LC_CTYPE', datlocale =&gt; 'DATLOCALE', datacl =&gt; '_null_' },

]
   </pre><p>
    Les points à noter :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      La structure générale du fichier est : crochet ouvrant, un ensemble ou
      plus d'accolades qui chacune représentent une ligne de catalogue, crochet
      fermant.  Il faut mettre une virgule après chaque accolade fermante.
     </p></li><li class="listitem"><p>
      Au sein de chaque ligne de catalogue, écrivez des paires de
      <em class="replaceable"><code>clé</code></em> <code class="literal">=&gt;</code>
      <em class="replaceable"><code>valeur</code></em> séparées par des virgules.  Les
      <em class="replaceable"><code>clé</code></em>s autorisées sont les noms des colonnes du
      catalogue, ainsi que les clés de métadonnées <code class="literal">oid</code>,
      <code class="literal">oid_symbol</code>, <code class="literal">array_type_oid</code> et
      <code class="literal">descr</code>. (L'utilisation de <code class="literal">oid</code> et
      <code class="literal">oid_symbol</code> est décrite dans <a class="xref" href="system-catalog-initial-data.html#SYSTEM-CATALOG-OID-ASSIGNMENT" title="67.2.2. Affectation d'OID">Section 67.2.2</a> ci-dessous, alors que
      <code class="literal">array_type_oid</code> est décrite dans <a class="xref" href="system-catalog-initial-data.html#SYSTEM-CATALOG-AUTO-ARRAY-TYPES" title="67.2.4. Création automatique des types de tableau">Section 67.2.4</a>. <code class="literal">descr</code>
      fournit une chaîne de texte de description pour l'objet, qui sera
      insérée dans <code class="structname">pg_description</code> ou
      <code class="structname">pg_shdescription</code> selon le cas.)
      Bien que les clés de métadonnées soient facultatives, les colonnes
      définies pour le catalogue doivent toutes être fournies, sauf pour le cas
      où le fichier <code class="literal">.h</code> du catalogue définit une valeur par
      défaut pour la colonne.
      (Dans l'exemple ci-dessus, le champ <code class="structfield">datdba</code> a
      été volontairement omis car <code class="filename">pg_database.h</code> en fournit
      une valeur appropriée par défaut.)
     </p></li><li class="listitem"><p>
      Toutes les valeurs doivent être entourées de guillemets simples.  Il faut
      échapper les guillemets simples utilisés au sein d'une valeur avec un
      antislash.  Les antislash qui doivent être utilisés comme une donnée
      peuvent être doublés, mais cela n'est pas nécessaire ; cela correspond aux
      règles Perl pour les littéraux entourés d'un guillemet simple.  Veuillez
      noter que les antislash apparaissant comme données seront traités comme
      des échappements par le scanner du <span class="quote">« <span class="quote">bootstrap</span> »</span>, d'après les mêmes règles que
      pour les échappements de chaînes de texte constantes (voir
      <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-STRINGS-ESCAPE" title="4.1.2.2. Constantes chaîne avec des échappements de style C">Section 4.1.2.2</a>) ; par exemple
      <code class="literal">\t</code> est converti en un caractère tabulation.  Si vous
      voulez un antislash dans la valeur finale, il vous faudra en écrire
      quatre : Perl en retire deux, laissant <code class="literal">\\</code> pour le
      scanner <span class="quote">« <span class="quote">bootstrap</span> »</span>.
     </p></li><li class="listitem"><p>
      Les valeurs NULL sont représentées par <code class="literal">_null_</code>.
      (Veuillez noter qu'il n'y a aucun moyen de créer une valeur qui est
      simplement cette chaîne de texte.)
     </p></li><li class="listitem"><p>
      Les commentaires sont précédés d'un <code class="literal">#</code>, et doivent être
      sur leur propre ligne.
     </p></li><li class="listitem"><p>
      Les valeurs de champs référençant des OID d'autres entrées de catalogue
      devraient être représentées par des macros plutôt que par de vrais
      nombres OID. (Dans l'exemple ci-dessus,
      <code class="structfield">dattablespace</code> contient une telle référence.)
      Cela est décrit dans <a class="xref" href="system-catalog-initial-data.html#SYSTEM-CATALOG-OID-REFERENCES" title="67.2.3. Recherche de référence d'OID">Section 67.2.3</a>
      ci-dessous.
     </p></li><li class="listitem"><p>
      Puisque les hash sont des structures de données non triées, l'ordre des
      champs et des lignes ne sont pas sémantiquement significatifs.  Cependant,
      pour maintenir un aspect cohérent, nous définissions quelques règles qui
      sont appliquées par le script de formatage
      <code class="filename">reformat_dat_file.pl</code> :

      </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: circle; "><li class="listitem"><p>
         Au sein de chaque paire d'accolades, les champs de métadonnées
         <code class="literal">oid</code>, <code class="literal">oid_symbol</code>,
         <code class="literal">array_type_oid</code>
         et <code class="literal">descr</code> (si présent) apparaissent en premier, dans
         cet ordre, puis les champs propres au catalogue apparaissent dans leur
         ordre défini.
        </p></li><li class="listitem"><p>
         Des retours à la ligne sont insérés entre les champs selon le besoin
         pour limiter la longueur de ligne à 80 caractères, si cela est
         possible.  Un retour à la ligne est également inséré entre les champs
         de métadonnées et les champs normaux.
        </p></li><li class="listitem"><p>
         Si le fichier de catalogue <code class="literal">.h</code> spécifie une valeur
         par défaut pour la colonne, et qu'une entrée de donnée a la même
         valeur, <code class="filename">reformat_dat_file.pl</code> omettra cette valeur
         du fichier de données.  Cela conserve la représentation de données
         compacte.
        </p></li><li class="listitem"><p>
         <code class="filename">reformat_dat_file.pl</code> conserve les lignes vides
         et les commentaires en l'état.
        </p></li></ul></div><p>

      Il est recommandé d'exécuter <code class="filename">reformat_dat_file.pl</code>
      avant de soumettre des patchs pour les données de catalogue.  Par
      commodité, vous pouvez simplement effectuer des changements dans
      <code class="filename">src/include/catalog/</code> et exécuter
      <code class="literal">make reformat-dat-files</code>.
     </p></li><li class="listitem"><p>
      Si vous voulez ajouter une nouvelle méthode pour diminuer la taille de
      de la représentation des données, vous devez l'implémenter dans
      <code class="filename">reformat_dat_file.pl</code> et également apprendre à
      <code class="function">Catalog::ParseData()</code> comment remettre les données
      dans leur représentation complète.
     </p></li></ul></div></div>

### 67\.2\.2\. Affectation d'OID { id="SYSTEM-CATALOG-OID-ASSIGNMENT" }

<div class="pgContent"><p>
    Il est possible de donner un OID manuellement assigné à une ligne de
    catalogue apparaissant dans les données initiales en écrivant un champ de
    métadonnées <code class="literal">oid =&gt; <em class="replaceable"><code>nnnn</code></em></code>.
    De plus, si un OID est assigné, une macro C pour cet OID peut être créée
    en écrivant un champ de métadonnée <code class="literal">oid_symbol
     =&gt; <em class="replaceable"><code>nom</code></em></code>.
   </p><p>
    Les lignes de catalogues préchargées doivent avoir des OID pré-assignés s'il
    y a des références d'OID pointant vers elles dans d'autres lignes
    pré-chargées.  Un OID pré-assigné est également nécessaire si l'OID de la
    ligne doit être référencé depuis le code C.  Si aucun de ces cas ne
    s'applique, le champ de métadonnée <code class="literal">oid</code> peut être omis,
    auquel cas le code de <span class="quote">« <span class="quote">bootstrap</span> »</span> assignera un OID automatiquement. En pratique, nous
    pré-assignons généralement des OID pour soit toutes soit aucune des lignes
    d'un catalogue donné, même si seulement une partie des lignes sont vraiment
    référencées dans d'autres catalogues.
   </p><p>
    Écrire la vraie valeur numérique d'un OID dans le code C est considéré comme
    une très mauvaise pratique ; il faut toujours utiliser une macro à la place.
    Des références directes à des OID de <code class="structname">pg_proc</code> sont
    suffisamment communes pour qu'il y ait un mécanisme spécial afin de créer
    les macros nécessaires automatiquement ; voir
    <code class="filename">src/backend/utils/Gen_fmgrtab.pl</code>.  De même
     --  mais, pour raisons historiques, fait d'une autre manière  -- 
    il y a une méthode automatique pour créer les macros pour les OID de
    <code class="structname">pg_type</code>.  Les entrées de
    <code class="literal">oid_symbol</code> ne sont donc pas forcément dans ces deux
    catalogues.  De la même manière, les macros pour les OID de catalogue
    système et index <code class="structname">pg_class</code> sont positionnés
    automatiquement.  Pour tous les autres catalogues systèmes, vous devez
    spécifier manuellement toute macro dont vous avez besoin avec les entrées
    <code class="literal">oid_symbol</code>.
   </p><p>
    Pour trouver un OID disponible pour une nouvelle ligne préchargée, exécutez
    le script <code class="filename">src/include/catalog/unused_oids</code>.  Il affiche
    l'intervalle inclusif d'OID inutilisés (par exemple, la ligne en sortie
    <code class="literal">45-900</code> signifie que les OID 45 jusqu'à 900 n'ont pas encore
    été alloués).  Pour le moment, les OID 1–9999 sont réservés pour des
    allocations manuelles ; le script <code class="filename">unused_oids</code> regarde
    simplement dans les en-têtes de catalogue et les fichiers
    <code class="filename">.dat</code> pour voir lesquels n'apparaissent pas.  Vous
    pouvez également utiliser le script <code class="filename">duplicate_oids</code> pour
    trouver des erreurs.  (<code class="filename">genbki.pl</code> va allouer des OID
    à toutes les lignes qui n'en auraient pas reçu manuellement, et va aussi
    détecter les OID dupliqués au moment de la compilation.)
   </p><p>
    Lors du choix d'OID pour l'écriture d'un patch qui n'est pas supposé être
    validé immédiatement, la bonne pratique est d'utiliser un groupe d'OID
    plus-ou-moins consécutifs en commençant par un choix aléatoire dans
    l'intervalle 8000 -- 9999. Cela minimise le risque de collisions d'OID
    avec d'autres patchs développés en parallèle. Pour garder l'intervalle
    8000 -- 9999 libre pour le développement, après qu'un patch ait été
    validé sur le dépôt git principal, ces OID doivent être renumérotés dans
    un intervalle inférieur libre. Typiquement, cela sera fait à l'approche
    de la fin de chaque cycle de développement, déplaçant tous les OID
    consommés par des patchs validés lors de ce cycle en même temps. Le script
    <code class="filename">renumber_oids.pl</code> peut être utilisé pour faire cela.
    Si un patch non validé contient des OID en conflit avec un patch récemment
    validé, <code class="filename">renumber_oids.pl</code> peut aussi être utile pour
    rétablir une telle situation.
   </p><p>
    À cause de cette convention de renumérotation des OID consommés par les
    patchs, les OID attribués à un patch ne doivent pas être considérés comme
    stables jusqu'à ce que celui-ci ait été inclus dans une version officielle.
    Nous ne changeons toutefois pas les OID assignés manuellement une fois la
    version sortie, car cela pourrait engendrer des problèmes de compatibilité.
   </p><p>
    Si <code class="filename">genbki.pl</code> a besoin d'assigner un OID à un
    enregistrement du catalogue ne pouvant donc être un OID assigné
    manuellement, il utilisera une valeur de l'intervalle 10000 -- 11999.  Le
    compteur des OID serveur est défini à 10000 au début d'une phase de
    <span class="quote">« <span class="quote">bootstrap</span> »</span>, pour que tout objet créé à la volée lors du
    traitement du <span class="quote">« <span class="quote">bootstrap</span> »</span> reçoive aussi un OID dans cet
    intervalle. (Le mécanisme habituel d'attribution des OID fait attention à
    prévenir tout conflit.).
   </p><p>
    Les objets dont l'OID est en-dessous de
    <code class="symbol">FirstUnpinnedObjectId</code> (12000) sont considérés comme
    <span class="quote">« <span class="quote">fixes</span> »</span>, les empêchant d'être supprimés.  (Il existe un petit
    nombre d'exceptions, qui sont gérées en dur par la fonction
    <code class="function">IsPinnedObject()</code>.) <span class="application">initdb</span>
    force le compteur d'OID à <code class="symbol">FirstUnpinnedObjectId</code> dès qu'il
    est prêt à créer des objets non fixes. De ce fait, les objets créés dans les
    phases ultérieures de <span class="application">initdb</span>, comme des objets
    créés lors de l'exécution du script
    <code class="filename">information_schema.sql</code>, ne seront pas fixes alors que
    tous les objets connus de <code class="filename">genbki.pl</code> le seront.
   </p><p>
    Les OID assignés durant les opérations normales de la base de données
    sont contraints entre 16384 et plus. Cela assure que l'intervalle
    10000 -- 16383 soit libre pour l'assignation automatique d'OID par
    <code class="filename">genbki.pl</code> ou durant l'<span class="quote">« <span class="quote">initdb</span> »</span>. Ces
    OID assignés automatiquement ne sont pas considérés comme stables, et
    peuvent changer d'une installation à l'autre.
   </p></div>

### 67\.2\.3\. Recherche de référence d'OID { id="SYSTEM-CATALOG-OID-REFERENCES" }

<div class="pgContent"><p>
    En principe, la référence d'une ligne de catalogue vers une autre pourrait
    être écrite juste en se servant de l'OID pré-assigné de la ligne à
    référencer dans le champ la référençant. Cependant, cela va à l'encontre
    de la politique du projet, car sujet aux erreurs, difficile à lire et
    source d'incohérence si un OID nouvellement assigné est renuméroté.
    C'est pourquoi <code class="filename">genbki.pl</code> fournit un mécanisme de
    génération de macros à utiliser à la place.
    Les règles sont les suivantes :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      L'utilisation de références symboliques est activée pour une colonne
      en particulier en attachant
      <code class="literal">BKI_LOOKUP(<em class="replaceable"><code>lookuprule</code></em>)</code>
      à la définition de la colonne, où <em class="replaceable"><code>lookuprule</code></em>
      est le nom du catalogue référencé, par exemple <code class="literal">pg_proc</code>.
      <code class="literal">BKI_LOOKUP</code> peut être attaché aux colonnes de type
      <code class="type">Oid</code>, <code class="type">regproc</code>, <code class="type">oidvector</code>,
      ou <code class="type">Oid[]</code> ; dans les deux derniers cas, cela implique
      d'effectuer une recherche pour chaque élément du tableau.
     </p></li><li class="listitem"><p>
      Dans certaines colonnes du catalogue, des entrées à zéro sont permises à
      la place d'une référence valide. Si cela est permis, écrivez
      <code class="literal">BKI_LOOKUP_OPT</code> au lieu de
      <code class="literal">BKI_LOOKUP</code>. Ainsi, vous pouvez écrire
      <code class="literal">0</code> dans une entrée. (Si la colonne est déclarée
      <code class="type">regproc</code>, vous pouvez optionnellement écrire
      <code class="literal">-</code> au lieu de <code class="literal">0</code>.) En dehors de ce
      cas spécial, toutes les entrées dans une colonne
      <code class="literal">BKI_LOOKUP</code> doivent être une référence symbolique.
      <code class="filename">genbki.pl</code> vous avertira à propos des noms non
      reconnus.
     </p></li><li class="listitem"><p>
      Il est également permis d'attacher <code class="literal">BKI_LOOKUP(encoding)</code>
      aux colonnes de type entier pour référencer les encodages de caractères,
      ce qui n'est actuellement pas représenté par des OID de catalogue, mais
      par un ensemble de valeurs connues de <code class="filename">genbki.pl</code>.
     </p></li><li class="listitem"><p>
      La plupart des types d'objets du catalogue sont référencées par leurs noms.
      Notez que ces noms doivent être strictement identiques aux entrées
      <code class="structfield">typname</code> de <code class="structname">pg_type</code>;
      vous ne pouvez pas utiliser d'alias comme <code class="literal">integer</code> à
      la place de <code class="literal">int4</code>.
     </p></li><li class="listitem"><p>
      Une fonction peut être représentée par son
      <code class="structfield">proname</code>, s'il est unique parmi les entrées
      de <code class="filename">pg_proc.dat</code> (cela fonctionne comme les entrées
      regproc).  Sinon, écrivez-les sous la forme
      <em class="replaceable"><code>proname(argtypename,argtypename,...)</code></em>, comme
      pour <code class="type">regprocedure</code>.  Les noms de type des arguments doivent être écrits
      exactement comme ils le sont dans les champs
      <code class="structfield">proargtypes</code> des entrées de
      <code class="filename">pg_proc.dat</code>.  N'insérez aucun espace.
     </p></li><li class="listitem"><p>
      Les opérateurs sont représentés par
      <em class="replaceable"><code>oprname(lefttype,righttype)</code></em>,
      en écrivant les noms de type exactement comme ils apparaissent dans les
      <code class="structfield">oprleft</code> et <code class="structfield">oprright</code>
      des entrées de
      <code class="filename">pg_operator.dat</code>.
      (Écrivez <code class="literal">0</code> pour les opérandes omises d'un opérateur
      unaire.)
     </p></li><li class="listitem"><p>
      Les noms des classes et familles d'opérateur ne sont uniques qu'au sein
      d'une méthode d'accès, elles sont donc représentées avec
      <em class="replaceable"><code>nom_methode_acces</code></em><code class="literal">/</code><em class="replaceable"><code>nom_objet</code></em>.
     </p></li><li class="listitem"><p>
      Il n'est prévu de qualification par le schéma pour aucun de ces cas ;
      tous les objets créés durant le <span class="quote">« <span class="quote">bootstrap</span> »</span> sont prévus pour être dans le
      schéma <code class="literal">pg_catalog</code>.
     </p></li></ul></div><p>
    <code class="filename">genbki.pl</code> résout toutes les références symboliques
    pendant son exécution, et inscrit de simples OID numériques dans les
    fichiers BKI émis.  Le processus client de <span class="quote">« <span class="quote">bootstrap</span> »</span> n'a donc pas besoin
    de gérer les références symboliques.
   </p><p>
    Il est recommandé de marquer les colonnes de référence OID avec
    <code class="literal">BKI_LOOKUP</code> ou <code class="literal">BKI_LOOKUP_OPT</code> même
    si le catalogue n'a pas de données initiales nécessitant une recherche.
    Ceci permet à <code class="filename">genbki.pl</code> d'enregistrer les clés
    étrangères des relations qui existent dans le catalogue système. Cette
    information est utilisée dans les tests de régression pour vérifier les
    entrées incorrectes. Voir aussi les macros
    <code class="literal">DECLARE_FOREIGN_KEY</code>,
    <code class="literal">DECLARE_FOREIGN_KEY_OPT</code>,
    <code class="literal">DECLARE_ARRAY_FOREIGN_KEY</code>, et
    <code class="literal">DECLARE_ARRAY_FOREIGN_KEY_OPT</code>, qui sont utilisées pour
    déclarer les clés étrangères des relations qui sont trop complexes pour
    <code class="literal">BKI_LOOKUP</code> (typiquement, des clés étrangères
    multi-colonnes).
   </p></div>

### 67\.2\.4\. Création automatique des types de tableau { id="SYSTEM-CATALOG-AUTO-ARRAY-TYPES" }

<div class="pgContent"><p>
    La plupart des types de données scalaires devraient avoir un type tableau
    correspondant (en fait, un type de tableau <span class="quote">« <span class="quote">varlena</span> »</span> standard,
    dont le type d'élément est un scalaire référencé par le champ
    <code class="structfield">typarray</code> de l'entrée de type scalaire de
    <code class="structname">pg_type</code>). <code class="filename">genbki.pl</code> est
    capable de générer l'entrée de <code class="structname">pg_type</code> pour le
    type de tableau automatiquement dans la plupart des cas.
   </p><p>
    Pour se servir de cette fonctionnalité, il suffit d'inscrire un champ de
    méta-données <code class="literal">array_type_oid=&gt; <em class="replaceable"><code>nnnn</code></em></code>
    dans l'entrée de type scalaire de <code class="structname">pg_type</code>,
    spécifiant l'OID à utiliser pour le type de tableau. Vous pouvez ensuite
    omettre le champ <code class="structfield">typarray</code>, puisque l'OID y sera
    automatiquement renseigné.
   </p><p>
    Le nom du type de tableau généré est le nom du type scalaire préfixé du
    tiret bas. Les autres champs du type de tableau sont remplis par les
    annotations <code class="literal">BKI_ARRAY_DEFAULT(<em class="replaceable"><code>value</code></em>)</code>
    de <code class="filename">pg_type.h</code>, ou s'il n'y en a pas, copiés du type
    scalaire. (Il y a aussi un cas particulier pour <code class="structfield">typalign</code>.)
    Ensuite, les champs <code class="structfield">typelem</code> et
    <code class="structfield">typarray</code> des deux enregistrements sont
    positionnés afin de se référencer l'un et l'autre.
   </p></div>

### 67\.2\.5\. Recettes pour éditer les fichiers de données { id="SYSTEM-CATALOG-RECIPES" }

<div class="pgContent"><p>
    Voici quelques suggestions pour les moyens les plus simples d'effectuer
    des tâches communes lors de la mise à jour de fichiers de données du
    catalogue.
   </p><p><strong>Ajouter une nouvelle colonne avec valeur par défaut à un
     catalogue : </strong>
     Ajoutez la colonne au fichier d'en-tête avec une annotation
     <code class="literal">BKI_DEFAULT(<em class="replaceable"><code>valeur</code></em>)</code>
     Le fichier de données ne doit être ajusté en ajoutant le champ dans les
     lignes existantes que quand il est nécessaire d'avoir autre chose que la
     valeur par défaut.
    </p><p><strong>Ajouter une valeur par défaut à une colonne existante qui n'en a
     pas : </strong>
     Ajoutez une annotation <code class="literal">BKI_DEFAULT</code> au fichier d'en-tête,
     puis exécutez <code class="literal">make reformat-dat-files</code> pour supprimer les
     entrées de champ qui sont maintenant redondantes.
    </p><p><strong>Ajouter une colonne, qu'elle ait une valeur par défaut ou
     non : </strong>
     Supprimez la colonne de l'en-tête, puis exécutez <code class="literal">make
      reformat-dat-files</code> pour supprimer les entrées du champ maintenant
     inutiles.
    </p><p><strong>Changer ou supprimer une valeur par défaut existante : </strong>
     Vous ne pouvez pas simplement changer le fichier d'en-tête, puisque cela
     aurait pour conséquence une mauvaise interprétation des données actuelles.
     Tout d'abord, exécutez <code class="literal">make expand-dat-files</code> pour
     réécrire les fichiers de données avec toutes les valeurs par défaut
     insérées explicitement, puis modifiez ou supprimez l'annotation
     <code class="literal">BKI_DEFAULT</code>, puis exécutez <code class="literal">make
      reformat-dat-files</code> pour supprimer à nouveau les champs superflus.
    </p><p><strong>Édition en masse ad hoc : </strong>
     <code class="filename">reformat_dat_file.pl</code> peut être modifié pour effectuer
     différents types de changements en masse.  Cherchez les commentaires de
     blocs montrant où du code unique peut être inséré.  Dans l'exemple suivant,
     nous allons consolider deux champs booléens de
     <code class="structname">pg_proc</code> en un champ de type char :

     </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
        Ajout de la nouvelle colonne, avec une valeur par défaut, à
        <code class="filename">pg_proc.h</code>:
        </p><pre class="programlisting">
+    /* see PROKIND_ categories below */
+    char        prokind BKI_DEFAULT(f);
        </pre><p>
       </p></li><li class="listitem"><p>
        Création d'un nouveau script basé sur
        <code class="filename">reformat_dat_file.pl</code> pour insérer les valeurs
        appropriées à la volée :
        </p><pre class="programlisting">
-           # At this point we have the full row in memory as a hash
-           # and can do any operations we want. As written, it only
-           # removes default values, but this script can be adapted to
-           # do one-off bulk-editing.
+           # One-off change to migrate to prokind
+           # Default has already been filled in by now, so change to other
+           # values as appropriate
+           if ($values{proisagg} eq 't')
+           {
+               $values{prokind} = 'a';
+           }
+           elsif ($values{proiswindow} eq 't')
+           {
+               $values{prokind} = 'w';
+           }
        </pre><p>
       </p></li><li class="listitem"><p>
        Lancement du nouveau script :
        </p><pre class="programlisting">
$ cd src/include/catalog
$ perl  rewrite_dat_with_prokind.pl  pg_proc.dat
        </pre><p>
        À cette étape, <code class="filename">pg_proc.dat</code> a la totalité des trois
        colonnes, <code class="structfield">prokind</code>,
        <code class="structfield">proisagg</code>
        et <code class="structfield">proiswindow</code>, bien qu'elles n'apparaîtront
        que dans les lignes où elles ont des valeurs qui ne sont pas la valeur
        par défaut.
       </p></li><li class="listitem"><p>
        Suppression de l'ancienne colonne de <code class="filename">pg_proc.h</code> :
        </p><pre class="programlisting">
-    /* is it an aggregate? */
-    bool        proisagg BKI_DEFAULT(f);
-
-    /* is it a window function? */
-    bool        proiswindow BKI_DEFAULT(f);
        </pre><p>
       </p></li><li class="listitem"><p>
        Finalement, exécution de <code class="literal">make reformat-dat-files</code>
        pour supprimer les anciennes entrées inutiles de
        <code class="filename">pg_proc.dat</code>.
       </p></li></ol></div><p>

     Pour plus d'exemples de scripts utilisés pour l'édition en masse, voir
     <code class="filename">convert_oid2name.pl</code>
     et <code class="filename">remove_pg_type_oid_symbols.pl</code> joints au message
     suivant :
     <a class="ulink" href="https://www.postgresql.org/message-id/CAJVSVGVX8gXnPm+Xa=DxR7kFYprcQ1tNcCT5D0O3ShfnM6jehA@mail.gmail.com" target="_top">https://www.postgresql.org/message-id/CAJVSVGVX8gXnPm+Xa=DxR7kFYprcQ1tNcCT5D0O3ShfnM6jehA@mail.gmail.com</a>
    </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="system-catalog-declarations.html" title="67.1. Règles de déclaration de catalogue système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 67.1. Règles de déclaration de catalogue système</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="bki.html" title="Chapitre 67. Déclaration du catalogue système et contenu initial"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/system-catalog-initial-data.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="bki-format.html" title="67.3. Format des fichiers BKI">67.3. Format des fichiers BKI <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/system-catalog-initial-data.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/bki.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
