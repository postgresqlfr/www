---
title: "53.18. pg_depend"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_depend</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-depend.html">18</a> / <a href="../17/catalog-pg-depend.html">17</a> / <strong>16</strong> / <a href="../15/catalog-pg-depend.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-default-acl.html" title="53.17. pg_default_acl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.17. pg_default_acl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/catalog-pg-depend.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-description.html" title="53.19. pg_description">53.19. pg_description <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 53\.18\. <code class="structname">pg\_depend</code> { id="CATALOG-PG-DEPEND" }

<div class="pgContent"><a id="id-1.10.4.20.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_depend</code> enregistre les relations de
   dépendances entre les objets de la base de données. Cette information permet
   à la commande <code class="command">DROP</code> de trouver les objets qui doivent être
   supprimés conjointement par la commande <code class="command">DROP CASCADE</code>
   ou au contraire empêchent la suppression dans le cas de
   <code class="command">DROP RESTRICT</code>.
  </p><p>
   Voir aussi <a class="link" href="catalog-pg-shdepend.html" title="53.48. pg_shdepend"><code class="structname">pg_shdepend</code></a>,
   qui remplit la même fonction pour les dépendances impliquant des
   objets partagés sur tout le cluster.
  </p><div class="table" id="id-1.10.4.20.5"><p class="title"><strong>Tableau 53.18. Colonnes de <code class="structname">pg_depend</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_depend" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">classid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du catalogue système dans lequel l'objet dépendant se trouve
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objid</code> <code class="type">oid</code>
        (référence toute colonne OID)
       </p>
       <p>
        OID de l'objet dépendant
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">objsubid</code> <code class="type">int4</code>
       </p>
       <p>
        Pour une colonne de table, ce champ indique le numéro de colonne (les
        champs <code class="structfield">objid</code> et
        <code class="structfield">classid</code> font référence à
        la table elle-même). Pour tous les autres types d'objets, cette colonne
        est à 0.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">refclassid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du catalogue système dans lequel l'objet référencé se trouve.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">refobjid</code> <code class="type">oid</code>
        (référence toute colonne OID)
       </p>
       <p>
        OID de l'objet référencé
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">refobjsubid</code> <code class="type">int4</code>
       </p>
       <p>
        Pour une colonne de table, ce champ indique le numéro de colonne (les
        champs <code class="structfield">refobjid</code> et
        <code class="structfield">refclassid</code> font référence
        à la table elle même). Pour tous les autres types d'objets, cette colonne
        est à 0.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">deptype</code> <code class="type">char</code>
       </p>
       <p>
        Code définissant la sémantique particulière de la relation de dépendance. Voir le
        texte.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Dans tous les cas, une entrée de <code class="structname">pg_depend</code> indique
   que l'objet de référence ne peut pas être supprimé sans supprimer aussi l'objet
   dépendant. Néanmoins, il y a des nuances, identifiées par
   <code class="structfield">deptype</code> :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">DEPENDENCY_NORMAL</code> (<code class="literal">n</code>)</span></dt><dd><p>
       Une relation normale entre des objets créés séparément. L'objet dépendant
       peut être supprimé sans affecter l'objet référencé. Ce dernier ne
       peut être supprimé qu'en précisant l'option <code class="literal">CASCADE</code>,
       auquel cas l'objet dépendant est supprimé lui-aussi. Exemple : une
       colonne de table a une dépendance normale avec ses types de données.
      </p></dd><dt><span class="term"><code class="symbol">DEPENDENCY_AUTO</code> (<code class="literal">a</code>)</span></dt><dd><p>
       L'objet dépendant peut être supprimé séparément de l'objet référencé,
       mais il l'est automatiquement avec la suppression de ce dernier,
       quel que soit le mode <code class="literal">RESTRICT</code> ou <code class="literal">CASCADE</code>.
       Exemple : une contrainte nommée sur une table est auto-dépendante
       de la table, elle est automatiquement supprimée avec celle-ci.
      </p></dd><dt><span class="term"><code class="symbol">DEPENDENCY_INTERNAL</code> (<code class="literal">i</code>)</span></dt><dd><p>
       L'objet dépendant est créé conjointement à l'objet référencé et fait
       partie intégrante de son implantation interne. Un
       <code class="command">DROP</code> direct de l'objet dépendant est interdit
       (l'utilisateur est averti qu'il peut effectuer un
       <code class="command">DROP</code> de l'objet référencé à la place). La
       suppression de l'objet référencé résultera en une suppression
       automatique de l'objet dépendant que <code class="command">CASCADE</code> soit
       précisé ou non. Si l'objet dépendant doit être supprimé à cause de la
       dépendance en un autre objet en cours de suppression, la suppression
       est convertie en une suppression de l'objet référencé, pour que les
       dépendances <code class="literal">NORMAL</code> et <code class="literal">AUTO</code> de
       l'objet
       dépendant se comportent comme s'ils s'agissaient de dépendances de
       l'objet référencé. Par exemple, la règle <code class="literal">ON SELECT</code>
       d'une vue est rendue en interne dépendante de la vue, empêchant sa
       suppression tant que la vue existe. Les dépendances de la règle (comme
       les tables auxquelles elle fait référence) agissent comme si elles
       dépendaient de la vue.
      </p></dd><dt><span class="term"><code class="symbol">DEPENDENCY_PARTITION_PRI</code> (<code class="literal">P</code>)<br /></span><span class="term"><code class="symbol">DEPENDENCY_PARTITION_SEC</code> (<code class="literal">S</code>)</span></dt><dd><p>
       L'objet dépendant a été créé lors de la création de l'objet référencé,
       mais il s'agit vraiment d'un détail d'implémentation interne.
       Néanmoins, contrairement à <code class="literal">INTERNAL</code>, il existe plus
       d'un objet référencé. L'objet dépendant ne doit pas être supprimé sauf
       si au moins un des objets référencés est supprimé ; si c'est le
       cas, l'objet dépendant doit être supprimé que
       <code class="literal">CASCADE</code> soit indiqué ou pas. De plus, contrairement
       à <code class="literal">INTERNAL</code>, une suppression de certains autres
       objets dont l'objet dépendant dépend ne résulte pas en une suppression
       automatique d'objet référencé par une patition. De ce fait, si la
       suppression ne cascade pas vers au moins un de ces objets via un autre
       chemin, elle sera refusée. (Dans la plupart des cas, l'objet dépendant
       partage toutes ses dépendances non-partitions avec au moins un objet
       référencé par partition, donc cette restriction ne résulte pas dans le
       blocage de suppression en cascade). Les dépendances de partitions
       primaire et secondaire se comportent de façon identique sauf que la
       dépendance primaire est préféré pour une utilisation dans les messages
       d'erreur. De ce fait, un objet dépendant d'une partition devrait avoir
       une dépendance de partition primaire et une ou plusieurs dépendances de
       partition secondaires. Notez que les dépendances de partition sont
       faites en plus, et non pas à la place, de toute dépendant que l'objet
       aurait normalement. Ceci simplifie les opérations
       <code class="command">ATTACH/DETACH PARTITION</code> : les dépendances
       partitions ont seulement besoin d'être ajoutées ou supprimées. Par
       exemple, une partition d'un index est rendue dépendante de la partition
       de la table et de l'index partitionné, pour qu'elle disparaisse si l'un
       des deux est supprimé, mais pas autrement. La dépendance sur l'index
       parent est primaire, pour que si l'utilisateur essaie de supprimer
       l'index partitionné, le message d'erreur suggèrera la suppression de
       l'index parent à la place (et non pas de la table).
      </p></dd><dt><span class="term"><code class="symbol">DEPENDENCY_EXTENSION</code> (<code class="literal">e</code>)</span></dt><dd><p>
       L'objet dépendant est un membre de l'<em class="firstterm">extension</em>
       qui est l'objet référencé (voir
       <a class="link" href="catalog-pg-extension.html" title="53.22. pg_extension"><code class="structname">pg_extension</code></a>).
       L'objet dépendant peut être supprimé seulement via l'instruction
       <a class="link" href="sql-dropextension.html" title="DROP EXTENSION"><code class="command">DROP EXTENSION</code></a>
       sur l'objet référence.
       Fonctionnellement, ce type de dépendance agit de la même façon
       qu'une dépendance <code class="literal">INTERNAL</code> mais il est séparé pour des raisons de
       clarté et pour simplifier <span class="application">pg_dump</span>.
      </p></dd><dt><span class="term"><code class="symbol">DEPENDENCY_AUTO_EXTENSION</code> (<code class="literal">x</code>)</span></dt><dd><p>
       L'objet dépendant n'est pas un membre de l'extension qui est l'objet
       référencé (et donc ne doit pas être ignoré par
       <span class="application">pg_dump</span>), mais il ne peut fonctionner sans
       l'extension et doit être supprimé automatiquement si l'extension l'est.
       L'objet dépendant peut aussi être supprimé tout seul.
       Fonctionnellement, ce type de dépendance agit de la même façon que la
       dépendance <code class="literal">AUTO</code>, mais il est séparé pour des raisons
       de clareté et pour simplifier <span class="application">pg_dump</span>.
      </p></dd></dl></div><p>

   D'autres types de dépendance peuvent apparaître dans le futur.
  </p><p>
   Notez qu'il est bien possible que les deux objets soient liés par plus d'un
   enregistrement dans <code class="structname">pg_depend</code>. Par exemple, un
   index fils partitionné pourrait avoir à la fois une dépendance de type
   partition sur la table partitionnée associée et une dépendance automatique
   de chaque colonne de la table qu'il indexe. Ce type de situation exprime
   l'union de plusieurs sémantiques de dépendances. Un objet dépendant peut
   être supprimé sans <code class="literal">CASCADE</code> si toutes ses dépendances
   satisfont la condition de suppression automatique. Dans le cas contraire,
   toutes les restrictions de dépendance sur les objets à supprimer ensemble
   doivent être satisfaites.
  </p><p>
   La plupart des objets créés lors de l'exécution
   d'<span class="application">initdb</span> sont considérés <span class="quote">« <span class="quote">fixés</span> »</span>, ce
   qui signifie que le système lui-même dépend de ces objets.  De ce fait, il
   n'est pas autorisé de les supprimer. De plus, sachant que ces objets fixés ne
   seront pas supprimés, le mécanisme de dépendance ne s'occupe pas de créer les
   entrées dans <code class="structname">pg_depend</code> montrant les dépendances
   entre eux. De ce fait, par exemple, une colonne d'une table de type
   <code class="type">numeric</code> a une dépendance de type <code class="literal">NORMAL</code> sur
   le type de données <code class="type">numeric</code>, mais cette dépendance n'apparaît pas
   dans <code class="structname">pg_depend</code>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-default-acl.html" title="53.17. pg_default_acl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 53.17. pg_default_acl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 53. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/catalog-pg-depend.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-description.html" title="53.19. pg_description">53.19. pg_description <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/catalog-pg-depend.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
