---
title: "CREATE OPERATOR CLASS"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE OPERATOR CLASS</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createopclass.html">18</a> / <a href="../17/sql-createopclass.html">17</a> / <strong>16</strong> / <a href="../15/sql-createopclass.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createoperator.html" title="CREATE OPERATOR"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE OPERATOR</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-createopclass.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createopfamily.html" title="CREATE OPERATOR FAMILY">CREATE OPERATOR FAMILY <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATEOPCLASS"></a><div class="titlepage"></div><a id="id-1.9.3.73.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE OPERATOR CLASS</span>

<div class="pgContent"><p>CREATE OPERATOR CLASS — Définir une nouvelle classe d'opérateurs</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE OPERATOR CLASS <em class="replaceable"><code>nom</code></em> [ DEFAULT ] FOR TYPE <em class="replaceable"><code>type_donnee</code></em>
  USING <em class="replaceable"><code>methode_indexage</code></em> [ FAMILY <em class="replaceable"><code>nom_famille</code></em> ] AS
  {  OPERATOR <em class="replaceable"><code>numero_strategie</code></em> <em class="replaceable"><code>nom_operateur</code></em> [ ( <em class="replaceable"><code>type_op</code></em>, <em class="replaceable"><code>type_op</code></em> ) ] [ FOR SEARCH | FOR ORDER BY <em class="replaceable"><code>nom_famille_tri</code></em> ]
  | FUNCTION <em class="replaceable"><code>numero_support</code></em> [ ( <em class="replaceable"><code>type_op</code></em> [ , <em class="replaceable"><code>type_op</code></em> ] ) ] <em class="replaceable"><code>nom_fonction</code></em> ( <em class="replaceable"><code>type_argument</code></em> [, ...] )
   | STORAGE <em class="replaceable"><code>type_stockage</code></em>
  } [, ... ]
  </pre></div>

## Description { id="id-1.9.3.73.5" }

<div class="pgContent"><p>
   <code class="command">CREATE OPERATOR CLASS</code> crée une nouvelle classe
   d'opérateur. Une classe d'opérateurs définit la façon dont un type de
   données particulier peut être utilisé avec un index. La classe d'opérateurs spécifie
   le rôle particulier ou la <span class="quote">« <span class="quote">stratégie</span> »</span> que jouent certains opérateurs
   pour ce type de données et cette méthode d'indexation. La
   classe d'opérateurs spécifie aussi les fonctions de support à
   utiliser par la méthode d'indexation quand la classe d'opérateurs est
   sélectionnée pour une colonne d'index. Tous les opérateurs et fonctions
   utilisés par une classe d'opérateurs doivent être définis avant la création de
   la classe d'opérateurs.
  </p><p>
   Si un nom de schéma est donné, la classe d'opérateurs est créée dans le
   schéma spécifié. Sinon, elle est créée dans le schéma courant. Deux classes
   d'opérateur ne peuvent avoir le même nom que s'ils concernent des méthodes
   d'indexation différentes.
  </p><p>
   L'utilisateur qui définit une classe d'opérateurs en devient propriétaire.
   Actuellement, le créateur doit être superutilisateur. Cette restriction
   existe parce qu'une définition erronée d'une classe d'opérateurs peut
   gêner le serveur, voire causer un arrêt brutal de celui-ci.
  </p><p>
   Actuellement, <code class="command">CREATE OPERATOR CLASS</code> ne vérifie pas si la
   définition de la classe d'opérateurs inclut tous les opérateurs et fonctions
   requis par la méthode d'indexation. Il ne vérifie pas non plus si les
   opérateurs et les fonctions forment un ensemble cohérent. Il est de la
   responsabilité de l'utilisateur de définir une classe d'opérateurs valide.
  </p><p>
   Les classes d'opérateurs en relation peuvent être groupées dans des
   <em class="firstterm">familles d'opérateurs</em>. Pour ajouter une nouvelle
   classe d'opérateurs à une famille existante, indiquez l'option
   <code class="literal">FAMILY</code> dans <code class="command">CREATE OPERATOR
    CLASS</code>. Sans cette option, la nouvelle classe est placée dans une
   famille de même nom (créant la famille si elle n'existe pas).
  </p><p>
   <a class="xref" href="xindex.html" title="38.16. Interfacer des extensions d'index">Section 38.16</a> fournit de plus amples informations.
  </p></div>

## Paramètres { id="id-1.9.3.73.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la classe d'opérateurs à créer.
     </p></dd><dt><span class="term"><code class="literal">DEFAULT</code></span></dt><dd><p>
      La classe d'opérateurs est celle par défaut pour son type de données.
      Il ne peut y avoir qu'une classe d'opérateurs
      par défaut pour un type de données et une méthode d'indexation particuliers.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_données</code></em></span></dt><dd><p>
      Le type de données de la colonne auquel s'applique cette classe d'opérateurs.
     </p></dd><dt><span class="term"><em class="replaceable"><code>méthode_index</code></em></span></dt><dd><p>
      Le nom de la méthode d'indexation à laquelle s'applique la classe d'opérateurs.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_famille</code></em></span></dt><dd><p>
      Le nom d'une famille d'opérateur existante pour lui ajouter cette classe
      d'opérateur. Si non spécifié, une famille du même nom que l'opérateur est
      utilisée (la créant si elle n'existe pas déjà).
     </p></dd><dt><span class="term"><em class="replaceable"><code>numéro_stratégie</code></em></span></dt><dd><p>
      Le numéro de stratégie de la méthode d'indexation pour un opérateur associé
      à la classe d'opérateurs.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_opérateur</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) d'un opérateur associé
      à la classe d'opérateurs.
     </p></dd><dt><span class="term"><em class="replaceable"><code>op_type</code></em></span></dt><dd><p>
      Dans une clause <code class="literal">OPERATOR</code>, le(s) type(s) de données
      de l'opérande d'un opérateur ou <code class="literal">NONE</code> pour
      signifier un opérateur préfixe. Les types de données de l'opérande
      peuvent être omis dans le cas où ils sont identiques au type de
      données de la classe d'opérateurs.
     </p><p>
      Dans une clause <code class="literal">FUNCTION</code>, le (ou les) types de
      données en opérande, supporté par la fonction, si différent du type de
      données en entrée de la fonction (pour les fonctions de comparaison
      d'index B-tree et les fonctions des index hash) ou le type de données de
      la classe (pour les fonctions de support du tri pour les index B-tree,
      les fonctions d'égalité d'image des B-tree et pour toutes les fonctions
      des opérateurs de classe des index GiST, SP-GiST, GIN et BRIN). Ces
      valeurs par défaut sont correctes. Du coup, <em class="replaceable"><code>op_type</code></em> n'a pas besoin d'être précisé
      dans les clauses <code class="literal">FUNCTION</code>, sauf dans le cas de la
      fonction de support du tri pour les index B-tree qui doit supporter les
      comparaisons inter-types.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_famille_tri</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) d'une famille d'opérateur
      <code class="literal">btree</code> qui décrit l'ordre de tri associé à un
      opérateur de tri.
     </p><p>
      Si ni <code class="literal">FOR SEARCH</code> ni <code class="literal">FOR ORDER BY</code>
      ne sont spécifiés, <code class="literal">FOR SEARCH</code> est la valeur par
      défaut.
     </p></dd><dt><span class="term"><em class="replaceable"><code>numéro_support</code></em></span></dt><dd><p>
      Le numéro de fonction support de la méthode d'indexation pour une fonction
      associée à la classe d'opérateurs.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_fonction</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) d'une fonction
      support pour la méthode d'indexation de la classe d'opérateurs.
     </p></dd><dt><span class="term"><em class="replaceable"><code>types_argument</code></em></span></dt><dd><p>
      Le(s) type(s) de données des paramètres de la fonction.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_stockage</code></em></span></dt><dd><p>
      Le type de données réellement stocké dans l'index. C'est normalement le
      même que le type de données de la colonne mais certaines méthodes
      d'indexage (GiST, GIN, SP-GiST et BRIN actuellement)
      autorisent un type différent. La clause <code class="literal">STORAGE</code> doit être omise
      sauf si la méthode d'indexation autorise un type différent.
      Si la colonne <em class="replaceable"><code>type_donnee</code></em> est spécifiée
      comme <code class="type">anyarray</code>, le <em class="replaceable"><code>type_stockage</code></em>
      peut être déclarré comme <code class="type">anyelement</code> pour indiquer que les
      entrées dans l'index sont des membres du type d'élément appartenant au
      type de donnée du tableau courant pour lequel chaque index est créé
      spécifiquement pour.
     </p></dd></dl></div><p>
   L'ordre des clauses <code class="literal">OPERATOR</code>, <code class="literal">FUNCTION</code> et <code class="literal">STORAGE</code>
   n'a aucune importance.
  </p></div>

## Notes { id="id-1.9.3.73.7" }

<div class="pgContent"><p>
   Comme toute la partie d'indexage ne vérifie pas les droits d'accès aux
   fonctions avant de les utiliser, inclure une fonction ou un opérateur dans
   une classe d'opérateurs est équivalent à donner les droits d'exécution à
   PUBLIC sur celle-ci. Ce n'est pas un problème habituellement pour les types
   de fonctions utiles dans une classe d'opérateurs.
  </p><p>
   Les opérateurs ne doivent pas être définis par des fonctions SQL. Une
   fonction SQL peut être intégrée dans la requête appelante, ce qui
   empêche l'optimiseur de faire la correspondance avec un index.
  </p><p>
   Avant <span class="productname">PostgreSQL</span> 8.4, la clause
   <code class="literal">OPERATOR</code> pouvait inclure l'option
   <code class="literal">RECHECK</code>. Cela n'est plus supporté car le fait qu'un index
   soit <span class="quote">« <span class="quote">à perte</span> »</span> est maintenant déterminé à l'exécution. Ceci
   permet une gestion plus efficace des cas où l'opérateur pourrait ou non être
   à perte.
  </p></div>

## Exemples { id="id-1.9.3.73.8" }

<div class="pgContent"><p>
   La commande issue de l'exemple suivant définit une classe d'opérateurs
   d'indexation GiST pour le type de données <code class="literal">_int4</code> (tableau de
   <code class="type">int4</code>). Voir le module <a class="xref" href="intarray.html" title="F.20. intarray -- manipuler des tableaux d'entiers">intarray</a> pour l'exemple
   complet.
  </p></div>

```sql
CREATE OPERATOR CLASS gist__int_ops
    DEFAULT FOR TYPE _int4 USING gist AS
        OPERATOR        3       &&,
        OPERATOR        6       = (anyarray, anyarray),
        OPERATOR        7       @>,
        OPERATOR        8       <@,
        OPERATOR        20      @@ (_int4, query_int),
        FUNCTION        1       g_int_consistent (internal, _int4, smallint, oid, internal),
        FUNCTION        2       g_int_union (internal, internal),
        FUNCTION        3       g_int_compress (internal),
        FUNCTION        4       g_int_decompress (internal),
        FUNCTION        5       g_int_penalty (internal, internal, internal),
        FUNCTION        6       g_int_picksplit (internal, internal),
        FUNCTION        7       g_int_same (_int4, _int4, internal);
  
```

## Compatibilité { id="id-1.9.3.73.9" }

<div class="pgContent"><p>
   <code class="command">CREATE OPERATOR CLASS</code> est une extension
   <span class="productname">PostgreSQL</span>. Il n'existe pas d'instruction
   <code class="command">CREATE OPERATOR CLASS</code> dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.73.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alteropclass.html" title="ALTER OPERATOR CLASS"><span class="refentrytitle">ALTER OPERATOR CLASS</span></a>, <a class="xref" href="sql-dropopclass.html" title="DROP OPERATOR CLASS"><span class="refentrytitle">DROP OPERATOR CLASS</span></a>, <a class="xref" href="sql-createopfamily.html" title="CREATE OPERATOR FAMILY"><span class="refentrytitle">CREATE OPERATOR FAMILY</span></a>, <a class="xref" href="sql-alteropfamily.html" title="ALTER OPERATOR FAMILY"><span class="refentrytitle">ALTER OPERATOR FAMILY</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createoperator.html" title="CREATE OPERATOR"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE OPERATOR</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-createopclass.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createopfamily.html" title="CREATE OPERATOR FAMILY">CREATE OPERATOR FAMILY <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-createopclass.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_opclass.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
