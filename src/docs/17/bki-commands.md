---
title: "67.4. Commandes BKI"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="bki.html">Déclaration du catalogue système et contenu initial</a></span> » <span class="breadcrumb-node">Commandes <acronym class="acronym">BKI</acronym></span><div class="supported-versions">Supported Versions: <a href="../18/bki-commands.html">18</a> / <strong>17</strong> / <a href="../16/bki-commands.html">16</a> / <a href="../15/bki-commands.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="bki-format.html" title="67.3. Format des fichiers BKI"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 67.3. Format des fichiers BKI</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="bki.html" title="Chapitre 67. Déclaration du catalogue système et contenu initial"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/bki-commands.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="bki-structure.html" title="67.5. Structure du fichier BKI de « bootstrap »">67.5. Structure du fichier BKI de « bootstrap » <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 67\.4\. Commandes <acronym class="acronym">BKI</acronym> { id="BKI-COMMANDS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="literal">create</code>
     <em class="replaceable"><code>tablename</code></em>
     <em class="replaceable"><code>tableoid</code></em>
     [<span class="optional"><code class="literal">bootstrap</code></span>]
     [<span class="optional"><code class="literal">shared_relation</code></span>]
     [<span class="optional"><code class="literal">rowtype_oid</code> <em class="replaceable"><code>oid</code></em></span>]
     (<em class="replaceable"><code>name1</code></em> =
     <em class="replaceable"><code>type1</code></em>
     [<span class="optional">FORCE NOT NULL | FORCE NULL </span>] [<span class="optional">,
      <em class="replaceable"><code>name2</code></em> =
      <em class="replaceable"><code>type2</code></em>
      [<span class="optional">FORCE NOT NULL | FORCE NULL </span>],
      ...</span>])
    </span></dt><dd><p>
      Crée une table nommée <em class="replaceable"><code>nomtable</code></em>,
      possédant l'OID
      <em class="replaceable"><code>tableoid</code></em> et composée des colonnes
      données entre parenthèses.
     </p><p>
      Les types de colonnes suivants sont supportés directement par
      <code class="filename">bootstrap.c</code>: <code class="type">bool</code>,
      <code class="type">bytea</code>, <code class="type">char</code> (1 byte),
      <code class="type">name</code>, <code class="type">int2</code>,
      <code class="type">int4</code>, <code class="type">regproc</code>, <code class="type">regclass</code>,
      <code class="type">regtype</code>, <code class="type">text</code>,
      <code class="type">oid</code>, <code class="type">tid</code>, <code class="type">xid</code>,
      <code class="type">cid</code>, <code class="type">int2vector</code>, <code class="type">oidvector</code>,
      <code class="type">_int4</code> (array), <code class="type">_text</code> (array),
      <code class="type">_oid</code> (array), <code class="type">_char</code> (array),
      <code class="type">_aclitem</code> (array). Bien qu'il soit possible de créer des
      tables contenant des colonnes d'autres types, cela ne peut pas être
      réalisé avant que <code class="structname">pg_type</code> ne soit créé et
      rempli avec les entrées
      appropriées. (Ce qui signifie en fait que seuls ces types de colonnes
      peuvent être utilisés dans les tables utilisant le
      <span class="quote">« <span class="quote">bootstrap</span> »</span> mais que les catalogues ne l'utilisant pas
      peuvent contenir tout type interne.)
     </p><p>
      Quand <code class="literal">bootstrap</code> est précisé, la table est
      uniquement construite sur disque ; rien n'est entré dans
      <code class="structname">pg_class</code>, <code class="structname">pg_attribute</code>,
      etc, pour cette table. Du coup, la table n'est pas accessible par les
      opérations SQL standard tant que ces entrées ne sont pas
      réalisées en dur (à l'aide de commandes <code class="literal">insert</code>).
      Cette option est utilisée pour créer <code class="structname">pg_class</code>, etc.
     </p><p>
      La table est créée partagée si <code class="literal">shared_relation</code> est
      indiqué. L'OID du type de ligne
      de la table (OID de <code class="structname">pg_type</code>) peut en option
      être indiquée via la clause <code class="literal">rowtype_oid</code> ; dans
      le cas contraire, un OID est automatiquement généré pour lui. (La clause
      <code class="literal">rowtype_oid</code> est inutile si
      <code class="literal">bootstrap</code> est spécifié, mais il peut néanmoins être
      fourni pour documentation.)
     </p></dd><dt><span class="term">
     <code class="literal">open</code> <em class="replaceable"><code>nomtable</code></em>
    </span></dt><dd><p>
      Ouvre la table nommée
      <em class="replaceable"><code>nomtable</code></em>
      pour l'ajout de données. Toute table alors ouverte est fermée.
     </p></dd><dt><span class="term">
     <code class="literal">close</code> <em class="replaceable"><code>nomtable</code></em>
    </span></dt><dd><p>
      Ferme la table ouverte. Le nom de la
      table peut être indiqué pour vérification mais ce n'est pas nécessaire.
     </p></dd><dt><span class="term">
     <code class="literal">insert</code> <code class="literal">(</code> [<span class="optional"><em class="replaceable"><code>valeur_oid</code></em></span>] <em class="replaceable"><code>valeur1</code></em> <em class="replaceable"><code>valeur2</code></em> ... <code class="literal">)</code>
    </span></dt><dd><p>
      Insère une nouvelle ligne dans la table ouverte en utilisant
      <em class="replaceable"><code>valeur1</code></em>,
      <em class="replaceable"><code>valeur2</code></em>, etc., comme valeurs de
      colonnes.
     </p><p>
      La valeur NULL peut être indiquée en utilisant le mot clé spécial
      <code class="literal">_null_</code>. Les valeurs qui ne ressemblent pas à des
      identifiants ou à des chaînes de nombres doivent être placées entre
      guillemets simples. (Pour inclure un guillemet simple dans une valeur,
      écrivez la deux fois. Les caractères d'échappement de chaîne
      (les antislash) sont aussi autorisés dans une chaîne.)
     </p></dd><dt><span class="term">
     <code class="literal">declare</code> [<span class="optional"><code class="literal">unique</code></span>]
     <code class="literal">index</code> <em class="replaceable"><code>nomindex</code></em>
     <em class="replaceable"><code>oidindex</code></em>
     <code class="literal">on</code> <em class="replaceable"><code>nomtable</code></em>
     <code class="literal">using</code> <em class="replaceable"><code>nomam</code></em>
     <code class="literal">(</code> <em class="replaceable"><code>classeop1</code></em>
     <em class="replaceable"><code>nom1</code></em>
     [<span class="optional">, ...</span>] <code class="literal">)</code>
    </span></dt><dd><p>
      Crée un index nommé
      <em class="replaceable"><code>nomindex</code></em>, d'OID
      <em class="replaceable"><code>indexoid</code></em>, sur la table nommée
      <em class="replaceable"><code>nomtable</code></em> en utilisant la
      méthode d'accès nommée <em class="replaceable"><code>nomam</code></em>.
      Les champs à indexer sont appelés
      <em class="replaceable"><code>nom1</code></em>,
      <em class="replaceable"><code>nom2</code></em> etc., et les classes d'opérateurs à
      utiliser sont respectivement
      <em class="replaceable"><code>classeop1</code></em>,
      <em class="replaceable"><code>classeop2</code></em> etc.
      Le fichier index est créé et les entrées appropriées du catalogue sont
      ajoutées pour lui, mais le contenu de l'index n'est pas initialisé par
      cette commande.
     </p></dd><dt><span class="term">
     <code class="literal">declare toast</code>
     <em class="replaceable"><code>toasttableoid</code></em>
     <em class="replaceable"><code>toastindexoid</code></em>
     <code class="literal">on</code> <em class="replaceable"><code>nomtable</code></em>
    </span></dt><dd><p>
      Crée une table TOAST pour la table nommée
      <em class="replaceable"><code>nomtable</code></em>.
      La table TOAST se voit affecter l'OID
      <em class="replaceable"><code>toasttableoid</code></em>
      et son index l'OID
      <em class="replaceable"><code>toastindexoid</code></em>.
      Comme avec <code class="literal">declare index</code>, le remplissage de l'index
      est reporté.
     </p></dd><dt><span class="term"><code class="literal">build indices</code></span></dt><dd><p>
      Remplit les index précédemment déclarés.
     </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="bki-format.html" title="67.3. Format des fichiers BKI"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 67.3. Format des fichiers BKI</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="bki.html" title="Chapitre 67. Déclaration du catalogue système et contenu initial"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/bki-commands.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="bki-structure.html" title="67.5. Structure du fichier BKI de « bootstrap »">67.5. Structure du fichier BKI de « bootstrap » <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/bki-commands.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/bki.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
