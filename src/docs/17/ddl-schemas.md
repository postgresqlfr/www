---
title: "5.10. Schémas"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Schémas</span><div class="supported-versions">Supported Versions: <a href="../18/ddl-schemas.html">18</a> / <strong>17</strong> / <a href="../16/ddl-schemas.html">16</a> / <a href="../15/ddl-schemas.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="ddl-rowsecurity.html" title="5.9. Politiques de sécurité niveau ligne"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.9. Politiques de sécurité niveau ligne</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ddl-schemas.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-inherit.html" title="5.11. L&#x27;héritage">5.11. L&#x27;héritage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 5\.10\. Schémas { id="DDL-SCHEMAS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="ddl-schemas.html#DDL-SCHEMAS-CREATE">5.10.1. Créer un schéma</a></span></dt><dt><span class="sect2"><a href="ddl-schemas.html#DDL-SCHEMAS-PUBLIC">5.10.2. Le schéma public</a></span></dt><dt><span class="sect2"><a href="ddl-schemas.html#DDL-SCHEMAS-PATH">5.10.3. Chemin de parcours des schémas</a></span></dt><dt><span class="sect2"><a href="ddl-schemas.html#DDL-SCHEMAS-PRIV">5.10.4. Schémas et droits</a></span></dt><dt><span class="sect2"><a href="ddl-schemas.html#DDL-SCHEMAS-CATALOG">5.10.5. Le schéma du catalogue système</a></span></dt><dt><span class="sect2"><a href="ddl-schemas.html#DDL-SCHEMAS-PATTERNS">5.10.6. Utilisation</a></span></dt><dt><span class="sect2"><a href="ddl-schemas.html#DDL-SCHEMAS-PORTABILITY">5.10.7. Portabilité</a></span></dt></dl></div><a id="id-1.5.4.12.2" class="indexterm"></a><p>
   Une instance de bases de données <span class="productname">PostgreSQL</span>
   contient une ou plusieurs base(s) nommée(s). Les rôles et quelques autres
   types d'objets sont partagés sur l'ensemble de l'instance. Une connexion
   cliente au serveur ne peut accéder qu'aux données d'une seule base, celle
   indiquée dans la requête de connexion.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Les rôles d'une instance n'ont pas obligatoirement le droit d'accéder à
    toutes les bases de l'instance. Le partage des noms de rôles signifie
    qu'il ne peut pas y avoir plusieurs rôles nommés <code class="literal">joe</code>,
    par exemple, dans deux bases de la même instance ; mais le système
    peut être configuré pour n'autoriser <code class="literal">joe</code> à accéder
    qu'à certaines bases.
   </p></div><p>
   Une base de données contient un (ou plusieurs)
   <em class="firstterm">schéma</em>(s) nommé(s) qui, eux, contiennent des
   tables. Les schémas contiennent aussi d'autres types d'objets nommés
   incluant les types de données, fonctions et opérateurs. Dans un schéma, deux
   objets du même type ne peuvent pas avoir le même nom. De plus, les tables,
   séquences, index, vues, vues matérialisées et les tables distantes partagent
   le même espace de nom, donc par exemple un index et une table doivent avoir
   des noms différents s'ils sont dans le même schéma. Le même nom
   d'objet peut être utilisé dans différents schémas sans conflit ; par
   exemple, <code class="literal">schema1</code> et <code class="literal">mon_schema</code>
   peuvent tous les deux contenir une table nommée
   <code class="literal">ma_table</code>. À la différence des bases de données, les
   schémas ne sont pas séparés de manière rigide : un utilisateur peut
   accéder aux objets de n'importe quel schéma de la base de données à
   laquelle il est connecté, sous réserve qu'il en ait le droit.
  </p><p>
   Il existe plusieurs raisons d'utiliser les schémas :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      autoriser de nombreux utilisateurs à utiliser une base de données sans
      interférer avec les autres ;
     </p></li><li class="listitem"><p>
      organiser les objets de la base de données en groupes logiques afin de
      faciliter leur gestion ;
     </p></li><li class="listitem"><p>
      les applications tierces peuvent être placées dans des schémas séparés
      pour éviter les collisions avec les noms d'autres objets.
     </p></li></ul></div><p>

   Les schémas sont comparables aux répertoires du système d'exploitation, à
   ceci près qu'ils ne peuvent pas être imbriqués.
  </p></div>

### 5\.10\.1\. Créer un schéma { id="DDL-SCHEMAS-CREATE" }

<div class="pgContent"><a id="id-1.5.4.12.7.2" class="indexterm"></a><p>
    Pour créer un schéma, on utilise la commande <a class="xref" href="sql-createschema.html" title="CREATE SCHEMA"><span class="refentrytitle">CREATE SCHEMA</span></a>. Le nom du schéma est libre. Par
    exemple : </p></div>

```sql
CREATE SCHEMA
    mon_schema;
```

<div class="pgContent"><p>
   </p><a id="id-1.5.4.12.7.4" class="indexterm"></a><a id="id-1.5.4.12.7.5" class="indexterm"></a><p>
    Pour créer les objets d'un schéma ou y accéder, on écrit un <em class="firstterm">nom
    qualifié</em> constitué du nom du schéma et du nom de la table
    séparés par un point :

    </p><pre class="synopsis"><em class="replaceable"><code>schema</code></em><code class="literal">.</code><em class="replaceable"><code>table</code></em></pre><p>

    Cela fonctionne partout où un nom de table est attendu, ce qui inclut les
    commandes de modification de la table et les commandes d'accès aux
    données discutées dans les chapitres suivants. (Pour des raisons de
    simplification, seules les tables sont évoquées, mais les mêmes principes
    s'appliquent aux autres objets nommés, comme les types et les
    fonctions.)
   </p><p>
    La syntaxe encore plus générale

    </p><pre class="synopsis"><em class="replaceable"><code>base</code></em><code class="literal">.</code><em class="replaceable"><code>schema</code></em><code class="literal">.</code><em class="replaceable"><code>table</code></em></pre><p>

    peut aussi être utilisée, mais à l'heure actuelle, cette syntaxe n'existe
    que pour des raisons de conformité avec le standard SQL. Si un nom de
    base de données est précisé, ce doit être celui de la base à laquelle
    l'utilisateur est connecté.
   </p><p>
    Pour créer une table dans le nouveau schéma, on utilise :

    </p></div>

```sql
CREATE TABLE mon_schema.ma_table (
 ...
);
```

<div class="pgContent"><p>
   </p><a id="id-1.5.4.12.7.9" class="indexterm"></a><p>
    Pour effacer un schéma vide (tous les objets qu'il contient ont été
    supprimés), on utilise :

    </p></div>

```sql
DROP SCHEMA mon_schema;
```

<div class="pgContent"><p>

    Pour effacer un schéma et les objets qu'il contient, on utilise :

    </p></div>

```sql
DROP SCHEMA mon_schema CASCADE;
```

<div class="pgContent"><p>

    La <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a> décrit le mécanisme général sous-jacent.
   </p><p>
    Il n'est pas rare de vouloir créer un schéma dont un autre utilisateur est
    propriétaire (puisque c'est l'une des méthodes de restriction de
    l'activité des utilisateurs à des
    <span class="foreignphrase"><em class="foreignphrase">schémas</em></span> prédéfinis). La syntaxe en
    est :

    </p></div>

```sql
CREATE SCHEMA nom_schema AUTHORIZATION nom_utilisateur;
```

<div class="pgContent"><p>

    Le nom du schéma peut être omis, auquel cas le nom de l'utilisateur est
    utilisé. Voir la <a class="xref" href="ddl-schemas.html#DDL-SCHEMAS-PATTERNS" title="5.10.6. Utilisation">Section 5.10.6</a> pour en connaître
    l'utilité.
   </p><p>
    Les noms de schéma commençant par <code class="literal">pg_</code> sont réservés
    pour les besoins du système et ne peuvent être créés par les
    utilisateurs.
   </p></div>

### 5\.10\.2\. Le schéma public { id="DDL-SCHEMAS-PUBLIC" }

<div class="pgContent"><a id="id-1.5.4.12.8.2" class="indexterm"></a><p>
    Dans les sections précédentes, les tables sont créées sans qu'un nom de
    schéma soit indiqué. Par défaut, ces tables (et les autres objets) sont
    automatiquement placées dans un schéma nommé <span class="quote">« <span class="quote">public</span> »</span>. Toute
    nouvelle base de données contient un tel schéma. Les instructions
    suivantes sont donc équivalentes :

    </p></div>

```sql
CREATE TABLE produits ( ... );
```

<div class="pgContent"><p>

    et :

    </p></div>

```sql
CREATE TABLE public.produits ( ... );
```

<div class="pgContent"><p>
   </p></div>

### 5\.10\.3\. Chemin de parcours des schémas { id="DDL-SCHEMAS-PATH" }

<div class="pgContent"><a id="id-1.5.4.12.9.2" class="indexterm"></a><a id="id-1.5.4.12.9.3" class="indexterm"></a><a id="id-1.5.4.12.9.4" class="indexterm"></a><p>
    Non seulement l'écriture de noms qualifiés est contraignante, mais il est,
    de toute façon, préférable de ne pas fixer un nom de schéma dans les
    applications. De ce fait, les tables sont souvent appelées par des
    <em class="firstterm">noms non qualifiés</em>, autrement dit le seul nom de
    la table. Le système détermine la table appelée en suivant un
    <em class="firstterm">chemin de recherche</em>, liste de schémas dans
    lesquels chercher. La première table correspondante est considérée comme
    la table voulue. S'il n'y a pas de correspondance, une erreur est
    remontée, quand bien même il existerait des tables dont le nom
    corresponde dans d'autres schémas de la base.
   </p><p>
    La possibilité de créer des objets de même nom dans différents schémas
    complique l'écriture d'une requête qui référence précisément les mêmes
    objets à chaque fois. Cela ouvre aussi la possibilité aux utilisateurs de
    modifier le comportement des requêtes des autres utilisations, par
    accident ou volontairement. À cause de la prévalence des noms non
    qualifiés dans les requêtes et de leur utilisation des schémas natifs de
    <span class="productname">PostgreSQL</span>, ajouter un schéma à
    <code class="varname">search_path</code> demande en effet à tous les utilisateurs
    d'avoir le droit <code class="literal">CREATE</code> sur ce schéma. Quand vous
    exécutez une requête ordinaire, un utilisateur mal intentionné capable de
    créer des objets dans un schéma de votre chemin de recherche peut prendre
    le contrôle et exécuter des fonctions SQL arbitraires comme si vous les
    exécutiez.
   </p><a id="id-1.5.4.12.9.7" class="indexterm"></a><p>
    Le premier schéma du chemin de recherche est appelé schéma courant. En
    plus d'être le premier schéma parcouru, il est aussi le schéma dans
    lequel les nouvelles tables sont créées si la commande <code class="command">CREATE
    TABLE</code> ne précise pas de nom de schéma.
   </p><a id="id-1.5.4.12.9.9" class="indexterm"></a><p>
    Le chemin de recherche courant est affiché à l'aide de la commande :

    </p></div>

```sql
SHOW search_path;
```

<div class="pgContent"><p>

    Dans la configuration par défaut, ceci renvoie :

    </p><pre class="screen"> search_path
--------------
 "$user", public</pre><p>

    Le premier élément précise qu'un schéma de même nom que l'utilisateur
    courant est recherché. En l'absence d'un tel schéma, l'entrée est
    ignorée. Le deuxième élément renvoie au schéma public précédemment
    évoqué.
   </p><p>
    C'est, par défaut, dans le premier schéma du chemin de recherche qui
    existe que sont créés les nouveaux objets. C'est la raison pour laquelle
    les objets sont créés, par défaut, dans le schéma public. Lorsqu'il est
    fait référence à un objet, dans tout autre contexte, sans qualification
    par un schéma (modification de table, modification de données ou
    requêtes), le chemin de recherche est traversé jusqu'à ce qu'un objet
    correspondant soit trouvé. C'est pourquoi, dans la configuration par
    défaut, tout accès non qualifié ne peut que se référer au schéma public.
   </p><p>
    Pour ajouter un schéma au chemin, on écrit :

    </p></div>

```sql
SET search_path TO mon_schema,public;
```

<div class="pgContent"><p>

    (<code class="literal">$user</code> est omis à ce niveau, car il n'est pas
    immédiatement nécessaire.) Il est alors possible d'accéder à la table
    sans qu'elle soit qualifiée par un schéma :

    </p></div>

```sql
DROP TABLE ma_table;
```

<div class="pgContent"><p>

    Puisque <code class="literal">mon_schema</code> est le premier élément du chemin,
    les nouveaux objets sont, par défaut, créés dans ce schéma.
   </p><p>
    On peut aussi écrire :

    </p></div>

```sql
SET search_path TO mon_schema;
```

<div class="pgContent"><p>

    Dans ce cas, le schéma public n'est plus accessible sans qualification
    explicite. Hormis le fait qu'il existe par défaut, le schéma public n'a
    rien de spécial. Il peut même être effacé.
   </p><p>
    On peut également se référer à la <a class="xref" href="functions-info.html" title="9.27. Fonctions et opérateurs d'information sur le système">Section 9.27</a> qui
    détaille les autres façons de manipuler le chemin de recherche des
    schémas.
   </p><p>
    Le chemin de recherche fonctionne de la même façon pour les noms de type
    de données, les noms de fonction et les noms d'opérateur que pour les
    noms de table. Les noms des types de données et des fonctions peuvent
    être qualifiés de la même façon que les noms de table. S'il est
    nécessaire d'écrire un nom d'opérateur qualifié dans une expression, il y
    a une condition spéciale. Il faut écrire :

    </p><pre class="synopsis"><code class="literal">OPERATOR(</code><em class="replaceable"><code>schéma</code></em><code class="literal">.</code><em class="replaceable"><code>opérateur</code></em><code class="literal">)</code></pre><p>

    Cela afin d'éviter toute ambiguïté syntaxique. Par exemple :

    </p></div>

```sql
SELECT 3 OPERATOR(pg_catalog.+) 4;
```

<div class="pgContent"><p>

    En pratique, il est préférable de s'en remettre au chemin de recherche
    pour les opérateurs, afin de ne pas avoir à écrire quelque chose d'aussi
    étrange.
   </p></div>

### 5\.10\.4\. Schémas et droits { id="DDL-SCHEMAS-PRIV" }

<div class="pgContent"><a id="id-1.5.4.12.10.2" class="indexterm"></a><p>
    Par défaut, les utilisateurs ne peuvent pas accéder aux objets présents dans
    les schémas qui ne leur appartiennent pas. Pour le permettre, le
    propriétaire du schéma doit donner le droit <code class="literal">USAGE</code> sur le
    schéma. Par défaut, tout le monde a ce droit sur le schéma
    <code class="literal">public</code>.  Pour autoriser les utilisateurs à manipuler les
    objets d'un schéma, des droits supplémentaires doivent éventuellement être
    accordés, en fonction de l'objet.
   </p><p>
    Un utilisateur peut aussi être autorisé à créer des objets dans le schéma
    d'un autre utilisateur. Pour cela, le droit <code class="literal">CREATE</code> doit
    être donné sur ce schéma.  Dans les bases de données mises à jour à partir
    de <span class="productname">PostgreSQL</span> 14 ou les versions précédentes,
    tout le monde a ce droit sur le schéma <code class="literal">public</code>. Certaines
    <a class="link" href="ddl-schemas.html#DDL-SCHEMAS-PATTERNS" title="5.10.6. Utilisation">méthodes d'usage</a> demandent à
    révoquer ce droit :

    </p></div>

```sql
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
```

<div class="pgContent"><p>

    Le premier <span class="quote">« <span class="quote">public</span> »</span> est le schéma, le second
    <span class="quote">« <span class="quote">public</span> »</span> signifie <span class="quote">« <span class="quote">tout utilisateur</span> »</span>. Dans le
    premier cas, c'est un identifiant, dans le second, un mot-clé, d'où la
    casse différente. (Se reporter aux règles de la <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-IDENTIFIERS" title="4.1.1. identificateurs et mots-clés">Section 4.1.1</a>.)
   </p></div>

### 5\.10\.5\. Le schéma du catalogue système { id="DDL-SCHEMAS-CATALOG" }

<div class="pgContent"><a id="id-1.5.4.12.11.2" class="indexterm"></a><p>
    En plus du schéma <code class="literal">public</code> et de ceux créés par les
    utilisateurs, chaque base de données contient un schéma
    <code class="literal">pg_catalog</code>. Celui-ci contient les tables système et
    tous les types de données, fonctions et opérateurs intégrés.
    <code class="literal">pg_catalog</code> est toujours dans le chemin de recherche.
    S'il n'est pas nommé explicitement dans le chemin, il est parcouru
    implicitement <span class="emphasis"><em>avant</em></span> le parcours des schémas du
    chemin. Cela garantit que les noms internes sont toujours accessibles. En
    revanche, <code class="literal">pg_catalog</code> peut être explicitement placé à
    la fin si les noms utilisateur doivent surcharger les noms internes.
   </p><p>
    Comme les noms des catalogues système commencent par
    <code class="literal">pg_</code>, il est préférable d'éviter d'utiliser de tels
    noms pour se prémunir d'éventuels conflits si une version ultérieure
    devait définir une table système qui porte le même nom que la table
    créée. (Le chemin de recherche par défaut implique qu'une référence non
    qualifiée à cette table pointe sur la table système). Les tables système
    continueront de suivre la convention qui leur impose des noms préfixés
    par <code class="literal">pg_</code>. Il n'y a donc pas de conflit possible avec
    des noms de table utilisateur non qualifiés, sous réserve que les
    utilisateurs évitent le préfixe <code class="literal">pg_</code>.
   </p></div>

### 5\.10\.6\. Utilisation { id="DDL-SCHEMAS-PATTERNS" }

<div class="pgContent"><p>
    Les schémas peuvent être utilisés de différentes façons pour organiser les
    données. Un <em class="firstterm">modèle d'utilisation de schéma
    sécurisé</em> empêche tous les utilisateurs pour lesquels nous
    n'avons pas confiance de modifier le comportement des requêtes des autres
    utilisateurs. Quand une base de données n'utilise pas de modèle
    d'utilisation de schéma sécurisé, les utilisateurs souhaitant interroger
    cette base de données en toute sécurité devront prendre des mesures de
    protection au début de chaque session. Plus précisément, ils
    commenceraient chaque session par la configuration du paramètre
    <code class="varname">search_path</code> en une chaîne vide ou en supprimant de
    leur <code class="varname">search_path</code> les schémas accessibles en écriture
    par des utilisateurs standards. Il existe quelques modèles d'utilisation
    facilement pris en charge par la configuration par défaut :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Contraindre les utilisateurs à de schémas privés. Pour implémenter cela,
       assurez-vous tout d'abord que les schémas n'ont pas le droit
       <code class="literal">CREATE</code> pour public. Ensuite, pour chaque utilisateur
       devant créer des objets permanents, créez un schéma de même nom que
       l'utilisateur, par exemple <code class="literal">CREATE SCHEMA alice AUTHORIZATION
       alice</code>. (Rappelez-vous que le chemin de recherche par défaut
       commence avec <code class="literal">$user</code>, ce qui est remplacé par le nom de
       l'utilisateur. De ce fait, si chaque utilisateur a un schéma séparé, ils
       accèdent à leur schéma par défaut.) Cette méthode est une méthode
       d'utilisation de schéma sécurisé sauf si un utilisateur malin est le
       propriétaire de la base de données ou dispose de l'attribut
       <code class="literal">ADMIN OPTION</code> sur un rôle adéquat, auquel cas aucun
       modèle d'utilisation de schéma sécurisé n'existe.
      </p><p>
       Avec <span class="productname">PostgreSQL</span> 15 et les versions suivantes,
       la configuration par défaut accepte cette méthode d'utilisation. Dans les
       versions précédentes, ou lors de l'utilisation d'une base de donnée mise
       à jour d'une version précédente, vous aurez besoin de supprimer
       l'attribut <code class="literal">CREATE</code> sur public à partir du schéma
       <code class="literal">public</code> (lancez <code class="literal">REVOKE CREATE ON SCHEMA public
       FROM PUBLIC</code>). Puis considérez la réalisation d'un audit du
       schéma <code class="literal">public</code> pour des objets nommés comme les objets
       du schéma <code class="literal">pg_catalog</code>.
      </p></li><li class="listitem"><p>
       Supprimer le schéma public du chemin de recherche par défaut, en
       modifiant le fichier  <a class="link" href="config-setting.html#CONFIG-SETTING-CONFIGURATION-FILE" title="19.1.2. Interaction avec les paramètres via le fichier de configuration"><code class="filename">postgresql.conf</code></a>
       ou en exécutant <code class="literal">ALTER ROLE ALL SET search_path =
       "$user"</code>. Puis donnez les droits pour créer des objets dans le
       schéma public.  Seuls les noms qualifiés choisiront des objets du schéma
       public.  Bien que les références de table qualifiées soient correctes,
       les appels aux fonctions dans le schéma public <a class="link" href="typeconv-func.html" title="10.3. Fonctions">seront dangereux ou peu fiables</a>.  Si vous
       créez des fonctions ou des extensions dans le schéma public, utilisez le
       premier modèle à la place. Sinon, tout comme le premier modèle, c'est
       sécurisé sauf si un utilisateur non fiable est le propriétaire de la base
       de données ou s'est vu donné <code class="literal">ADMIN OPTION</code> sur
       un rôle adéquat.
      </p></li><li class="listitem"><p>
       Conserver le chemin de recherche par défaut, et donner les droits de
       création sur le schéma public. Tous les utilisateurs ont accès au
       schéma public implicitement. Ceci simule la situation où les schémas
       ne sont pas du tout disponibles, réalisant ainsi une transition en
       douceur vers un monde qui ne connait pas les schémas. Néanmoins, ceci
       ne sera jamais un modèle sécurisé. C'est uniquement acceptable si la
       base de données ne contient qu'un seul utilisateur ou quelques
       utilisateurs qui se font mutuellement confiance. Dans les bases mises
       à jour à partir de <span class="productname">PostgreSQL</span> 14 ou
       antérieures, c'est le comportement par défaut.
      </p></li></ul></div><p>
   </p><p>
    Pour chaque méthode, pour installer des applications partagées
    (tables utilisées par tout le monde, fonctions supplémentaires fournies
    par des tiers, etc.), placez-les dans des schémas séparés. N'oubliez pas
    d'accorder les droits appropriés pour permettre aux autres utilisateurs
    d'y accéder. Les utilisateurs peuvent ensuite faire référence à ces
    objets supplémentaires en les qualifiant avec le nom du schéma, ou bien
    ils peuvent placer les schémas supplémentaires dans leur chemin de
    recherche, suivant leur préférence.
   </p></div>

### 5\.10\.7\. Portabilité { id="DDL-SCHEMAS-PORTABILITY" }

<div class="pgContent"><p>
    Dans le standard SQL, la notion d'objets d'un même schéma appartenant à
    des utilisateurs différents n'existe pas. De plus, certaines
    implantations ne permettent pas de créer des schémas de nom différent de
    celui de leur propriétaire. En fait, les concepts de schéma et
    d'utilisateur sont presque équivalents dans un système de base de données
    qui n'implante que le support basique des schémas tel que spécifié dans
    le standard. De ce fait, beaucoup d'utilisateurs considèrent les noms
    qualifiés comme correspondant en réalité à
    <code class="literal"><em class="replaceable"><code>utilisateur</code></em>.<em class="replaceable"><code>table</code></em></code>.
    C'est comme cela que <span class="productname">PostgreSQL</span> se comporte si
    un schéma utilisateur est créé pour chaque utilisateur.
   </p><p>
    Le concept de schéma <code class="literal">public</code> n'existe pas non plus dans
    le standard SQL. Pour plus de conformité au standard, le schéma
    <code class="literal">public</code> ne devrait pas être utilisé.
   </p><p>
    Certains systèmes de bases de données n'implantent pas du tout les
    schémas, ou fournissent le support de
    <span class="foreignphrase"><em class="foreignphrase">namespace</em></span> en autorisant (peut-être de
    façon limitée) l'accès inter-bases de données. Dans ce cas, la
    portabilité maximale est obtenue en n'utilisant pas les schémas.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ddl-rowsecurity.html" title="5.9. Politiques de sécurité niveau ligne"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.9. Politiques de sécurité niveau ligne</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ddl-schemas.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-inherit.html" title="5.11. L&#x27;héritage">5.11. L&#x27;héritage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/ddl-schemas.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ddl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
