---
title: "CREATE VIEW"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE VIEW</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createview.html">18</a> / <strong>17</strong> / <a href="../16/sql-createview.html">16</a> / <a href="../15/sql-createview.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createusermapping.html" title="CREATE USER MAPPING"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE USER MAPPING</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-deallocate.html" title="DEALLOCATE">DEALLOCATE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATEVIEW"></a><div class="titlepage"></div><a id="id-1.9.3.97.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE VIEW</span>

<div class="pgContent"><p>CREATE VIEW — Définir une vue</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE [ OR REPLACE ] [ TEMP | TEMPORARY ] [ RECURSIVE ] VIEW <em class="replaceable"><code>nom</code></em> [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) ]
    [ WITH ( <em class="replaceable"><code>nom_option_vue</code></em> [= <em class="replaceable"><code>valeur_option_vue</code></em>] [, ... ] ) ]
    AS <em class="replaceable"><code>requête</code></em>
    [ WITH [ CASCADED | LOCAL ] CHECK OPTION ]</pre></div>

## Description { id="id-1.9.3.97.5" }

<div class="pgContent"><p>
   <code class="command">CREATE VIEW</code> définit une vue d'après une requête. La
   vue n'est pas matérialisée physiquement. Au lieu de cela, la requête
   est lancée chaque fois qu'une vue est utilisée dans une requête.
  </p><p>
   <code class="command">CREATE OR REPLACE VIEW</code> a la même finalité, mais
   si une vue du même nom existe déjà, elle est remplacée. La nouvelle requête
   doit générer les mêmes colonnes que celles de l'ancienne requête (c-est-à-dire
   les mêmes noms de colonnes dans le même ordre avec les mêmes types de données).
   Par contre, elle peut ajouter des colonnes supplémentaires en fin de liste.
   Les traitements qui donnent les colonnes en sortie pourraient être complètement
   différents.
  </p><p>
   Si un nom de schéma est donné (par exemple
   <code class="literal">CREATE VIEW monschema.mavue ...</code>),
   alors la vue est créée dans ce schéma.
   Dans le cas contraire, elle est créée dans le schéma courant. Les vues
   temporaires existent dans un schéma spécial. Il n'est donc pas nécessaire
   de fournir de schéma pour les vues temporaires. Le
   nom de la vue doit être différent du nom de toute autre relation (table, séquence,
   index, vue, vue matérialisée ou table distante) du même schéma.
  </p></div>

## Paramètres { id="id-1.9.3.97.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TEMPORARY</code> ou <code class="literal">TEMP</code></span></dt><dd><p>
      La vue est temporaire. Les vues temporaires sont automatiquement supprimées
	  en fin de session. Les relations permanentes qui portent le même nom ne sont plus
      visibles pour la session tant que la vue temporaire existe, sauf
      s'il y est fait référence avec le nom du schéma.
     </p><p>
      Si l'une des tables référencées par la vue est temporaire, la vue est alors elle-aussi
      temporaire (que <code class="literal">TEMPORARY</code> soit spécifié ou non).
     </p></dd><dt><span class="term"><code class="literal">RECURSIVE</code>
      <a id="id-1.9.3.97.6.2.2.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Crée une vue récursive. La syntaxe
</p><pre class="synopsis">
CREATE RECURSIVE VIEW [ <em class="replaceable"><code>schéma</code></em> . ] <em class="replaceable"><code>nom</code></em> (<em class="replaceable"><code>colonnes</code></em>) AS SELECT <em class="replaceable"><code>...</code></em>;
  </pre><p>
  est équivalente à
  </p><pre class="synopsis">
CREATE VIEW [ <em class="replaceable"><code>schéma</code></em> . ] <em class="replaceable"><code>nom</code></em> AS WITH RECURSIVE <em class="replaceable"><code>nom</code></em> (<em class="replaceable"><code>colonnes</code></em>) AS (SELECT <em class="replaceable"><code>...</code></em>) SELECT <em class="replaceable"><code>colonne</code></em> FROM <em class="replaceable"><code>nom</code></em>;
  </pre><p>
  Une liste de noms de colonne doit être spécifiée pour la vue récursive.
 </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
  Le nom de la vue à créer (éventuellement qualifié du nom du schéma).
 </p></dd><dt><span class="term"><em class="replaceable"><code>nom de colonne</code></em></span></dt><dd><p>
  Une liste optionnelle de noms à utiliser pour les colonnes de la vue.
  Si elle n'est pas donnée, le nom des colonnes est déduit de la requête.
 </p></dd><dt><span class="term"><code class="literal">WITH ( <em class="replaceable"><code>nom de l'option de vue</code></em> [= <em class="replaceable"><code>valeur de l'option</code></em>] [, ... ] )</code></span></dt><dd><p>
  Cette clause spécifie des paramètres optionnels pour une vue. Les
  paramètres supportés sont les suivants :

  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">check_option</code> (<code class="type">enum</code>)</span></dt><dd><p>
      Ce paramètre peut avoir soit <code class="literal">local</code> soit
      <code class="literal">cascaded</code>, et est l'équivalent de spécifier
      <code class="literal">WITH [ CASCADED | LOCAL ] CHECK OPTION</code> (voir
      ci-dessous).
     </p></dd><dt><span class="term"><code class="literal">security_barrier</code> (<code class="type">boolean</code>)</span></dt><dd><p>
      Ceci doit être utilisé si la vue a pour but de fournir une sécurité
      au niveau ligne. Voir <a class="xref" href="rules-privileges.html" title="39.5. Règles et droits">Section 39.5</a> pour plus
      de détails.
     </p></dd><dt><span class="term"><code class="literal">security_invoker</code> (<code class="type">boolean</code>)</span></dt><dd><p>
      Cette option fait que les relations de base sous-jacentes soient vérifiées
      par rapport aux droits de l'utilisateur de la base, plutôt que par rapport
      à son créateur. Voir les notes ci-dessous pour plus de détails.
     </p></dd></dl></div><p>

  Toutes les options ci-dessous peuvent être modifiées sur les vues existantes
  en utilisant <a class="link" href="sql-alterview.html" title="ALTER VIEW"><code class="command">ALTER VIEW</code></a>.
 </p></dd><dt><span class="term"><em class="replaceable"><code>requête</code></em></span></dt><dd><p>
  Une commande <a class="link" href="sql-select.html" title="SELECT"><code class="command">SELECT</code></a> ou
  <a class="link" href="sql-values.html" title="VALUES"><code class="command">VALUES</code></a> qui fournira
  les colonnes et lignes de la vue.
 </p></dd><dt><span class="term"><code class="literal">WITH [ CASCADED | LOCAL ] CHECK OPTION</code>
 <a id="id-1.9.3.97.6.2.7.1.2" class="indexterm"></a>
 <a id="id-1.9.3.97.6.2.7.1.3" class="indexterm"></a></span></dt><dd><p>
  Cette option contrôle le comportement des vues automatiquement modifiables.
  Quand cette option est spécifiée, les commandes <code class="command">INSERT</code>,
  <code class="command">UPDATE</code> et <code class="command">MERGE</code> sur la vue seront
  vérifiées pour s'assurer que
  les nouvelles lignes satisfont la condition définie dans la vue (autrement
  dit, les nouvelles lignes sont vérifiées pour s'assurer qu'elles sont
  visibles par la vue). Dans le cas contraire, la mise à jour est rejetée.
  Si l'option <code class="literal">CHECK OPTION</code> n'est pas indiquée, les commandes
  <code class="command">INSERT</code>, <code class="command">UPDATE</code> et <code class="command">MERGE</code>
  sur la vue sont
  autorisées à créer des lignes qui ne sont pas visibles avec la vue. Les
  options de vérification suivantes sont supportées :

  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">LOCAL</code></span></dt><dd><p>
      Les nouvelles lignes sont seulement vérifiées avec les conditions
      définies directement dans la vue. Toute condition définie dans les
      relations sous-jacentes ne sont pas vérifiées (sauf si elles disposent
      elles-même de l'option <code class="literal">CHECK OPTION</code>).
     </p></dd><dt><span class="term"><code class="literal">CASCADED</code></span></dt><dd><p>
      Les nouvelles lignes sont vérifiées avec les conditions de la vue et
      de toutes les relations sous-jacentes. Si l'option <code class="literal">CHECK
       OPTION</code> est précisée, et que ni <code class="literal">LOCAL</code> ni
      <code class="literal">CASCADED</code> ne le sont, alors
      <code class="literal">CASCADED</code> est supposé.
     </p></dd></dl></div><p>
 </p><p>
  L'option <code class="literal">CHECK OPTION</code> ne peut pas être utilisé dans les
  vues <code class="literal">RECURSIVE</code>.
 </p><p>
  Il faut noter que l'option <code class="literal">CHECK OPTION</code> est seulement
  acceptée sur les vues qui sont automatiquement modifiables, et n'ont pas
  de triggers <code class="literal">INSTEAD OF</code> ou de règles
  <code class="literal">INSTEAD</code>. Si une vue modifiable automatiquement est
  définie au-dessus d'une vue de base qui dispose de triggers
  <code class="literal">INSTEAD OF</code>, alors l'option <code class="literal">LOCAL CHECK
   OPTION</code> peut être utilisé pour vérifier les conditions de la
  vue automatiquement modifiable mais les conditions de la vue de base
  comprenant des triggers <code class="literal">INSTEAD OF</code> ne seront pas
  vérifiées (une option de vérification en cascade ne continuera pas après
  vue avec trigger et toute option de vérification définie directement sur
  une vue automatiquement modifiable sera ignorée). Si la vue ou une des
  relations sous-jacentes a une règle <code class="literal">INSTEAD</code> qui cause
  la réécriture des commandes <code class="command">INSERT</code> ou
  <code class="command">UPDATE</code>, alors toutes les options de vérification
  seront ignorées dans la requête réécrite, ainsi que toutes les
  vérifications provenant de vues automatiquement modifiables définies au
  niveau haut d'une relation avec la règle <code class="literal">INSTEAD</code>.
  <code class="command">MERGE</code> n'est pas accepté si la vue ou une de ses
  relations de base ont des règles.
 </p></dd></dl></div></div>

## Notes { id="id-1.9.3.97.7" }

<div class="pgContent"><p>
L'instruction <a class="link" href="sql-dropview.html" title="DROP VIEW"><code class="command">DROP VIEW</code></a>
est utilisée pour supprimer les vues.
</p><p>
Il est important de s'assurer que le nom et le type des colonnes de la vue
correspondent à ce qui est souhaité. Ainsi :
</p></div>

```sql
CREATE VIEW vista AS SELECT 'Hello World';
```

<div class="pgContent"><p>
est une mauvaise façon de procéder car le nom de la colonne vaudra par
défaut<code class="literal">?column?</code>; de plus, le type de donnée de la colonne vaudra par défaut
<code class="type">text</code>, ce qui pourrait ne pas être ce que vous voulez.  Un
meilleur style pour une chaîne litérale dans le résultat d'une vue est
quelque chose comme :
</p></div>

```sql
CREATE VIEW vista AS SELECT text 'Hello World' AS hello;
```

<div class="pgContent"><p>
</p><p>
    Par défaut, l'accès aux relations de base sous-jacentes est déterminée par
    les droits du propriétaire de la vue. Dans certains cas, ceci peut être
    utilisé pour fournir des accès sécurisé et restreint aux tables
    sous-jacentes. Néanmoins, les vues ne sont pas toutes sécurisées contre des
    accès inattendus ; voir <a class="xref" href="rules-privileges.html" title="39.5. Règles et droits">Section 39.5</a> pour plus de
    détails.
   </p><p>
    Si la propriété <code class="literal">security_invoker</code> de la vue est configurée
    à <code class="literal">true</code>, l'accès aux relations de base sous-jacentes est
    déterminée par les droits de l'utilisateur exécutant la requête, plutôt que
    par ceux de son propriétaire.  De ce fait, l'utilisateur d'une vue
    <span class="foreignphrase"><em class="foreignphrase">security invoker</em></span> doit avoir les droits
    adéquats sur la vue et sur les relations de base sous-jacentes.
   </p><p>
    Si une des relations de base sous-jacentes est une vue
    <span class="foreignphrase"><em class="foreignphrase">security invoker</em></span>, elle sera traitée comme si
    elle avait été accédée directement depuis la requête originale.  De ce fait,
    une vue <span class="foreignphrase"><em class="foreignphrase">security invoker</em></span> vérifiera toujours
    ses relations de base sous-jacentes en utilisant les droits de l'utilisateur
    courant, même si elle est accédée à partir d'une vue sans propriété
    <code class="literal">security_invoker</code>.
   </p><p>
    Si une des relations de base sous-jacentes dispose de l'activation de la
    <a class="link" href="ddl-rowsecurity.html" title="5.9. Politiques de sécurité niveau ligne">sécurité niveau ligne</a>, alors, par
    défaut, les politiques de sécurité niveau ligne du propriétaire de la vue
    sont appliquées, et l'accès à toute relation supplémentaire auquel ces
    politiques font références est déterminé par les droits du propriétaire de
    la vue. Néanmoins, si l'option <code class="literal">security_invoker</code> de la vue
    est configurée à <code class="literal">true</code>, alors les politiques et les droits
    de l'utilisateur invoqué sont utilisés à la place, comme si les relations de
    base avaient été référencées directement à partir de la requête utilisant la
    vue.
   </p><p>
    Les fonctions appelées dans la vue sont traitées de la même façon que si
    elles avaient été appelées directement à partir de la requête utilisant la
    vue.  De ce fait, l'utilisateur d'une vue doit avoir les droits pour appeler
    toutes les fonctions utilisées par la vue. Les fonctions dans la vue sont
    exécutées avec les droits de l'utilisateur exécutant la requête ou le
    propriétaire de la fonction, suivant si les fonctions sont définies comme
    <code class="literal">SECURITY INVOKER</code> ou <code class="literal">SECURITY DEFINER</code>.
    Par exemple, appeler <code class="literal">CURRENT_USER</code> directement dans une
    vue renverra toujours l'utilisateur appelant, et non pas le propriétaire de
    la vue. Ceci n'est pas affecté par la configuration
    <code class="literal">security_invoker</code>, et donc une vue pour laquelle
    <code class="literal">security_invoker</code> est configurée à
    <code class="literal">false</code> n'est <span class="emphasis"><em>pas</em></span> équivalent à une
    fonction <code class="literal">SECURITY DEFINER</code> et ces concepts ne doivent pas
    être confondus.
   </p><p>
    L'utilisateur créant et remplaçant une vue doit avoir les droits
    <code class="literal">USAGE</code> sur tout schéma référencé dans la requête de la
    vue, pour rechercher les objets référencés dans ces schémas. Néanmoins,
    notez que cette recherche survient seulement quand la vue est créée ou
    remplacée. De ce fait, l'utilisateur de la vue a uniquement besoin du droit
    <code class="literal">USAGE</code> sur le schéma contenant la vue, pas sur les schémas
    référencés dans la requête de la vue, y compris pour une vue
    <span class="foreignphrase"><em class="foreignphrase">security invoker</em></span>.
   </p><p>

    Quand <code class="command">CREATE OR REPLACE VIEW</code> est utilisé sur une vue
    existante, seuls la règle SELECT définissant la vue, plus tout paramètre
    <code class="literal">WITH ( ... )</code> et ses <code class="literal">CHECK OPTION</code> sont
    modifiés.  Les autres propriétés, comme les droits, le propriétaire et les
    règles autres que le SELECT, ne sont pas modifiées. Vous devez être le
    propriétaire de la vue pour la remplacer (ceci incluant aussi les membres du
    rôle propriétaire).

   </p></div>

### Vues modifiables { id="SQL-CREATEVIEW-UPDATABLE-VIEWS" }

<div class="pgContent"><a id="id-1.9.3.97.7.11.2" class="indexterm"></a><p>
Les vues simples sont automatiquement modifiables : le système autorise
l'utilisation des commandes <code class="command">INSERT</code>,
<code class="command">UPDATE</code>, <code class="command">DELETE</code> et
<code class="command">MERGE</code> sur les vues comme
sur les tables. Une vue est modifiable automatiquement si elle satisfait les
conditions suivantes :

</p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
   La vue doit avoir exactement une entrée (une table ou une autre vue
   modifiable) dans la liste <code class="literal">FROM</code>.
  </p></li><li class="listitem"><p>
   La définition de la vue ne doit pas contenir de clauses
   <code class="literal">WITH</code>, <code class="literal">DISTINCT</code>, <code class="literal">GROUP
    BY</code>, <code class="literal">HAVING</code>, <code class="literal">LIMIT</code> ou
   <code class="literal">OFFSET</code> au niveau le plus haut.
  </p></li><li class="listitem"><p>
   La définition de la vue ne doit pas contenir d'opérations sur des
   ensembles (<code class="literal">UNION</code>, <code class="literal">INTERSECT</code> ou
   <code class="literal">EXCEPT</code>) au niveau le plus haut.
  </p></li><li class="listitem"><p>
   La liste de sélection de la vue ne doit pas contenir d'agrégats, de
   fonctions de fenêtrage ou de fonctions renvoyant des ensembles de
   lignes.
  </p></li></ul></div><p>
</p><p>
Une vue à mise à jour automatique peut contenir un mélange de colonnes
modifiables et non modifiables. Une colonne est modifiable si elle est
une référence simple à une colonne modifiable de la relation sous-jacente.
Dans le cas contraire, la colonne est en lecture seule et une erreur sera
levée si une instruction <code class="command">INSERT</code>,
<code class="command">UPDATE</code> ou <code class="command">MERGE</code> tente d'assigner
une valeur à cette colonne.
</p><p>
Si la vue est modifiable automatiquement, le système convertira automatiquement
toute commande <code class="command">INSERT</code>, <code class="command">UPDATE</code>,
<code class="command">DELETE</code> ou <code class="command">MERGE</code> sur la vue dans la commande
correspondante sur la
relation sous-jacente. Les requêtes <code class="command">INSERT</code> qui ont une
clause <code class="literal">ON CONFLICT UPDATE</code> sont supportées.
</p><p>
Si une vue modifiable automatiquement contient une condition
<code class="literal">WHERE</code>, la condition restreint les lignes modifiables
dans la relation de base par une commande <code class="command">UPDATE</code>,
<code class="command">DELETE</code> et <code class="command">MERGE</code>. Néanmoins, un
<code class="command">UPDATE</code> ou un <code class="command">MERGE</code> peut
modifier une ligne qui ne satisfait plus la condition
<code class="literal">WHERE</code>, et du coup qui n'est plus visible par la vue.
De la même façon, une commande <code class="command">INSERT</code> ou
<code class="command">MERGE</code> peut insérer des
lignes dans la relation de base qui ne satisfont par la condition
<code class="literal">WHERE</code> et qui, du coup, ne sont pas visibles via la vue
(<code class="literal">ON CONFLICT UPDATE</code> pourrait aussi impacter une ligne non
visible au travers de la vue).
La clause <code class="literal">CHECK OPTION</code> peut être utilisée pour empêcher
que les commandes <code class="command">INSERT</code>, <code class="command">UPDATE</code> et
<code class="command">MERGE</code>
créent de telles lignes qui ne sont pas visibles au travers de la vue.
</p><p>
Si une vue modifiable automatiquement est marquée avec la propriété
<code class="literal">security_barrier</code>, alors toutes les conditions de
la clause <code class="literal">WHERE</code> (et toutes les conditions utilisant des
opérateurs marqués <code class="literal">LEAKPROOF</code>) seront toujours évaluées
avant les conditions ajoutées par l'utilisateur de la vue. Voir <a class="xref" href="rules-privileges.html" title="39.5. Règles et droits">Section 39.5</a> pour les détails complets. Notez qu'à cause de
ce comportement, les lignes qui ne sont pas renvoyées (parce qu'elles ne
satisfont pas les conditions de la clause <code class="literal">WHERE</code> de
l'utilisateur) pourraient quand même se trouver bloquées.
<code class="command">EXPLAIN</code> peut être utilisé pour voir les conditions
appliquées au niveau de la relation (pas de verrou des lignes dans ce cas)
et celles qui ne le sont pas.
</p><p>
Une vue plus complexe qui ne satisfait par toutes les conditions ci-dessus
est par défaut en lecture seule : le système ne permettra ni
<code class="command">INSERT</code>, ni <code class="command">UPDATE</code> ni
<code class="command">DELETE</code> ni <code class="command">MERGE</code> sur la vue. Vous pouvez
obtenir le même effet
qu'une vue modifiable en créant des triggers <code class="literal">INSTEAD OF</code>
sur la vue. Ces triggers doivent convertir l'insertion, ... tentée sur la
vue par l'action appropriée sur les autres tables. Pour plus d'informations,
voir <a class="xref" href="sql-createtrigger.html" title="CREATE TRIGGER"><span class="refentrytitle">CREATE TRIGGER</span></a>. Une autre possibilité revient à
créer des règles (voir <a class="xref" href="sql-createrule.html" title="CREATE RULE"><span class="refentrytitle">CREATE RULE</span></a>). Cependant, en
pratique, les triggers sont plus simples à comprendre et à utiliser
correctement. De plus, notez que <code class="command">MERGE</code> n'est pas
accepté sur les relations qui ont des règles.
</p><p>
Notez que l'utilisateur réalisant l'insertion, la mise à jour ou la
suppression sur la vue doit avoir les droits correspondants sur la vue. De
plus, par défaut, le propriétaire de la vue doit avoir les droits correspondants sur
les relations sous-jacentes mais l'utilisateur réalisant la mise à jour
n'a pas besoin de droits sur les relations sous-jacentes (voir
<a class="xref" href="rules-privileges.html" title="39.5. Règles et droits">Section 39.5</a>). Néanmoins, si l'option
<code class="literal">security_invoker</code> de la vue est configurée à <code class="literal">true</code>,
l'utilisateur réalisant la mise à jour, plutôt que celui qui a créé la vue, doit avoir
les droits adéquats sur les relations de base sous-jacentes.
</p></div>

## Exemples { id="id-1.9.3.97.8" }

<div class="pgContent"><p>
Créer une vue composée des comédies :

</p></div>

```sql
CREATE VIEW comedies AS
    SELECT *
    FROM films
    WHERE genre = 'Comédie';
```

<div class="pgContent"><p>
Cette requête crée une vue contenant les colonnes de la table
<code class="literal">film</code> au moment de la création de la vue. Bien que l'étoile
(<code class="literal">*</code>) soit utilisée pour créer la vue, les colonnes
ajoutées par la suite à la table <code class="literal">film</code> ne feront pas
partie de la vue.
</p><p>
Créer une vue avec l'option <code class="literal">LOCAL CHECK OPTION</code> :

</p></div>

```sql
CREATE VIEW comedies_universelles AS
    SELECT *
    FROM comedies
    WHERE classification = 'U'
    WITH LOCAL CHECK OPTION;
```

<div class="pgContent"><p>
Ceci créera une vue basée sur la vue <code class="literal">comedies</code>, ne montrant
que les films pour lesquels <code class="literal">kind = 'Comedy'</code> et
<code class="literal">classification = 'U'</code>. Toute tentative d'<code class="command">INSERT</code>
ou d'<code class="command">UPDATE</code> d'une ligne dans la vue sera rejeté si la
nouvelle ligne ne correspond pas à <code class="literal">classification = 'U'</code>,
mais le type du film (colonne <code class="literal">genre</code>) ne sera pas vérifié.
</p><p>
Créer une vue avec <code class="literal">CASCADED CHECK OPTION</code> :

</p></div>

```sql
CREATE VIEW pg_comedies AS
    SELECT *
    FROM comedies
    WHERE classification = 'PG'
    WITH CASCADED CHECK OPTION;
```

<div class="pgContent"><p>
Ceci créera une vue qui vérifie les colonnes <code class="literal">kind</code> et
<code class="literal">classification</code> de chaque nouvelle ligne.
</p><p>
Créer une vue avec un ensemble de colonnes modifiables et non
modifiables :

</p></div>

```sql
CREATE VIEW comedies AS
    SELECT f.*,
           code_pays_a_nom(f.code_pays) AS pays,
           (SELECT avg(r.score)
            FROM utilisateurs_score r
            WHERE r.film_id = f.id) AS score_moyen
    FROM films f
    WHERE f.genre = 'Comedy';
```

<div class="pgContent"><p>
Cette vue supportera les commandes <code class="command">INSERT</code>,
<code class="command">UPDATE</code> et <code class="command">DELETE</code>. Toutes les colonnes
de la table <code class="literal">films</code> seront modifiables, alors que les
colonnes calculées, <code class="literal">pays</code> et <code class="literal">score_moyen</code>
seront en lecture seule.
</p><p>
Créer une vue récursive consistant en des nombres 1 à 100 :
</p></div>

```sql
CREATE RECURSIVE VIEW public.nums_1_100 (n) AS
    VALUES (1)
UNION ALL
    SELECT n+1 FROM nums_1_100 WHERE n < 100;
```

<div class="pgContent"><p>
Notez que, bien que le nom de la vue récursive est qualifié du schéma dans
cette commande <code class="command">CREATE</code>, sa propre référence interne n'est
pas qualifiée du schéma. Ceci est dû au fait que le nom, implicitement
créé, de la CTE ne peut pas être qualifié d'un schéma.
</p></div>

## Compatibilité { id="id-1.9.3.97.9" }

<div class="pgContent"><p>
Le standard SQL spécifie quelques possibilités supplémentaires pour
l'instruction <code class="command">CREATE VIEW</code> :
</p><pre class="synopsis">CREATE VIEW <em class="replaceable"><code>nom</code></em> [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) ]
    AS <em class="replaceable"><code>requête</code></em>
    [ WITH [ CASCADED | LOCAL ] CHECK OPTION ]
</pre><p>
</p><p>
<code class="command">CREATE OR REPLACE VIEW</code> est une extension
<span class="productname">PostgreSQL</span>, tout comme le concept de vue temporaire.
La clause <code class="literal">WITH ( ... )</code> est aussi une extension, comme le
sont les vues avec barrière de sécurité et les vues <span class="foreignphrase"><em class="foreignphrase">
security invoker</em></span>.
</p></div>

## Voir aussi { id="id-1.9.3.97.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterview.html" title="ALTER VIEW"><span class="refentrytitle">ALTER VIEW</span></a>, <a class="xref" href="sql-dropview.html" title="DROP VIEW"><span class="refentrytitle">DROP VIEW</span></a>, <a class="xref" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW"><span class="refentrytitle">CREATE MATERIALIZED VIEW</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createusermapping.html" title="CREATE USER MAPPING"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE USER MAPPING</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-deallocate.html" title="DEALLOCATE">DEALLOCATE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-createview.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_view.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
