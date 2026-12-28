---
title: "12.9. Types d'index préférés pour la recherche plein texte"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="textsearch.html">Recherche plein texte</a></span> » <span class="breadcrumb-node">Types d'index préférés pour la recherche plein texte</span><div class="supported-versions">Supported Versions: <a href="../18/textsearch-indexes.html">18</a> / <a href="../17/textsearch-indexes.html">17</a> / <strong>16</strong> / <a href="../15/textsearch-indexes.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="textsearch-debugging.html" title="12.8. Tester et déboguer la recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 12.8. Tester et déboguer la recherche plein texte</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/textsearch-indexes.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-psql.html" title="12.10. Support de psql">12.10. Support de psql <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 12\.9\. Types d'index préférés pour la recherche plein texte { id="TEXTSEARCH-INDEXES" }

<div class="pgContent"><a id="id-1.5.11.12.2" class="indexterm"></a><p>
   Il existe deux types d'index qui peuvent être utilisés pour accélérer les
   recherches plein texte :
   <a class="link" href="gin.html" title="Chapitre 70. Index GIN"><acronym class="acronym">GIN</acronym></a> et
   <a class="link" href="gist.html" title="Chapitre 68. Index GiST"><acronym class="acronym">GiST</acronym></a>.
   Notez que les index ne sont pas obligatoires pour
   la recherche plein texte, mais, dans les cas où une colonne est utilisée
   fréquemment dans une recherche, un index sera suffisamment intéressant.
  </p><p>
   Pour créer un tel index, faites l'un des deux :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">
      <a id="id-1.5.11.12.4.1.1.1.1" class="indexterm"></a>

      <code class="literal">CREATE INDEX <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>table</code></em> USING GIN(<em class="replaceable"><code>colonne</code></em>);</code>
     </span></dt><dd><p>
       Crée un index GIN (Generalized Inverted Index).
       La <em class="replaceable"><code>colonne</code></em> doit être de type
       <code class="type">tsvector</code>.
      </p></dd><dt><span class="term">
      <a id="id-1.5.11.12.4.1.2.1.1" class="indexterm"></a>

      <code class="literal">CREATE INDEX <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>table</code></em> USING GIST (<em class="replaceable"><code>colonne</code></em> [ { DEFAULT | tsvector_ops } (siglen = <em class="replaceable"><code>nombre</code></em>) ] );</code>
     </span></dt><dd><p>
       Crée un index GiST (Generalized Search Tree).
       La <em class="replaceable"><code>colonne</code></em> peut être de type
       <code class="type">tsvector</code> ou <code class="type">tsquery</code>. Le paramètre entier
       optionnel <code class="literal">siglen</code> détermine la longueur de la
       signature en octets (voir ci-dessous pour les détails).
      </p></dd></dl></div><p>
  </p><p>
   Les index GIN sont le type d'index préféré pour la recherche plein texte.
   En tant qu'index inversés, ils contiennent une entrée d'index pour chaque
   mot (lexème), avec une liste compressée des emplacements correspondants.
   Les recherches multimots peuvent trouver la première correspondance, puis
   utiliser l'index pour supprimer les lignes qui ne disposent pas des autres
   mots recherchés. Les index GIN stockent uniquement les mots (lexèmes) des
   valeurs de type <code class="type">tsvector</code>, et non pas les labels de poids. De
   ce fait, une vérification de la ligne de table est nécessaire quand une
   recherche implique les poids.
  </p><p>
   Un index GiST est <em class="firstterm">à perte</em>, signifiant que l'index
   peut produire des faux positifs, et il est nécessaire de vérifier la ligne
   de la table pour les éliminer. <span class="productname">PostgreSQL</span> le
   fait automatiquement si nécessaire. Les index GiST sont à perte, car chaque
   document est représenté dans l'index par une signature à longueur fixe. La
   longueur de la signature en octets est déterminée par la valeur du
   paramètre optionnel de type entier nommé <code class="literal">siglen</code>. La
   longueur par défaut de la signature (quand <code class="literal">siglen</code> n'est
   pas indiqué) est 124 octets, la longueur maximale est de 2024 octets. La
   signature est générée par le hachage de chaque mot en un bit aléatoire dans
   une chaîne à n bits, tous ces bits étant assemblés dans une opération OR
   qui produit une signature du document sur n bits. Quand deux hachages de
   mots sont identiques, nous avons un faux positif. Si tous les mots de la
   requête ont une correspondance (vraie ou fausse), alors la ligne de la
   table doit être récupérée pour voir si la correspondance est correcte. Des
   signatures plus longues amènent à une recherche plus précise (en parcourant
   une fraction plus réduite de l'index et un plus petit nombre de blocs dans
   la table), au prix d'un index plus gros.
  </p><p>
   Un index GiST peut être couvrant, c'est-à-dire utiliser la clause
   <code class="literal">INCLUDE</code>. Les colonnes incluses peuvent avoir des
   types de données sans aucune classe d'opérateurs GiST.
   Les attributs inclus seront stockés sans compression.
  </p><p>
   La perte implique une dégradation des performances à cause de
   récupérations inutiles d'enregistrements de la table qui s'avèrent être de
   fausses correspondances. Comme les accès aléatoires aux enregistrements de
   la table sont lents, ceci limite l'utilité des index GiST. La probabilité de
   faux positifs dépend de plusieurs facteurs, en particulier le nombre de
   mots uniques, donc l'utilisation de dictionnaires qui réduisent ce nombre
   est recommandée.
  </p><p>
   Notez que le temps de construction de l'index <acronym class="acronym">GIN</acronym> peut
   souvent être amélioré en augmentant <a class="xref" href="runtime-config-resource.html#GUC-MAINTENANCE-WORK-MEM">maintenance_work_mem</a> alors qu'un index
   <acronym class="acronym">GiST</acronym> n'est pas sensible à ce paramètre.
  </p><p>
   Le partitionnement de gros ensembles et l'utilisation intelligente des index
   GIN et GiST autorise l'implémentation de recherches très rapides avec une
   mise à jour en ligne. Le partitionnement peut se faire au niveau de la base
   en utilisant l'héritage, ou en distribuant les documents sur des serveurs
   et en récupérant les résultats de la recherche, par exemple via un accès
   <a class="link" href="ddl-foreign-data.html" title="5.12. Données distantes">Foreign Data</a>. Ce dernier est
   possible, car les fonctions de score utilisent les informations
   locales.</p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="textsearch-debugging.html" title="12.8. Tester et déboguer la recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 12.8. Tester et déboguer la recherche plein texte</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/textsearch-indexes.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-psql.html" title="12.10. Support de psql">12.10. Support de psql <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/textsearch-indexes.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/textsearch.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
