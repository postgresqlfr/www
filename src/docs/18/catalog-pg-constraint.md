---
title: "52.13. pg_constraint"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_constraint</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/catalog-pg-constraint.html">17</a> / <a href="../16/catalog-pg-constraint.html">16</a> / <a href="../15/catalog-pg-constraint.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-collation.html" title="52.12. pg_collation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.12. pg_collation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 52. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/catalog-pg-constraint.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-conversion.html" title="52.14. pg_conversion">52.14. pg_conversion <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 52\.13\. <code class="structname">pg\_constraint</code> { id="CATALOG-PG-CONSTRAINT" }

<div class="pgContent"><a id="id-1.10.4.15.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_constraint</code> stocke les contraintes
   de vérifications, les contraintes NOT NULL, les clés primaires, les
   containted d'unicité, les clés étrangères et les contraintes d'exclusion des
   tables. (Les contraintes de colonnes ne sont pas traitées de manière
   particulière. Elles sont équivalentes à certaines contraintes de tables.)
  </p><p>
   Les triggers de contraintes définies par des utilisateurs (créés avec
   <a class="link" href="sql-createtrigger.html" title="CREATE TRIGGER"> <code class="command">CREATE CONSTRAINT
   TRIGGER</code></a>) ont aussi une entrée dans cette table.
  </p><p>
   Les contraintes de vérification de domaine sont également stockées dans
   ce catalogue.
  </p><div class="table" id="id-1.10.4.15.6"><p class="title"><strong>Tableau 52.13. Colonnes de <code class="structname">pg_constraint</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_constraint" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oid</code> <code class="type">oid</code>
       </p>
       <p>
        Identifiant de ligne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la contrainte (pas nécessairement unique !)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">connamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="52.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du <span class="foreignphrase"><em class="foreignphrase">namespace</em></span> qui contient la contrainte.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">contype</code> <code class="type">char</code>
       </p>
       <p>
        <code class="literal">c</code> = contrainte de vérification,
        <code class="literal">f</code> = contrainte de clé étrangère,
        <code class="literal">n</code> = contrainte non NULL,
        <code class="literal">p</code> = contrainte de clé primaire,
        <code class="literal">u</code> = contrainte d'unicité,
        <code class="literal">t</code> = contrainte trigger,
        <code class="literal">x</code> = contrainte d'exclusion
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">condeferrable</code> <code class="type">bool</code>
       </p>
       <p>
        La contrainte peut-elle être retardée
        (<span class="foreignphrase"><em class="foreignphrase">deferable</em></span>) ?
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">condeferred</code> <code class="type">bool</code>
       </p>
       <p>
        La contrainte est-elle retardée par défaut ?
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">conenforced</code> <code class="type">bool</code>
      </p>
      <p>
       La contrainte est-elle vérifiée ?
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">convalidated</code> <code class="type">bool</code>
       </p>
       <p>
        La contrainte a-t-elle été validée ?
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="52.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Table à laquelle appartient la contrainte ; zéro si ce n'est pas
        une contrainte de table.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">contypid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="52.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Domaine auquel appartient la contrainte ; zéro si ce n'est pas
        une contrainte de domaine.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conindid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="52.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'index qui force cette contrainte (unique, clé primaire, clé
        étrangère, d'exclusion) ; sinon zéro
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conparentid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-constraint.html" title="52.13. pg_constraint"><code class="structname">pg_constraint</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        La contrainte correspondante dans la table partitionnée parent si
        c'est une contrainte dans une partition ; sinon zéro
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">confrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="52.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Si c'est une clé étrangère, la table référencée ; sinon zéro
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">confupdtype</code> <code class="type">char</code>
       </p>
       <p>
        Code de l'action de mise à jour de la clé étrangère :
        <code class="literal">a</code> = no action,
        <code class="literal">r</code> = restrict,
        <code class="literal">c</code> = cascade,
        <code class="literal">n</code> = set null,
        <code class="literal">d</code> = set default
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">confdeltype</code> <code class="type">char</code>
       </p>
       <p>
        Code de l'action de suppression de clé étrangère :
        <code class="literal">a</code> = no action,
        <code class="literal">r</code> = restrict,
        <code class="literal">c</code> = cascade,
        <code class="literal">n</code> = set null,
        <code class="literal">d</code> = set default
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">confmatchtype</code> <code class="type">char</code>
       </p>
       <p>
        Type de concordance de la clé étrangère :
        <code class="literal">f</code> = full,
        <code class="literal">p</code> = partial,
        <code class="literal">s</code> = simple
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conislocal</code> <code class="type">bool</code>
       </p>
       <p>
        Cette contrainte est définie localement dans la relation. Notez qu'une
        contrainte peut être définie localement et héritée simultanément
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">coninhcount</code> <code class="type">int2</code>
       </p>
       <p>
        Le nombre d'ancêtres d'héritage directs que cette contraite possède. Une contrainte
        avec un nombre non nul d'ancêtres ne peut être ni supprimée ni renommée.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">connoinherit</code> <code class="type">bool</code>
       </p>
       <p>
        Cette contrainte est définie localement pour la relation. C'est une
        contrainte non héritable.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">conperiod</code> <code class="type">bool</code>
      </p>
      <p>
       Cette contrainte est définie avec <code class="literal">WITHOUT OVERLAPS</code>
       (pour les clés primaires et les contraintes d'unicité) ou
       <code class="literal">PERIOD</code> (pour les clés étrangères).
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conkey</code> <code class="type">int2[]</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="52.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        S'il s'agit d'une contrainte de table (incluant les clés
        étrangères mais pas les triggers de contraintes),
        liste des colonnes contraintes
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">confkey</code> <code class="type">int2[]</code>
        (référence <a class="link" href="catalog-pg-attribute.html" title="52.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
       </p>
       <p>
        S'il s'agit d'une clé étrangère, liste des colonnes référencées
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conpfeqop</code> <code class="type">oid[]</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="52.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        S'il s'agit d'une clé étrangère, liste des opérateurs d'égalité pour
        les comparaisons clé primaire/clé étrangère
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conppeqop</code> <code class="type">oid[]</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="52.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        S'il s'agit d'une clé étrangère, liste des opérateurs d'égalité pour les
        comparaisons clé primaire/clé primaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conffeqop</code> <code class="type">oid[]</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="52.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        S'il s'agit d'une clé étrangère, liste des opérateurs d'égalité pour les
        comparaisons clé étrangère/clé étrangère
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">confdelsetcols</code> <code class="type">int2[]</code>
       (référence <a class="link" href="catalog-pg-attribute.html" title="52.7. pg_attribute"><code class="structname">pg_attribute</code></a>.<code class="structfield">attnum</code>)
      </p>
      <p>
       S'il s'agit d'une clé étrangère avec une action <code class="literal">SET
       NULL</code> ou <code class="literal">SET DEFAULT</code> pour une suppression de
       ligne, liste des colonnes qui seront mises à jour.  Si null, toutes les
       colonnes référençantes seront mises à jour.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conexclop</code> <code class="type">oid[]</code>
        (référence <a class="link" href="catalog-pg-operator.html" title="52.34. pg_operator"><code class="structname">pg_operator</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Si une contrainte d'exclusion ou une clé primaire/contrainte d'unicité
        <code class="literal">WITHOUT OVERLAPS</code>, liste les opérateurs d'exclusion
        par colonne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">conbin</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Si c'est une contrainte CHECK, représentation interne de l'expression.
        (Il est recommandé d'utiliser <code class="function">pg_get_constraintdef()</code>
        pour extraire la définition d'une contrainte CHECK.)
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Dans le cas d'une contrainte d'exclusion, <code class="structfield">conkey</code>
   est seulement utile pour les éléments contraints qui sont de simples
   références de colonnes. Dans les autres cas, un zéro apparaît dans
   <code class="structfield">conkey</code> et l'index associé doit être consulté
   pour découvrir l'expression contrainte. (du coup,
   <code class="structfield">conkey</code> a le même contenu que
   <a class="link" href="catalog-pg-index.html" title="52.26. pg_index"><code class="structname">pg_index</code></a>.<code class="structfield">indkey</code>
   pour l'index.)
  </p><div class="note"><h3 class="title">Note</h3><p>
    <code class="literal">pg_class.relchecks</code> doit accepter le même nombre de
    contraintes de vérification pour chaque relation.
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-collation.html" title="52.12. pg_collation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.12. pg_collation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 52. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/catalog-pg-constraint.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-conversion.html" title="52.14. pg_conversion">52.14. pg_conversion <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/catalog-pg-constraint.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
