---
title: "8.19. Types identifiant d'objet"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Types identifiant d'objet</span><div class="supported-versions">Supported Versions: <a href="../18/datatype-oid.html">18</a> / <a href="../17/datatype-oid.html">17</a> / <strong>16</strong> / <a href="../15/datatype-oid.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="domains.html" title="8.18. Types domaine"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.18. Types domaine</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datatype-oid.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-pg-lsn.html" title="8.20. Type pg_lsn">8.20. Type pg_lsn <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 8\.19\. Types identifiant d'objet { id="DATATYPE-OID" }

<div class="pgContent"><a id="id-1.5.7.27.2" class="indexterm"></a><a id="id-1.5.7.27.3" class="indexterm"></a><a id="id-1.5.7.27.4" class="indexterm"></a><a id="id-1.5.7.27.5" class="indexterm"></a><a id="id-1.5.7.27.6" class="indexterm"></a><a id="id-1.5.7.27.7" class="indexterm"></a><a id="id-1.5.7.27.8" class="indexterm"></a><a id="id-1.5.7.27.9" class="indexterm"></a><a id="id-1.5.7.27.10" class="indexterm"></a><a id="id-1.5.7.27.11" class="indexterm"></a><a id="id-1.5.7.27.12" class="indexterm"></a><a id="id-1.5.7.27.13" class="indexterm"></a><a id="id-1.5.7.27.14" class="indexterm"></a><a id="id-1.5.7.27.15" class="indexterm"></a><a id="id-1.5.7.27.16" class="indexterm"></a><a id="id-1.5.7.27.17" class="indexterm"></a><a id="id-1.5.7.27.18" class="indexterm"></a><p>
      Les identifiants d'objets (OID) sont utilisés en interne par
      <span class="productname">PostgreSQL</span> comme clés primaires de
      différentes tables système. Le type <code class="type">oid</code> représente un
      identifiant d'objet. Il existe aussi différents types alias pour un
      <code class="type">oid</code>, chacun nommés
      <code class="type">reg<em class="replaceable"><code>quelquechose</code></em></code>. Le <a class="xref" href="datatype-oid.html#DATATYPE-OID-TABLE" title="Tableau 8.26. Types identifiant d'objet">Tableau 8.26</a> en donne un aperçu.
     </p><p>
      Le type <code class="type">oid</code> est à ce jour un entier non signé sur quatre octets.
      Il n'est, de ce fait, pas suffisamment large pour garantir l'unicité au
      sein d'une base de données volumineuse, voire au sein d'une très
      grosse table.
     </p><p>
      Le type <code class="type">oid</code> lui-même dispose de peu d'opérations en dehors de la
      comparaison. Il peut toutefois être converti en entier (integer)
      et manipulé par les opérateurs habituels des entiers
      (attention aux possibles confusions entre les entiers signés et non
      signés dans ce cas).
     </p><p>
      Les types alias d'OID ne disposent pas d'opérations propres à
      l'exception des routines spécialisées de saisie et d'affichage.
      Ces routines acceptent et affichent les noms symboliques des objets système,
      plutôt que la valeur numérique brute que le type <code class="type">oid</code>
      utilise. Les types alias permettent de simplifier la recherche des
      valeurs OID des objets. Par exemple, pour examiner les lignes
      <code class="structname">pg_attribute</code> en relation avec une table
      <code class="literal">ma_table</code>, on peut écrire :
      </p></div>

```sql
SELECT * FROM pg_attribute WHERE attrelid = 'ma_table'::regclass;
```

<div class="pgContent"><p>
    plutôt que :
</p></div>

```sql
SELECT * FROM pg_attribute
WHERE attrelid = (SELECT oid FROM pg_class WHERE relname = 'ma_table');
```

<div class="pgContent"><p>
    Bien que cela semble une bonne solution, c'est un peu trop simplifié.
    Un sous-select bien plus compliqué peut être nécessaire pour sélectionner
    le bon OID s'il existe plusieurs tables nommées <code class="literal">ma_table</code> dans
    différents schémas. Le convertisseur de saisie <code class="type">regclass</code> gère la
    recherche de la table en fonction du paramétrage du parcours des schémas et
    effectue donc la <span class="quote">« <span class="quote">bonne recherche</span> »</span> automatiquement. De façon
    similaire, la conversion d'un OID de table en <code class="type">regclass</code>
    pour l'affichage d'un OID numérique est aisée.
   </p><div class="table" id="DATATYPE-OID-TABLE"><p class="title"><strong>Tableau 8.26. Types identifiant d'objet</strong></p><div class="table-contents"><table class="table" summary="Types identifiant d'objet" border="1"><colgroup><col /><col /><col /><col /></colgroup><thead><tr><th>Nom</th><th>Référence</th><th>Description</th><th>Exemple</th></tr></thead><tbody><tr><td><code class="type">oid</code></td><td>tous</td><td>identifiant d'objet numérique</td><td><code class="literal">564182</code></td></tr><tr><td><code class="type">regclass</code></td><td><code class="structname">pg_class</code></td><td>relation name</td><td><code class="literal">pg_type</code></td></tr><tr><td><code class="type">regcollation</code></td><td><code class="structname">pg_collation</code></td><td>collation name</td><td><code class="literal">"POSIX"</code></td></tr><tr><td><code class="type">regconfig</code></td><td><code class="structname">pg_ts_config</code></td><td>text search configuration</td><td><code class="literal">english</code></td></tr><tr><td><code class="type">regdictionary</code></td><td><code class="structname">pg_ts_dict</code></td><td>text search dictionary</td><td><code class="literal">simple</code></td></tr><tr><td><code class="type">regnamespace</code></td><td><code class="structname">pg_namespace</code></td><td>namespace name</td><td><code class="literal">pg_catalog</code></td></tr><tr><td><code class="type">regoper</code></td><td><code class="structname">pg_operator</code></td><td>nom d'opérateur</td><td><code class="literal">+</code></td></tr><tr><td><code class="type">regoperator</code></td><td><code class="structname">pg_operator</code></td><td>opérateur avec types d'arguments</td><td><code class="literal">*(integer,​integer)</code>
         ou <code class="literal">-(NONE,​integer)</code></td></tr><tr><td><code class="type">regproc</code></td><td><code class="structname">pg_proc</code></td><td>nom de fonction</td><td><code class="literal">sum</code></td></tr><tr><td><code class="type">regprocedure</code></td><td><code class="structname">pg_proc</code></td><td>fonction avec les types des arguments</td><td><code class="literal">sum(int4)</code></td></tr><tr><td><code class="type">regrole</code></td><td><code class="structname">pg_authid</code></td><td>nom de rôle</td><td><code class="literal">smithee</code></td></tr><tr><td><code class="type">regtype</code></td><td><code class="structname">pg_type</code></td><td>nom du type de données</td><td><code class="literal">integer</code></td></tr></tbody></table></div></div><br class="table-break" /><p>
    Tous les types alias d'OID pour des objets groupés par schéma acceptent
    des noms qualifiés par le schéma, et affichent des noms préfixés par un
    schéma si l'objet ne peut être trouvé dans le chemin de recherche courant
    sans être qualifié. Par exemple, <code class="literal">myschema.mytable</code> est
    une saisie acceptée pour <code class="type">regclass</code>  (s'il y a une telle
    table). Cette valeur peut être une valeur retournée comme
    <code class="literal">myschema.mytable</code>, ou juste <code class="literal">mytable</code>,
    selon le chemin de parcours des schémas courant. Les types alias
    <code class="type">regproc</code> et <code class="type">regoper</code> n'acceptent que des noms
    uniques en entrée (sans surcharge), si bien qu'ils sont d'un usage
    limité ; dans la plupart des cas, <code class="type">regprocedure</code> et
    <code class="type">regoperator</code> sont plus appropriés. Pour
    <code class="type">regoperator</code>, les opérateurs unaires sont identifiés en
    écrivant <code class="literal">NONE</code> pour les opérandes non utilisés.
   </p><p>
    Les entrées de fonction pour ces types permettent les espaces entre
    tokens, et interpréteront les lettres en majuscules par des minuscules,
    sauf si elles sont entre guillemets ; ceci est effectué pour rendre
    les règles de syntaxe similaires à la façon dont les noms d'objets sont
    écrits en SQL. De même, les retours de fonctions utiliseront les
    guillements s'il est besoin que la sortie soit un identifiant SQL valide.
    Par exemple, l'OID d'une fonction nommée <code class="literal">Foo</code> (avec le
    <code class="literal">F</code> majuscule) et prenant deux arguments entiers peut
    être saisie comme <code class="literal">' "Foo" ( int,
    integer ) '::regprocedure</code>. La sortie ressemblera à
    <code class="literal">"Foo"(integer,integer)</code>. Les noms de fonction et les
    noms des types d'arguments peuvent aussi être qualifiés par un nom de
    schéma.
   </p><p>
    De nombreuses fonctions internes de <span class="productname">PostgreSQL</span>
    acceptent l'OID d'une table, ou un autre type d'objet de base de données,
    et pour des raisons de simplicité sont déclarées comme prenant un
    <code class="type">regclass</code> (ou le type d'alias OID approprié). Ceci signifie
    qu'il n'est pas nécessaire de chercher soi-même l'OID de l'objet, mais
    qu'il suffit juste de saisir son nom sous sa forme littérale de chaîne.
    Par exemple, la fonction <code class="function">nextval(regclass)</code> prend un
    OID de relation de séquence, ainsi elle peut être appelée :

    </p><pre class="programlisting">nextval('foo')              <em class="lineannotation"><span class="lineannotation">opère sur la séquence <code class="literal">foo</code></span></em>
nextval('FOO')              <em class="lineannotation"><span class="lineannotation">comme ci-dessus</span></em>
nextval('"Foo"')            <em class="lineannotation"><span class="lineannotation">opère sur la séquence <code class="literal">Foo</code></span></em>
nextval('myschema.foo')     <em class="lineannotation"><span class="lineannotation">opère sur <code class="literal">myschema.foo</code></span></em>
nextval('"myschema".foo')   <em class="lineannotation"><span class="lineannotation">comme ci-dessus</span></em>
nextval('foo')              <em class="lineannotation"><span class="lineannotation">cherche dans le chemin de parcours des schémas, <code class="literal">foo</code></span></em></pre><p>
   </p><div class="note"><h3 class="title">Note</h3><p>
     Quand vous écrivez l'argument d'une de ces fonctions sous forme de chaîne
     littérale sans fioritures, il devient une constante de type
     <code class="type">regclass</code> (ou du type approprié). Puisqu'il n'est en fait
     qu'un OID, l'objet originellement identifié sera tracé même s'il est
     renommé après, réassigné à un schéma, etc. Cette <span class="quote">« <span class="quote">liaison
     précoce</span> »</span> (<span class="foreignphrase"><em class="foreignphrase">early binding</em></span> dans la
     version originale) est en général désirée pour les références aux objets
     dans les valeurs par défaut des colonnes et des vues. Mais parfois, une
     <span class="quote">« <span class="quote">liaison tardive</span> »</span>
     (<span class="foreignphrase"><em class="foreignphrase">late binding</em></span>) peut être souhaitée quand
     la référence à l'objet est résolue à l'exécution. Pour avoir un
     comportement de liaison tardive, forcez la constante à être stockée en
     constante <code class="type">text</code> au lieu de <code class="type">regclass</code> :

     </p><pre class="programlisting">nextval('foo'::text)      <em class="lineannotation"><span class="lineannotation"><code class="literal">foo</code> est interprété au runtime</span></em></pre><p>

     La fonction <code class="function">to_regclass()</code> et ses sœurs peuvent aussi
     être utilisées pour effectuer des interprétations de paramètres à
     l'exécution. Voir <a class="xref" href="functions-info.html#FUNCTIONS-INFO-CATALOG-TABLE" title="Tableau 9.72. Fonctions d'information sur les catalogues systèmes">Tableau 9.72</a>.
    </p></div><p>
    Un autre exemple pratique de cas d'usage de <code class="type">regclass</code> est de
    rechercher l'OID d'une table listée dans les vues
    <code class="literal">information_schema</code>, qui demandent l'OID de table. En
    tenant comptes des règles ci-dessus, la façon adéquate de faire cela est

    </p></div>

```sql
SELECT table_schema, table_name,
       pg_relation_size((quote_ident(table_schema) || '.' ||
                         quote_ident(table_name))::regclass)
FROM information_schema.tables
WHERE ...
```

<div class="pgContent"><p>

    La fonction <code class="function">quote_ident()</code> gère les identifiants entre
    guillements quand il y a besoin. La façon suivante qui apparait plus
    simple

    </p></div>

```sql
SELECT pg_relation_size(table_name)
FROM information_schema.tables
WHERE ...
```

<div class="pgContent"><p>

    n'est <span class="emphasis"><em>pas recommandée</em></span>, car elle échouera pour les
    tables en dehors du chemin de parcours des schémas courant ou qui ont un
    nom qui nécessite des guillemets.
   </p><p>
    Une propriété supplémentaire de pratiquement tous les types alias d'OID est la création de
    dépendances. Si une
    constante d'un de ces types apparaît dans une expression stockée
    (telle que l'expression par défaut d'une colonne ou une vue), elle crée une
    dépendance sur l'objet référencé. Par exemple, si une colonne a une
    expression par défaut <code class="literal">nextval('ma_seq'::regclass)</code>,
    <span class="productname">PostgreSQL</span> comprend que l'expression par
    défaut dépend de la séquence <code class="literal">ma_seq</code> ; le système ne
    permet alors pas la suppression de la séquence si l'expression par défaut
    n'est pas elle-même supprimée au préalable. La version alternative
    <code class="literal">nextval('ma_seq'::text)</code> ne crée pas une dépendance.
    <code class="type">regrole</code> est une exception à cette propriété. Les constantes
    de ce type ne sont pas autorisées dans les expressions enregistrées.
   </p><p>
    Un autre type d'identifiant utilisé par le système est <code class="type">xid</code>, ou
    identifiant de transaction (abrégée <abbr class="abbrev">xact</abbr>).
    C'est le type de données des colonnes système <code class="structfield">xmin</code> et
    <code class="structfield">xmax</code>. Les identifiants de transactions sont
    stockés sur 32 bits.
    Dans certains contextes, une variante 64-bit <code class="type">xid8</code> est utilisée.
    Contrairement aux valeurs <code class="type">xid</code>, les valeurs <code class="type">xid8</code>
    sont strictement à accroissement monotone et ne peuvent être réemployées sur
    la durée de vie d'une instance de base de données.
    Voir <a class="xref" href="transaction-id.html" title="74.1. Transactions et identifiants">Section 74.1</a> pour plus de détails.
   </p><p>
    Un troisième type d'identifiant utilisé par le système est <code class="type">cid</code>,
    ou identifiant de commande. C'est le type de données des colonnes système
    <code class="structfield">cmin</code> et <code class="structfield">cmax</code>.
    Les identifiants de commandes sont aussi stockés sur 32 bits.
   </p><p>
    Le dernier type d'identifiant utilisé par le système est <code class="type">tid</code>,
    ou identifiant de ligne (tuple). C'est le type de données
    des colonnes système <code class="structfield">ctid</code>. Un identifiant de tuple
    est une paire (numéro de bloc, index de tuple dans le bloc) qui identifie l'emplacement
    physique de la ligne dans sa table.
   </p><p>
    Les colonnes système sont expliquées plus en détail dans la
    <a class="xref" href="ddl-system-columns.html" title="5.5. Colonnes système">Section 5.5</a>.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="domains.html" title="8.18. Types domaine"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.18. Types domaine</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datatype-oid.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-pg-lsn.html" title="8.20. Type pg_lsn">8.20. Type pg_lsn <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/datatype-oid.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/datatype.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
