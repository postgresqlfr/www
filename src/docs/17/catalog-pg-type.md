---
title: "51.64. pg_type"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_type</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-type.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-type.html">16</a> / <a href="../15/catalog-pg-type.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="catalog-pg-ts-template.html" title="51.63. pg_ts_template"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 51.63. pg_ts_template</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 51. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/catalog-pg-type.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-user-mapping.html" title="51.65. pg_user_mapping">51.65. pg_user_mapping <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 51\.64\. <code class="structname">pg\_type</code> { id="CATALOG-PG-TYPE" }

<div class="pgContent"><a id="id-1.10.4.66.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_type</code> stocke les informations
   concernant les types de données. Les types basiques et d'énumération
   (types scalaires) sont créés avec la commande <a class="link" href="sql-createtype.html" title="CREATE TYPE"><code class="command">CREATE TYPE</code></a> et les
   domaines avec <a class="link" href="sql-createdomain.html" title="CREATE DOMAIN"><code class="command">CREATE
   DOMAIN</code></a>. Un type composite est créé automatiquement pour
   chaque table de la base pour représenter la structure des lignes de la
   table. Il est aussi possible de créer des types composites avec
   <code class="command">CREATE TYPE AS</code>.
  </p><div class="table" id="id-1.10.4.66.4"><p class="title"><strong>Tableau 51.64. Colonnes de <code class="structname">pg_type</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_type" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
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
        <code class="structfield">typname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du type
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typnamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="51.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du <span class="foreignphrase"><em class="foreignphrase">namespace</em></span> qui contient le type
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire du type
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typlen</code> <code class="type">int2</code>
       </p>
       <p>
        Pour les types de taille fixe, <code class="structfield">typlen</code> est le
        nombre d'octets de la représentation interne du type. Mais pour les types
        de longueur variable, <code class="structfield">typlen</code> est négatif.
        -1 indique un type <span class="quote">« <span class="quote">varlena</span> »</span>  (qui a un attribut de longueur),
        -2 indique une chaîne C terminée par le caractère NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typbyval</code> <code class="type">bool</code>
       </p>
       <p>
        <code class="structfield">typbyval</code> détermine si les routines internes
        passent une valeur de ce type par valeur ou par référence.
        <code class="structfield">typbyval</code> doit être faux si
        <code class="structfield">typlen</code> ne vaut pas 1, 2 ou 4 (ou 8 sur les
        machines dont le mot-machine est de 8 octets). Les types de longueur
        variable sont toujours passés par référence.
        <code class="structfield">typbyval</code> peut être faux même si la longueur
        permet un passage par valeur.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typtype</code> <code class="type">char</code>
       </p>
       <p>
        <code class="structfield">typtype</code> vaut <code class="literal">b</code> pour un
        type de base, <code class="literal">c</code> pour un type composite
        (le type d'une ligne de table, par exemple),
        <code class="literal">d</code> pour un domaine,
        <code class="literal">e</code> pour un enum,
        <code class="literal">p</code> pour un pseudo-type,
        <code class="literal">r</code> pour un type range ou
        <code class="literal">m</code> pour un type multirange.
        Voir aussi <code class="structfield">typrelid</code> et
        <code class="structfield">typbasetype</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typcategory</code> <code class="type">char</code>
       </p>
       <p>
        <code class="structfield">typcategory</code> est une classification arbitraire
        de types de données qui est utilisée par l'analyseur pour déterminer
        la conversion implicite devant être <span class="quote">« <span class="quote">préférée</span> »</span>. Voir
        <a class="xref" href="catalog-pg-type.html#CATALOG-TYPCATEGORY-TABLE" title="Tableau 51.65. Codes typcategory">Tableau 51.65</a>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typispreferred</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si ce type est une cible de conversion préférée dans sa
        <code class="structfield">typcategory</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typisdefined</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si le type est défini et faux s'il ne s'agit que d'un conteneur
        pour un type qui n'est pas encore défini. Lorsque
        <code class="structfield">typisdefined</code> est faux, rien, à part le nom du
        type, le <span class="foreignphrase"><em class="foreignphrase">namespace</em></span> et l'OID, n'est fiable.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typdelim</code> <code class="type">char</code>
       </p>
       <p>
        Caractère qui sépare deux valeurs de ce type lorsque le programme
        lit les valeurs d'un tableau en entrée. Le délimiteur est
        associé au type d'élément du tableau, pas au type tableau.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typrelid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        S'il s'agit d'un type composite (voir
        <code class="structfield">typtype</code>), alors cette colonne pointe vers la
        ligne de <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a> qui définit la table
        correspondante. Pour un type composite sans table, l'entrée dans
        <a class="link" href="catalog-pg-class.html" title="51.11. pg_class"><code class="structname">pg_class</code></a> ne représente pas vraiment une table,
        mais elle est néanmoins nécessaire pour trouver les lignes de
        <a class="link" href="catalog-pg-attribute.html" title="51.7. pg_attribute"><code class="structname">pg_attribute</code></a> liées au type. 0 pour les types
        autres que composites.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">typsubscript</code> <code class="type">regproc</code>
       (référence <a class="link" href="catalog-pg-proc.html" title="51.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
      </p>
      <p>
       OID de la fonction du gestionnaire des indices, ou zéro si ce type ne
       supporte pas les indices. Les types qui sont des vrais types tableau
       ont <code class="structfield">typsubscript</code> =
       <code class="function">array_subscript_handler</code>, mais les autres types
       pourraient avoir d'autres fonctions de gestion pour implémenter le
       comportement spécialisé d'indices.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typelem</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="51.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Si <code class="structfield">typelem</code> est différent de zéro, alors il
        identifie une autre ligne de <code class="structname">pg_type</code>,
        définissant le type renvoyé par indice. Ceci devrait valoir zéro si
        <code class="structfield">typsubscript</code> vaut zéro. Néanmoins, il peut
        valoir zéro quand <code class="structfield">typsubscript</code> ne vaut pas
        zéro, si le gestionnaire n'a pas besoin de
        <code class="structfield">typelem</code> pur déterminer le type de résultat
        avec indice. Notez qu'une dépendance
        <code class="structfield">typelem</code> est considéré impliqué un contenu
        physique du type élément dans ce type ; donc les modifications DDL
        sur le type élément pourrait être restreint par la présence de ce
        type.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typarray</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="51.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Si <code class="structfield">typarray</code> est différent de zéro, alors il
        identifie une autre ligne dans <code class="structname">pg_type</code>, qui est
        le type tableau <span class="quote">« <span class="quote">true</span> »</span> disposant de ce type en élément.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typinput</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="51.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction de conversion en entrée (format texte)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typoutput</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="51.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction de conversion en sortie (format texte)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typreceive</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="51.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction de conversion en entrée (format binaire),
        ou zéro s'il n'y en a pas
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typsend</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="51.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction de conversion en sortie (format binaire),
        ou zéro s'il n'y en a pas
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typmodin</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="51.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction en entrée de modification du type ou zéro si le type ne
        supporte pas les modificateurs
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typmodout</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="51.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction en sortie de modification du type ou zéro pour utiliser le
        format standard
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typanalyze</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="51.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction <a class="xref" href="sql-analyze.html" title="ANALYZE"><span class="refentrytitle" id="SQL-ANALYZE-TITLE">ANALYZE</span></a> personnalisée ou zéro pour
        utiliser la fonction standard
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typalign</code> <code class="type">char</code>
       </p>
       <p>
        <code class="structfield">typalign</code> est l'alignement requis pour stocker
        une valeur de ce type. Cela s'applique au stockage sur disque ainsi
        qu'à la plupart des représentations de cette valeur dans
        <span class="productname">PostgreSQL</span>.
        Lorsque des valeurs multiples sont stockées consécutivement, comme dans
        la représentation d'une ligne complète sur disque, un remplissage est
        inséré avant la donnée de ce type pour qu'elle commence à l'alignement
        indiqué. La référence de l'alignement est le début de la première donnée
        de la séquence. Les valeurs possibles sont :
        </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p><code class="literal">c</code> = alignement <code class="type">char</code>,
           aucun alignement n'est nécessaire ;</p></li><li class="listitem"><p><code class="literal">s</code> = alignement <code class="type">short</code> (deux octets sur la
           plupart des machines) ;</p></li><li class="listitem"><p><code class="literal">i</code> = alignement <code class="type">int</code> (quatre octets sur la
           plupart des machines) ;</p></li><li class="listitem"><p><code class="literal">d</code> = alignement <code class="type">double</code> (huit octets sur
           la plupart des machines, mais pas sur toutes).</p></li></ul></div><p>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typstorage</code> <code class="type">char</code>
       </p>
       <p>
        <code class="structfield">typstorage</code> indique, pour les types varlena
        (ceux pour lesquels <code class="structfield">typlen</code> = -1), si le type
        accepte le TOASTage et la stratégie par défaut à utiliser pour les
        attributs de ce type. Les valeurs possibles sont :
        </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p><code class="literal">p</code>
           (<span class="foreignphrase"><em class="foreignphrase">plain</em></span>) : la valeur doit être
           stockée normalement (les types scalaires utilisent toujours cette
           valeur) ;</p></li><li class="listitem"><p>
           <code class="literal">e</code> (<span class="foreignphrase"><em class="foreignphrase">external</em></span> :
           la valeur peut être stockée dans une relation
           <span class="quote">« <span class="quote">secondaire</span> »</span> <span class="quote">« <span class="quote">TOAST</span> »</span> (si la relation en a
           une, voir <code class="literal">pg_class.reltoastrelid</code>) ;
          </p></li><li class="listitem"><p><code class="literal">m</code>
           (<span class="foreignphrase"><em class="foreignphrase">main</em></span>) : la valeur peut être
           stockée compressée sur place ;</p></li><li class="listitem"><p><code class="literal">x</code>
           (<span class="foreignphrase"><em class="foreignphrase">extended</em></span>) : la valeur peut être
           stockée compressée sur place ou stockée dans une relation
           <span class="quote">« <span class="quote">secondaire</span> »</span>.</p></li></ul></div><p>
        <code class="literal">x</code> est le choix habituel pour les types de données
        utilisant les TOAST.
        Les colonnes <code class="literal">m</code> peuvent aussi être déplacées dans
        une table de stockage secondaire, mais seulement en dernier recours
        (les colonnes <code class="literal">e</code> et <code class="literal">x</code> sont
        déplacées les premières).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typnotnull</code> <code class="type">bool</code>
       </p>
       <p>
        Représente une contrainte non NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typbasetype</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="51.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        S'il s'agit d'un domaine (voir <code class="structfield">typtype</code>),
        alors <code class="structfield">typbasetype</code> identifie le type sur
        lequel celui-ci est fondé. 0 s'il ne s'agit pas d'un domaine.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typtypmod</code> <code class="type">int4</code>
       </p>
       <p>
        Les domaines utilisent ce champ pour
        enregistrer le <code class="literal">typmod</code> à appliquer à leur type de base (-1 si
        le type de base n'utilise pas de <code class="literal">typmod</code>). -1 si ce type
        n'est pas un domaine.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typndims</code> <code class="type">int4</code>
       </p>
       <p>
        Le nombre de dimensions de
        tableau pour un domaine sur un tableau (c'est-à-dire dont
        <code class="structfield">typbasetype</code> est un type tableau). 0 pour les
        types autres que les domaines sur des types tableaux.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typcollation</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-collation.html" title="51.12. pg_collation"><code class="structname">pg_collation</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        <code class="structfield">typcollation</code> spécifie le collationnement
        du type. Si le type ne supporte pas les collationnemens, cette
        colonne vaut zéro. Un type de base qui supporte les collationnements
        aura une valeur différente de zéro, habituellement
        <code class="symbol">DEFAULT_COLLATION_OID</code> ici. Un domaine sur
        un type collationnable peut avoir un OID de collationnement différent de celui du
        type de base
        si ce dernier a été précisé pour le domaine.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typdefaultbin</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Si <code class="structfield">typdefaultbin</code> n'est pas NULL, ce champ est la
        représentation <code class="function">nodeToString()</code> d'une expression par
        défaut pour le type. Ceci n'est utilisé que pour les domaines.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typdefault</code> <code class="type">text</code>
       </p>
       <p>
        NULL si le type n'a pas de valeur par
        défaut associée. Si <code class="structfield">typdefaultbin</code> est non NULL,
        ce champ doit contenir une version lisible de
        l'expression par défaut représentée par <code class="structfield">typdefaultbin</code>.
        Si <code class="structfield">typdefaultbin</code> est NULL et si
        ce champ ne l'est pas, alors il stocke la représentation externe de la valeur par
        défaut du type, qui peut être passée à la fonction de conversion en
        entrée du type pour produire une constante.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">typacl</code> <code class="type">aclitem[]</code>
       </p>
       <p>
        Droits d'accès ; voir <a class="xref" href="ddl-priv.html" title="5.8. Droits">Section 5.8</a>
        pour les détails
       </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="note"><h3 class="title">Note</h3><p>
    Pour les types de données à largeur fixe utilisés dans les tables
    systèmes, il est critique que la taille et l'alignement définis dans
    <code class="structname">pg_type</code> soient en accord avec la façon dont le
    compilateur placera la colonne dans une structure représentant une ligne
    de la table.
   </p></div><p>
   <a class="xref" href="catalog-pg-type.html#CATALOG-TYPCATEGORY-TABLE" title="Tableau 51.65. Codes typcategory">Tableau 51.65</a> liste les valeurs de
   <code class="structfield">typcategory</code> définies par le système. Tout ajout
   futur à la liste sera aussi une lettre ASCII majuscule. Tous les autres
   caractères ASCII sont réservés pour les catégories définies par l'utilisateur.
  </p><div class="table" id="CATALOG-TYPCATEGORY-TABLE"><p class="title"><strong>Tableau 51.65. Codes <code class="structfield">typcategory</code></strong></p><div class="table-contents"><table class="table" summary="Codes typcategory" border="1"><colgroup><col /><col /></colgroup><thead><tr><th>Code</th><th>Catégorie</th></tr></thead><tbody><tr><td><code class="literal">A</code></td><td>Types tableaux</td></tr><tr><td><code class="literal">B</code></td><td>Types booléens</td></tr><tr><td><code class="literal">C</code></td><td>Types composites</td></tr><tr><td><code class="literal">D</code></td><td>Types date/time</td></tr><tr><td><code class="literal">E</code></td><td>Types enum</td></tr><tr><td><code class="literal">G</code></td><td>Types géometriques</td></tr><tr><td><code class="literal">I</code></td><td>Types adresses réseau</td></tr><tr><td><code class="literal">N</code></td><td>Types numériques</td></tr><tr><td><code class="literal">P</code></td><td>Pseudo-types</td></tr><tr><td><code class="literal">S</code></td><td>Types chaînes</td></tr><tr><td><code class="literal">R</code></td><td>Types range</td></tr><tr><td><code class="literal">T</code></td><td>Types 'Timespan' (étendue de temps, intervalle)</td></tr><tr><td><code class="literal">U</code></td><td>Types définis par l'utilisateur</td></tr><tr><td><code class="literal">V</code></td><td>Types Bit-string</td></tr><tr><td><code class="literal">X</code></td><td>Type <code class="type">unknown</code></td></tr><tr><td><code class="literal">Z</code></td><td>Types à usage interne</td></tr></tbody></table></div></div><br class="table-break" /><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="catalog-pg-ts-template.html" title="51.63. pg_ts_template"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 51.63. pg_ts_template</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="catalogs.html" title="Chapitre 51. Catalogues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/catalog-pg-type.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalog-pg-user-mapping.html" title="51.65. pg_user_mapping">51.65. pg_user_mapping <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/catalog-pg-type.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/catalogs.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
