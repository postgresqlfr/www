---
title: "37.17. columns"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node"><code class="literal">columns</code></span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-columns.html">18</a> / <a href="../17/infoschema-columns.html">17</a> / <strong>16</strong> / <a href="../15/infoschema-columns.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="infoschema-column-udt-usage.html" title="37.16. column_udt_usage"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 37.16. column_udt_usage</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="information-schema.html" title="Chapitre 37. Schéma d&#x27;information"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/infoschema-columns.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="infoschema-constraint-column-usage.html" title="37.18. constraint_column_usage">37.18. constraint_column_usage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 37\.17\. <code class="literal">columns</code> { id="INFOSCHEMA-COLUMNS" }

<div class="pgContent"><p>
   La vue <code class="literal">columns</code> contient des informations sur toutes les
   colonnes de table (et colonnes de vue) de la base. Les colonnes
   système (<code class="literal">ctid</code>, etc.) ne sont pas incluses. Seules les colonnes
   auxquelles l'utilisateur a accès (par propriété ou par
   privilèges) sont affichées.
  </p><div class="table" id="id-1.7.6.21.3"><p class="title"><strong>Tableau 37.15. Colonnes de <code class="structname">columns</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de columns" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type de la colonne
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données contenant la table (toujours la base de
        données courante)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">table_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la table
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">column_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la colonne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">ordinal_position</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Position de la colonne dans la table (la numérotation commençant à
        1)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">column_default</code> <code class="type">character_data</code>
       </p>
       <p>
        Expression par défaut de la colonne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_nullable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si la colonne est
        <span class="foreignphrase"><em class="foreignphrase">NULLable</em></span> (elle admet une absence de
        valeur),
        <code class="literal">NO</code> dans le cas contraire. La contrainte NOT NULL n'est
        pas la seule façon de définir qu'une colonne n'est pas
        <span class="foreignphrase"><em class="foreignphrase">NULLable</em></span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">data_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Le type de données de la colonne, s'il s'agit d'un type interne ou
        <code class="literal">ARRAY</code> s'il s'agit d'un tableau (dans ce cas,
        voir la vue <code class="literal">element_types</code>),
        <code class="literal">USER-DEFINED</code> dans les autres cas (le type est alors identifié
        dans <code class="literal">udt_name</code> et colonnes associées). Si la
        colonne est fondée sur un domaine, cette colonne est une référence au type
        sous-jacent du domaine (et le domaine est identifié dans
        <code class="literal">domain_name</code> et colonnes associées).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_maximum_length</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie un type chaîne de caractères
        ou chaîne de bits, la longueur maximale déclarée ; NULL pour tous les
        autres types de données ou si aucune longueur maximale n'a été déclarée.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_octet_length</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie un type caractère, la longueur
        maximale en octets (bytes) d'un datum ; NULL pour tous
        les autres types de données. La longueur maximale en octets dépend de
        la longueur maximum déclarée en caractères (voir ci-dessus) et
        l'encodage du serveur.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_precision</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie un type numérique, cette
        colonne contient la précision (déclarée ou implicite) du type pour ce
        domaine. La précision indique le nombre de chiffres significatifs.
        Elle peut être exprimée en décimal (base 10) ou en binaire (base 2)
        comme indiqué dans la colonne
        <code class="literal">numeric_precision_radix</code>. Pour tous les autres types de
        données, la colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_precision_radix</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie un type numérique, cette
        colonne indique dans quelle base les valeurs des colonnes
        <code class="literal">numeric_precision</code> et
        <code class="literal">numeric_scale</code> sont exprimées. La valeur est 2
        ou 10. Pour tous les autres types de données, cette colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">numeric_scale</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie un type numeric exact,
        cette colonne contient l'échelle (déclarée ou implicite) du type pour ce
        domaine. L'échelle indique le nombre de chiffres significatifs à la
        droite du point décimal. Elle peut être exprimée en décimal (base 10)
        ou en binaire (base 2), comme indiqué dans la colonne
        <code class="literal">numeric_precision_radix</code>. Pour tous les autres types de
        données, cette colonne est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">datetime_precision</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie une date, une heure, un
        horodatage ou un interval, cette colonne contient la précision en
        secondes (déclarée ou implicite) pour cet attribut, c'est-à-dire le
        nombre de chiffres décimaux suivant le point décimal de la valeur
        en secondes. Pour tous les autres types de données, cette colonne
        est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">interval_type</code> <code class="type">character_data</code>
       </p>
       <p>
        Si <code class="literal">data_type</code> identifie un type d'intervalle,
        cette colonne contient la spécification des champs que les intervalles
        incluent pour cette colonne, par exemple <code class="literal">YEAR TO
         MONTH</code>, <code class="literal">DAY TO SECOND</code>, etc. Si aucune
        restriction de champs n'est spécifiée (autrement dit, l'intervalle
        accepte tous les champs) et pour tous les autres types de données,
        ce champ est NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">interval_precision</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span> (voir
        <code class="literal">datetime_precision</code> pour la précision en fraction
        des secondes des attributs du type d'intervalle)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">character_set_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base contenant le collationnement de l'attribut
        (toujours la base de données courante), NULL s'il s'agit du
        collationnement par défaut ou si le type de données de l'attribut
        ne peut pas avoir de collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma contenant le collationnement de l'attribut, NULL s'il s'agit du
        collationnement par défaut ou si le type de données de l'attribut
        ne peut pas avoir de collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">collation_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du collationnement de l'attribut, NULL s'il s'agit du
        collationnement par défaut ou si le type de données de l'attribut
        ne peut pas avoir de collationnement
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">domain_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Si la colonne a un type domaine, le nom de la base de données où le type
        est défini (toujours la base de données courante), sinon NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">domain_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Si la colonne a un type domaine, le nom du schéma où le domaine est
        défini, sinon NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">domain_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Si la colonne a un type de domaine, le nom du domaine, sinon
        NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom de la base de données où le type de données de la colonne (le type
        sous-jacent du domaine, si applicable) est défini (toujours la base de
        données courante).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du schéma où le type de données de la colonne (le type sous-jacent
        du domaine, si applicable) est défini.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">udt_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Nom du type de données de la colonne (le type sous-jacent du domaine,
        si applicable).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">scope_catalog</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">scope_schema</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">scope_name</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">maximum_cardinality</code> <code class="type">cardinal_number</code>
       </p>
       <p>
        Toujours NULL car les tableaux ont toujours une cardinalité
        maximale illimitée avec <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">dtd_identifier</code> <code class="type">sql_identifier</code>
       </p>
       <p>
        Un identifiant du descripteur du type de données de la colonne, unique
        parmi les descripteurs de type de données contenus dans la table. Ceci
        est principalement utile pour joindre d'autres instances de ces
        identifiants. (Le format spécifique de l'identifiant n'est pas défini et
        rien ne permet d'assurer qu'il restera inchangé dans les versions
        futures.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_self_referencing</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        S'applique à une fonctionnalité non disponible dans
        <span class="productname">PostgreSQL</span>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_identity</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        Si la colonne est une colonne d'identité, alors <code class="literal">YES</code>,
        sinon <code class="literal">NO</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">identity_generation</code> <code class="type">character_data</code>
       </p>
       <p>
        Si la colonne est une colonne d'identité, alors <code class="literal">ALWAYS</code>
        sinon <code class="literal">BY DEFAULT</code>, reflétant la définition de la
        colonne.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">identity_start</code> <code class="type">character_data</code>
       </p>
       <p>
        Si la colonne est une colonne identité, alors la valeur de
        démarrage de la séquence interne, sinon NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">identity_increment</code> <code class="type">character_data</code>
       </p>
       <p>
        Si la colonne est une colonne identité, alors l'incrément de la
        séquence interne, sinon NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">identity_maximum</code> <code class="type">character_data</code>
       </p>
       <p>
        Si la colonne est une colonne identité, alors la valeur maximale de la
        séquence interne, sinon NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">identity_minimum</code> <code class="type">character_data</code>
       </p>
       <p>
        Si la colonne est une colonne identité, alors la valeur minimale de la
        séquence interne, sinon NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">identity_cycle</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        Si la colonne est une colonne identité, alors <code class="literal">YES</code> si
        la séquence interne fait un cycle et <code class="literal">NO</code> dans le cas
        contraire ; sinon NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_generated</code> <code class="type">character_data</code>
       </p>
       <p>
        Si la colonne est une colonne générée, alors <code class="literal">ALWAYS</code>,
        sinon <code class="literal">NEVER</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">generation_expression</code> <code class="type">character_data</code>
       </p>
       <p>
        Si la colonne est une colonne générée, alors l'expression générée,
        sinon null.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">is_updatable</code> <code class="type">yes_or_no</code>
       </p>
       <p>
        <code class="literal">YES</code> si la colonne est actualisable,
        <code class="literal">NO</code> dans le cas contraire (les colonnes des tables
        sont toujours modifiables, les colonnes des vues ne le sont pas
        nécessairement).
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Puisqu'en SQL les possibilités de définir les types de données sont
   nombreuses, et que <span class="productname">PostgreSQL</span> offre des
   possibilités supplémentaires, leur représentation dans le schéma
   d'information peut s'avérer complexe.
  </p><p>
   La colonne <code class="literal">data_type</code> est supposée identifier le type de
   données interne sous-jacent de la colonne. Avec
   <span class="productname">PostgreSQL</span>, cela signifie que le type est défini
   dans le schéma du catalogue système <code class="literal">pg_catalog</code>. Cette
   colonne est utile si l'application sait gérer les
   types internes (par exemple, formater les types numériques différemment
   ou utiliser les données dans les colonnes de précision). Les colonnes
   <code class="literal">udt_name</code>, <code class="literal">udt_schema</code> et
   <code class="literal">udt_catalog</code> identifient toujours le type de données
   sous-jacent de la colonne même si la colonne est basée sur un domaine.
  </p><p>
   Puisque <span class="productname">PostgreSQL</span> traite les types internes comme des
   types utilisateur, les types internes apparaissent aussi ici.
   Il s'agit d'une extension du standard SQL.
  </p><p>
   Toute application conçue pour traiter les données en fonction du type peut
   utiliser ces colonnes, car, dans ce cas, il importe peu de savoir si la
   colonne est effectivement fondée sur un domaine.
   Si la colonne est fondée sur un domaine, l'identité du domaine est
   stockée dans les colonnes <code class="literal">domain_name</code>,
   <code class="literal">domain_schema</code> et <code class="literal">domain_catalog</code>. Pour
   assembler les colonnes avec leurs types de données associés et
   traiter les domaines comme des types séparés, on peut écrire
   <code class="literal">coalesce(domain_name, udt_name)</code>, etc.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="infoschema-column-udt-usage.html" title="37.16. column_udt_usage"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 37.16. column_udt_usage</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="information-schema.html" title="Chapitre 37. Schéma d&#x27;information"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/infoschema-columns.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="infoschema-constraint-column-usage.html" title="37.18. constraint_column_usage">37.18. constraint_column_usage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/infoschema-columns.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/information_schema.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
