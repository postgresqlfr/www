---
title: "CREATE TRIGGER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE TRIGGER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createtrigger.html">18</a> / <strong>17</strong> / <a href="../16/sql-createtrigger.html">16</a> / <a href="../15/sql-createtrigger.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createtransform.html" title="CREATE TRANSFORM"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE TRANSFORM</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createtrigger.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createtype.html" title="CREATE TYPE">CREATE TYPE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATETRIGGER"></a><div class="titlepage"></div><a id="id-1.9.3.93.1" class="indexterm"></a><a id="id-1.9.3.93.2" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE TRIGGER</span>

<div class="pgContent"><p>CREATE TRIGGER — Définir un nouveau trigger</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE [ OR REPLACE ] [ CONSTRAINT ] TRIGGER <em class="replaceable"><code>nom</code></em> { BEFORE | AFTER | INSTEAD OF } { <em class="replaceable"><code>événement</code></em> [ OR ... ] }
    ON <em class="replaceable"><code>nom_table</code></em>
    [ FROM <em class="replaceable"><code>nom_table_referencee</code></em> ]
    [ NOT DEFERRABLE | [ DEFERRABLE ] [ INITIALLY IMMEDIATE | INITIALLY DEFERRED ] ]
    [ REFERENCING { { OLD | NEW } TABLE [ AS ] <em class="replaceable"><code>nom_relation_transition</code></em> } [ ... ] ]
    [ FOR [ EACH ] { ROW | STATEMENT } ]
    [ WHEN ( <em class="replaceable"><code>condition</code></em> ) ]
    EXECUTE { FUNCTION | PROCEDURE } <em class="replaceable"><code>nom_fonction</code></em> ( <em class="replaceable"><code>arguments</code></em> )

<span class="phrase">où <em class="replaceable"><code>événement</code></em> fait partie de :</span>

    INSERT
    UPDATE [ OF <em class="replaceable"><code>nom_colonne</code></em> [, ... ] ]
    DELETE
    TRUNCATE
  </pre></div>

## Description { id="id-1.9.3.93.6" }

<div class="pgContent"><p>
   <code class="command">CREATE TRIGGER</code> crée un nouveau trigger.
   <code class="command">CREATE OR REPLACE TRIGGER</code> va soit créer un nouveau
   trigger, soit remplacer un trigger existant. Le trigger est associé à
   la table, à la vue ou à la table distante spécifiée et exécute la fonction
   <em class="replaceable"><code>nom_fonction</code></em> lorsque
   certaines opérations sont réalisées sur cette table.
  </p><p>
   Pour remplacer la définition actuelle d'un trigger existant, utilisez
   <code class="command">CREATE OR REPLACE TRIGGER</code>, en indiquant le nom du
   trigger existant et la table parent. Toutes les autres propriétés sont
   remplacés.
  </p><p>
   L'appel du trigger peut avoir lieu avant que l'opération
   ne soit tentée sur une ligne (avant la vérification des contraintes et
   la tentative d'<code class="command">INSERT</code>, <code class="command">UPDATE</code> ou
   <code class="command">DELETE</code>) ou une fois que l'opération est
   terminée (après la vérification des contraintes et la fin de la commande
   <code class="command">INSERT</code>, <code class="command">UPDATE</code> ou
   <code class="command">DELETE</code>) ; ou bien en remplacement de l'opération
   (dans le cas d'opérations INSERT, UPDATE ou DELETE sur une vue). Si le trigger est lancé avant
   l'événement ou en remplacement de l'événement, le trigger peut ignorer l'opération sur la ligne
   courante ou modifier la ligne en cours d'insertion (uniquement pour les
   opérations <code class="command">INSERT</code> et <code class="command">UPDATE</code>). Si le
   trigger est activé après l'événement, toute modification, dont celles effectuées par les
   autres triggers, est <span class="quote">« <span class="quote">visible</span> »</span>
   par le trigger.
  </p><p>
   Un trigger marqué <code class="literal">FOR EACH ROW</code> est appelé pour
   chaque ligne que l'opération modifie. Par exemple, un
   <code class="command">DELETE</code> affectant dix lignes entraîne dix appels
   distincts de tout trigger <code class="literal">ON DELETE</code> sur la relation
   cible, une fois par ligne supprimée. Au contraire, un trigger marqué
   <code class="literal">FOR EACH STATEMENT</code> ne s'exécute qu'une fois pour une
   opération donnée, quelque soit le nombre de lignes modifiées (en
   particulier, une opération qui ne modifie aucune ligne résulte toujours en
   l'exécution des triggers <code class="literal">FOR EACH STATEMENT</code>
   applicables).
  </p><p>
   Les triggers définis en remplacement (<code class="literal">INSTEAD OF</code>) doivent obligatoirement être marqués
   <code class="literal">FOR EACH ROW</code>, et ne peuvent être définis que sur des vues.
   Les triggers <code class="literal">BEFORE</code> et <code class="literal">AFTER</code> portant sur des vues
   devront quant à eux être marqués <code class="literal">FOR EACH STATEMENT</code>.
  </p><p>
   Les triggers peuvent également être définis pour l'événement <code class="command">TRUNCATE</code>,
   mais ne pourront, dans ce cas, qu'être marqués <code class="literal">FOR EACH STATEMENT</code>.
  </p><p>
   Le tableau suivant récapitule quels types de triggers peuvent être
   utilisés sur les tables, les vues et les tables distantes :
  </p><div class="informaltable" id="SUPPORTED-TRIGGER-TYPES"><table class="informaltable" border="1"><colgroup><col /><col /><col /><col /></colgroup><thead><tr><th>Déclenchement</th><th>Événement</th><th>Niveau ligne</th><th>Niveau instruction</th></tr></thead><tbody><tr><td rowspan="2" align="center"><code class="literal">BEFORE</code></td><td align="center"><code class="command">INSERT</code>/<code class="command">UPDATE</code>/<code class="command">DELETE</code></td><td align="center">Tables et tables distantes</td><td align="center">Tables, vues et tables distantes</td></tr><tr><td align="center"><code class="command">TRUNCATE</code></td><td align="center"> -- </td><td align="center">Tables et tables distantes</td></tr><tr><td rowspan="2" align="center"><code class="literal">AFTER</code></td><td align="center"><code class="command">INSERT</code>/<code class="command">UPDATE</code>/<code class="command">DELETE</code></td><td align="center">Tables et tables distantes</td><td align="center">Tables, vues et tables distantes</td></tr><tr><td align="center"><code class="command">TRUNCATE</code></td><td align="center"> -- </td><td align="center">Tables et tables distantes</td></tr><tr><td rowspan="2" align="center"><code class="literal">INSTEAD OF</code></td><td align="center"><code class="command">INSERT</code>/<code class="command">UPDATE</code>/<code class="command">DELETE</code></td><td align="center">Vues</td><td align="center"> -- </td></tr><tr><td align="center"><code class="command">TRUNCATE</code></td><td align="center"> -- </td><td align="center"> -- </td></tr></tbody></table></div><p>
   De plus, les triggers peuvent être définis pour être déclenchés suite à
   l'exécution d'un <code class="command">TRUNCATE</code>, mais seulement dans le cas d'un
   trigger <code class="literal">FOR EACH STATEMENT</code>.
  </p><p>
   En outre, la définition d'un trigger peut spécifier une condition
   <code class="literal">WHEN</code> qui sera testée pour vérifier si le trigger doit
   réellement être déclenché. Dans les triggers au niveau ligne, la condition
   <code class="literal">WHEN</code> peut examiner l'ancienne et/ou la nouvelle valeurs
   des colonnes de la ligne. Les triggers au niveau instruction peuvent aussi
   avoir des conditions <code class="literal">WHEN</code>, bien que la fonctionnalité
   n'est pas aussi utile pour elles car la condition ne peut pas faire
   référence aux valeurs de la table.
  </p><p>
   Si plusieurs triggers du même genre sont définis pour le même événement,
   ils sont déclenchés suivant l'ordre alphabétique de leur nom.
  </p><p>
   Lorsque l'option <code class="literal">CONSTRAINT</code> est spécifiée, cette
   commande crée un <em class="firstterm">trigger contrainte</em>.
   <a id="id-1.9.3.93.6.13.3" class="indexterm"></a>
   Ce nouvel
   objet est identique aux triggers normaux excepté le fait que le moment
   de déclenchement peut alors être ajusté via l'utilisation de <a class="link" href="sql-set-constraints.html" title="SET CONSTRAINTS"><code class="command">SET CONSTRAINTS</code></a>.
   Les triggers contraintes ne peuvent
   être que de type <code class="literal">AFTER ROW</code> sur des tables standards (pas
   des tables distantes).  Ils peuvent être déclenchés soit à la fin de
   l'instruction causant l'événement, soit à la fin de la transaction ayant
   contenu l'instruction de déclenchement ; dans ce dernier cas, ils sont
   alors définis comme <em class="firstterm">différés</em>. L'exécution d'un
   trigger différé peut également être forcée en utilisant l'option
   <code class="command">SET CONSTRAINTS</code>. Le comportement attendu des
   triggers contraintes est de générer une exception en cas de violation
   de la contrainte qu'ils implémentent.
  </p><p>
   L'option <code class="literal">REFERENCING</code> active la récupération des
   <em class="firstterm">relations de transition</em>, qui sont des ensembles de
   lignes incluant toutes les lignes insérées, supprimées ou modifiées par
   l'instruction SQL en cours. Cette fonctionnalité donne au trigger une vue
   globale de ce qu'a réalisé l'instruction, et non pas une vue ligne par
   ligne. Cette option est seulement autorisée pour un trigger
   <code class="literal">AFTER</code> sur une table standard (pas une table distante).
   Ce trigger ne doit pas être un trigger de contrainte. De plus,
   si le trigger est un trigger <code class="literal">UPDATE</code>, il ne doit pas
   indiquer une liste de <em class="replaceable"><code>nom_colonne</code></em> lors de l'utilisation de cette
   option. <code class="literal">OLD TABLE</code>
   peut seulement être indiqué une fois, et seulement pour un trigger qui est
   déclenché par un <code class="literal">UPDATE</code> ou un
   <code class="literal">DELETE</code> ; il crée une relation de transition
   contenant les <em class="firstterm">images-avant</em> de toutes les lignes
   mises à jour ou supprimées par l'instruction. De la même façon,
   <code class="literal">NEW TABLE</code> ne peut être indiqué qu'une seule fois, et
   seulement pour un trigger déclenché par un <code class="literal">UPDATE</code> ou un
   <code class="literal">INSERT</code> ; il crée une relation de transition
   contenant les <em class="firstterm">images-après</em> de toutes les lignes
   mises à jour ou insérées par l'instruction.
  </p><p>
   <code class="command">SELECT</code> ne modifie aucune ligne ; la création de
   triggers sur <code class="command">SELECT</code> n'est donc pas possible. Les
   règles et vues peuvent fournir des solutions fonctionnelles aux problèmes
   qui nécessitent des triggers sur <code class="command">SELECT</code>.
  </p><p>
   <a class="xref" href="triggers.html" title="Chapitre 37. Triggers (triggers)">Chapitre 37</a> présente de plus amples informations sur les
   triggers.
  </p></div>

## Paramètres { id="id-1.9.3.93.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du nouveau trigger. Il doit être distinct du nom de
      tout autre trigger sur la table.
      Le nom ne peut pas être qualifié d'un nom de schéma, le trigger héritant
      du schéma de sa table. Pour un trigger contrainte, c'est également le nom à
      utiliser lorsqu'il s'agira de modifier son comportement via la commande
      <code class="command">SET CONSTRAINTS</code>.
     </p></dd><dt><span class="term"><code class="literal">BEFORE</code><br /></span><span class="term"><code class="literal">AFTER</code><br /></span><span class="term"><code class="literal">INSTEAD OF</code></span></dt><dd><p>
      Détermine si la fonction est appelée avant, après ou en remplacement de l'événement.
      Un trigger contrainte ne peut être spécifié qu'<code class="literal">AFTER</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>événement</code></em></span></dt><dd><p>
      Peut-être <code class="literal">INSERT</code>, <code class="literal">UPDATE</code> ou
      <code class="literal">DELETE</code> ou <code class="literal">TRUNCATE</code> ; précise
      l'événement qui active le trigger. Plusieurs événements peuvent être
      précisés en les séparant par <code class="literal">OR</code>, sauf quand les
      tables de transitions sont demandées.
     </p><p>
      Pour les triggers se déclenchant suite à un <code class="literal">UPDATE</code>,
      il est possible de spécifier une liste de colonnes utilisant cette
      syntaxe :
      </p><pre class="synopsis">
UPDATE OF <em class="replaceable"><code>nom_colonne_1</code></em> [, <em class="replaceable"><code>nom_colonne_2</code></em> ... ]
      </pre><p>
      Le trigger se déclenchera seulement si au moins une des colonnes listées
      est mentionnée comme cible de la commande <code class="command">UPDATE</code>
      ou si une des colonnes listées est une colonne générée qui dépend
      d'une colonne cible d'une commande <code class="command">UPDATE</code>.
     </p><p>
      Les événements <code class="literal">INSTEAD OF UPDATE</code> n'acceptent pas de
      listes de colonnes. Une liste de colonnes ne peut pas être indiquée
      lorsque les tables de transition sont nécessaires.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la table, de la
      vue ou de la table distante à laquelle est rattaché le trigger.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table_referencee</code></em></span></dt><dd><p>
      Le nom d'une autre table (possiblement qualifiée par un nom de schéma)
      référencée par la contrainte. Cette option est à utiliser pour les contraintes
      de clés étrangères et n'est pas recommandée pour d'autres types d'utilisation.
      Elle ne peut être spécifiée que pour les triggers contraintes.
     </p></dd><dt><span class="term"><code class="literal">DEFERRABLE</code><br /></span><span class="term"><code class="literal">NOT DEFERRABLE</code><br /></span><span class="term"><code class="literal">INITIALLY IMMEDIATE</code><br /></span><span class="term"><code class="literal">INITIALLY DEFERRED</code></span></dt><dd><p>
      La spécification du moment de déclenchement par défaut.
      Voir la partie <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour plus de détails sur cette option.
      Elle ne peut être spécifiée que pour les triggers contraintes.
     </p></dd><dt><span class="term"><code class="literal">REFERENCING</code></span></dt><dd><p>
      Ce mot-clé précède immédiatement la déclaration d'une ou deux noms de
      table fournissant l'accès aux relations de transition de l'instruction
      trigger.
     </p></dd><dt><span class="term"><code class="literal">OLD TABLE</code><br /></span><span class="term"><code class="literal">NEW TABLE</code></span></dt><dd><p>
      Cette clause indique si le nom de la relation suivante est pour la
      relation de transition précédente ou suivante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_relation_transition</code></em></span></dt><dd><p>
      Le nom (non qualifié) à utiliser au sein du trigger pour cette
      relation de transition.
     </p></dd><dt><span class="term"><code class="literal">FOR EACH ROW</code><br /></span><span class="term"><code class="literal">FOR EACH STATEMENT</code></span></dt><dd><p>
      Précise si la fonction trigger doit être lancée
      pour chaque ligne affectée par l'événement ou
      simplement pour chaque instruction SQL. <code class="literal">FOR EACH STATEMENT</code>
      est la valeur par défaut. Les triggers de contrainte ne peuvent être
      spécifiés que pour <code class="literal">FOR EACH ROW</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>condition</code></em></span></dt><dd><p>
      Une expression booléenne qui détermine si la fonction trigger sera
      réellement exécutée. Si <code class="literal">WHEN</code> est indiqué, la fonction
      sera seulement appelée si la <em class="replaceable"><code>condition</code></em> renvoie <code class="literal">true</code>.
      Pour les triggers <code class="literal">FOR EACH ROW</code>, la condition
      <code class="literal">WHEN</code> peut faire référence aux valeurs des colonnes
      des ancienne et nouvelle lignes en utilisant la notation
      <code class="literal">OLD.<em class="replaceable"><code>nom_colonne</code></em></code> ou
      <code class="literal">NEW.<em class="replaceable"><code>nom_colonne</code></em></code>, respectivement.
      Bien sûr, le triggers sur <code class="literal">INSERT</code> ne peuvent pas
      faire référence à <code class="literal">OLD</code> et ceux sur
      <code class="literal">DELETE</code> ne peuvent pas faire référence à
      <code class="literal">NEW</code>.
     </p><p>
      Les triggers <code class="literal">INSTEAD OF</code> ne supportent pas de condition
      <code class="literal">WHEN</code>.
     </p><p>
      Actuellement, les expressions <code class="literal">WHEN</code> ne peuvent pas
      contenir de sous-requêtes.
     </p><p>
      À noter que pour les triggers contraintes, l'évaluation de la clause
      <code class="literal">WHEN</code> n'est pas différée mais intervient immédiatement
      après que l'opération de mise à jour de la ligne soit effectuée. Si la
      condition n'est pas évaluée à vrai, alors le trigger n'est pas placé
      dans la file d'attente des exécutions différées.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_fonction</code></em></span></dt><dd><p>
      Une fonction utilisateur, déclarée sans argument et renvoyant le type
      <code class="literal">trigger</code>, exécutée à l'activation du trigger.
     </p><p>
      Dans la syntaxe de <code class="literal">CREATE TRIGGER</code>, les mots-clés
      <code class="literal">FUNCTION</code> et <code class="literal">PROCEDURE</code> sont
      équivalents mais la fonction référencée doit dans tous les cas être une
      fonction, et non pas une procédure. L'utilisation du mot-clé
      <code class="literal">PROCEDURE</code> est ici historique et dépréciée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>arguments</code></em></span></dt><dd><p>
      Une liste optionnelle d'arguments séparés par des virgules à fournir à la
      fonction lors de l'activation du trigger. Les arguments sont des
      chaînes littérales constantes. Il est possible d'écrire ici de
      simples noms et des constantes numériques mais ils sont tous convertis
      en chaîne. L'accès aux arguments du trigger depuis la fonction peut
      différer de l'accès aux arguments d'une fonction standard ; la consultation
      des caractéristiques d'implantation du langage de la fonction peut alors s'avérer
      utile.
     </p></dd></dl></div></div>

## Notes { id="SQL-CREATETRIGGER-NOTES" }

<div class="pgContent"><p>
   Pour créer ou remplacer un trigger sur une table, l'utilisateur doit posséder le droit
   <code class="literal">TRIGGER</code> sur la table. L'utilisateur doit aussi avoir
   le droit <code class="literal">EXECUTE</code> sur la fonction trigger.
  </p><p>
   Utiliser <a class="link" href="sql-droptrigger.html" title="DROP TRIGGER"><code class="command">DROP TRIGGER</code></a>
   pour supprimer un trigger.
  </p><p>
   Créer un trigger niveau ligne sur une table partitionnée causera la
   création d'un trigger <span class="quote">« <span class="quote">clone</span> »</span> identique sur chacune des
   partitions existantes ; et toute partition créée ou attachée après
   aura aussi un trigger identique. S'il existe déjà un trigger de même nom
   sur une partition, une erreur est renvoyée sauf si <code class="command">CREATE OR
   REPLACE TRIGGER</code> est utilisé, auquel cas ce trigger est remplacé
   avec un trigger clone. Quand une partition est détachée de son parent, ses
   triggers clone sont supprimés.
  </p><p>
   Un trigger sur colonne spécifique (définie en utilisant la syntaxe
   <code class="literal">UPDATE OF <em class="replaceable"><code>nom_colonne</code></em></code>) se
   déclenchera quand une des colonnes indiquées est listée comme cible de la
   liste
   <code class="literal">SET</code> pour la commande <code class="command">UPDATE</code>. Il est
   possible qu'une valeur de colonne change même si le trigger n'est pas
   déclenché parce que les modifications au contenu de la ligne par les triggers
   <code class="literal">BEFORE UPDATE</code> ne sont pas pris en compte. De même, une
   commande comme <code class="literal">UPDATE ... SET x = x ...</code> déclenchera le
   trigger sur la colonne <code class="literal">x</code>, bien que la valeur de cette
   colonne ne change pas.
  </p><p>
   Dans un trigger <code class="literal">BEFORE</code>, la condition
   <code class="literal">WHEN</code> est évaluée juste avant l'exécution de la fonction,
   donc utiliser <code class="literal">WHEN</code> n'est pas matériellement différent
   de tester la même condition au début de la fonction trigger. Notez en
   particulier que la ligne <code class="literal">NEW</code> vu par la condition est sa
   valeur courante et possiblement modifiée par des triggers précédents. De
   plus, la condition <code class="literal">WHEN</code> d'un trigger
   <code class="literal">BEFORE</code> n'est pas autorisé à examiner les colonnes
   système de la ligne <code class="literal">NEW</code> (comme le <code class="literal">ctid</code>),
   car elles n'auront pas encore été initialisées.
  </p><p>
   Dans un trigger <code class="literal">AFTER</code>, la condition
   <code class="literal">WHEN</code> est évaluée juste après la mise à jour de la ligne
   et elle détermine si un événement doit déclencher le trigger à la fin de
   l'instruction. Donc, quand la condition <code class="literal">WHEN</code> d'un
   trigger <code class="literal">AFTER</code> ne renvoie pas true, il n'est pas
   nécessaire de préparer un événement ou de relire la ligne à la fin de
   l'instruction. Cela peut apporter une amélioration significative des
   performances dans les instructions qui modifient de nombreuses lignes, si
   le trigger a besoin d'être déclencher pour quelques lignes.
  </p><p>
   Dans certains cas, il est possible pour une seule commande SQL de
   déclencher plus d'un type de trigger. Par exemple, un
   <code class="command">INSERT</code> avec une clause <code class="literal">ON CONFLICT DO
    UPDATE</code> peut être la cause du déclenchement d'opérations
   d'insertion et de mise à jour, donc il déclenchera l'exécution des deux
   types de trigger. Les relations de transition fournies par les triggers
   sont spécifique au type de l'événement. Donc un trigger
   <code class="command">INSERT</code> ne verra que les lignes insérées, alors qu'un
   <code class="command">UPDATE</code> ne verra que les lignes mises à jour.
  </p><p>
   Les mises à jour et suppressions de lignes causées par des actions dûes aux
   clés étrangères, comme un <code class="literal">ON UPDATE CASCADE</code> ou un
   <code class="literal">ON DELETE SET NULL</code>, sont traitées comme faisant partie
   de la commande SQL qui les a causé (notez que ces actions ne sont jamais
   différées). Les triggers adéquats sur la table impactée seront déclenchées,
   donc cela fournit un autre moyen avec lequel une commande SQL pourrait
   déclencher des triggers ne correspondant pas directement à son type. Dans
   les cas simples, les triggers demandant les relations de transition verront
   tous les changements causés dans leur table par une commande SQL simple
   comme une relation de transition unique. Néanmoins, il existe des cas où la
   présence d'un trigger <code class="literal">AFTER ROW</code> réclament les relations
   de transition causera que les actions des clés étrangères déclenchées par
   une commande SQL simple soient séparées en plusieurs étapes, chacune avec
   ses propres relations de transition. Dans de tels cas, tout trigger de
   niveau instruction présent se déclenchera une fois par ensemble de relation
   de transition créé, s'assurant ainsi que les triggers voient bien chaque
   ligne affectée dans une seul relation de transition.
  </p><p>
   Modifier une table partitionnée ou une table avec des enfants héritées
   déclenche les triggers au niveau requête attachés à cette table
   spécifiquement nommée, mais pas les triggers au niveau requête de ses
   partitions ou tables filles. Par contre, les triggers au niveau ligne sont
   déclenchés pour pour toutes les partitions et tables enfants affectées. Si
   un trigger au niveau requête a été défini avec des relations de
   transactions nommées par une clause <code class="literal">REFERENCING</code>, alors
   les images avant et après des lignes sont visibles pour toutes les
   partitions affectées et pour toutes les tables filles. Dans le cas de
   l'héritage, les images de ligne incluent seulement les colonnes présentes
   dans la table où le trigger est attaché.
  </p><p>
   Actuellement, les triggers niveau ligne avec des relations de transition ne
   peuvent pas être définis sur des partitions ou des tables d'héritage. De
   plus, les triggers sur des tables partitionnées ne peuvent pas être
   <code class="literal">INSTEAD OF</code>.
  </p><p>
   Actuellement, l'option <code class="literal">OR REPLACE</code> n'est pas supportée
   par les triggers de contrainte.
  </p><p>
   Remplacer un trigger existant dans une transaction qui a déjà réalisée des
   actions de mises à jour sur la table du trigger n'est pas recommandé. Les
   décisions de déclenchement du trigger, ou des portions de ces décisions,
   qui ont déjà été réalisées ne seront pas reconsidérées, donc les effets
   pourraient être surprenant.
  </p><p>
   Il existe quelques fonctions triggers natives pouvant être utilisées pour
   résoudre des problèmes communs sans avoir à écrire son propre code
   trigger ; voir <a class="xref" href="functions-trigger.html" title="9.29. Fonctions trigger">Section 9.29</a>.
  </p><p>
   Les triggers de niveau instruction sur une vue sont déclenchés uniquement
   si l'action sur la vue est géré par un trigger niveau ligne
   <code class="literal">INSTEAD OF</code>. Si l'action est gérée par une règle
   <code class="literal">INSTEAD</code>, alors toute instruction émise par la règle est
   exécutée à la place de l'instruction originale nommant la vue, pour que les
   triggers qui seront déclenchés soient ceux des tables nommées dans les
   instructions de remplacement. De façon similaire, si la vue est en mise à
   jour automatique, alors l'action est gérée en réécrivant automatiquement
   l'instruction en une action sur la table de base de la vue pour que les
   triggers niveau instruction de la table de base soient déclenchés.
  </p></div>

## Exemples { id="R1-SQL-CREATETRIGGER-EXAMPLES" }

<div class="pgContent"><p>
   Exécutez la fonction <code class="function">check_account_update</code> quand une
   ligne de la table <code class="literal">accounts</code> est sur le point d'être mise
   à jour :

   </p></div>

```sql
CREATE TRIGGER check_update
    BEFORE UPDATE ON accounts
    FOR EACH ROW
    EXECUTE FUNCTION check_account_update();
   
```

<div class="pgContent"><p>

   Modifiez la définition du trigger pour seulement exécuter la fonction
   si la colonne <code class="literal">balance</code> est indiquée comme cible dans
   la commande <code class="command">UPDATE</code> :

   </p></div>

```sql
CREATE OR REPLACE TRIGGER check_update
    BEFORE UPDATE OF balance ON accounts
    FOR EACH ROW
    EXECUTE FUNCTION check_account_update();
   
```

<div class="pgContent"><p>

   Cette forme exécute la fonction seulement si la colonne
   <code class="literal">balance</code> a réellement changé de valeur :

   </p></div>

```sql
CREATE TRIGGER check_update
    BEFORE UPDATE ON accounts
    FOR EACH ROW
    WHEN (OLD.balance IS DISTINCT FROM NEW.balance)
    EXECUTE FUNCTION check_account_update();
   
```

<div class="pgContent"><p>

   Appelle une fonction pour tracer les mises à jour de la table
   <code class="literal">accounts</code>, mais seulement si quelque chose a changé :

   </p></div>

```sql
CREATE TRIGGER log_update
    AFTER UPDATE ON accounts
    FOR EACH ROW
    WHEN (OLD.* IS DISTINCT FROM NEW.*)
    EXECUTE FUNCTION log_account_update();
   
```

<div class="pgContent"><p>

   Éxecute la fonction <code class="function">view_insert_row</code> pour chacune des lignes
   à insérer dans la table sous-jacente à la vue my_view :

   </p></div>

```sql
CREATE TRIGGER view_insert
    INSTEAD OF INSERT ON my_view
    FOR EACH ROW
    EXECUTE FUNCTION view_insert_row();
   
```

<div class="pgContent"><p>

   Exécute la fonction <code class="function">check_transfer_balances_to_zero</code>
   pour chaque commande pour confirmer que les lignes de
   <code class="literal">transfert</code> engendrent un net de zéro :

   </p></div>

```sql
CREATE TRIGGER transfer_insert
    AFTER INSERT ON transfer
    REFERENCING NEW TABLE AS inserted
    FOR EACH STATEMENT
    EXECUTE FUNCTION check_transfer_balances_to_zero();
   
```

<div class="pgContent"><p>

   Exécute la fonction <code class="function">check_matching_pairs</code> pour chaque
   ligne pour confirmer que les changement sont fait sur des pairs
   correspondantes au même moment (par la même commande) :

   </p></div>

```sql
CREATE TRIGGER paired_items_update
    AFTER UPDATE ON paired_items
    REFERENCING NEW TABLE AS newtab OLD TABLE AS oldtab
    FOR EACH ROW
    EXECUTE PROCEDURE check_matching_pairs();
   
```

<div class="pgContent"><p>
  </p><p>
   <a class="xref" href="trigger-example.html" title="37.4. Un exemple complet de trigger">Section 37.4</a> contient un exemple complet d'une
   fonction trigger écrit en C.
  </p></div>

## Compatibilité { id="SQL-CREATETRIGGER-COMPATIBILITY" }

<div class="pgContent"><p>
   L'instruction <code class="command">CREATE TRIGGER</code> de
   <span class="productname">PostgreSQL</span> implante un sous-ensemble du standard
   <acronym class="acronym">SQL</acronym>. Les fonctionnalités manquantes sont :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Bien que les tables de transition pour les triggers
      <code class="literal">AFTER</code> triggers sont spécifiés en utilisant la clause
      <code class="literal">REFERENCING</code> de la manière standard, les variables de
      lignes utilisées dans les triggers <code class="literal">FOR EACH ROW</code>
      peuvent ne pas être spécifiées dans la clause
      <code class="literal">REFERENCING</code>.  Ils sont disponibles d'une façon qui
      dépend du langage dans lequel la fonction trigger est écrite, mais
      est fixe sur un langage. Certains langages se comportent effectivement
      comme s'il y avait une clause <code class="literal">REFERENCING</code> contenant
      <code class="literal">OLD ROW AS OLD NEW ROW AS NEW</code>.
     </p></li><li class="listitem"><p>
      Le standard autorise l'utilisation de tables de transition avec les
      triggers <code class="literal">UPDATE</code> spécifique à une colonne mais dans ce
      cas, l'ensemble des lignes qui doit être visible dans les tables de
      transition dépend de la liste de colonnes du trigger. Ceci n'est pas
      encore implémenté dans <span class="productname">PostgreSQL</span>.
     </p></li><li class="listitem"><p>
      <span class="productname">PostgreSQL</span> n'autorise comme action déclenchée
      que l'exécution d'une fonction utilisateur. Le standard SQL, en revanche,
      autorise l'exécution d'autres commandes SQL, telles que
      <code class="command">CREATE TABLE</code>. Cette limitation de <span class="productname">PostgreSQL</span>
      peut être facilement contournée par la création d'une fonction
      utilisateur qui exécute les commandes désirées.
     </p></li></ul></div><p>
  </p><p>
   Le standard SQL définit l'ordre de création comme ordre de lancement
   des triggers multiples. <span class="productname">PostgreSQL</span> utilise
   l'ordre alphabétique de leur nom, jugé plus pratique.
  </p><p>
   Le standard SQL précise que les triggers <code class="literal">BEFORE DELETE</code> sur des
   suppressions en cascade se déclenchent <span class="emphasis"><em>après</em></span> la fin du
   <code class="literal">DELETE</code> en cascade.
   <span class="productname">PostgreSQL</span> définit que <code class="literal">BEFORE DELETE</code>
   se déclenche toujours avant l'action de suppression, même lors
   d'une action en cascade. Cela semble plus cohérent. Il existe aussi un
   comportement non standard quand les triggers <code class="literal">BEFORE</code>
   modifient les lignes ou empêchent les mises à jour causées par une action
   référente. Ceci peut amener à des violations de contraintes ou au stockage
   de données qui n'honorent pas la contrainte référentielle.
  </p><p>
   La capacité à préciser plusieurs actions pour un seul trigger avec
   <code class="literal">OR</code> est une extension <span class="productname">PostgreSQL</span>.
  </p><p>
   La possibilité d'exécuter un trigger suite à une commande
   <code class="command">TRUNCATE</code> est une extension
   <span class="productname">PostgreSQL</span> du standard SQL, tout comme la
   possibilité de définir des triggers de niveau instruction sur des vues.
  </p><p>
   <code class="command">CREATE CONSTRAINT TRIGGER</code> est une extension spécifique à
   <span class="productname">PostgreSQL</span> du standard <acronym class="acronym">SQL</acronym>.
   L'option <code class="literal">OR REPLACE</code> est aussi une extension.
  </p></div>

## Voir aussi { id="id-1.9.3.93.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altertrigger.html" title="ALTER TRIGGER"><span class="refentrytitle">ALTER TRIGGER</span></a>, <a class="xref" href="sql-droptrigger.html" title="DROP TRIGGER"><span class="refentrytitle">DROP TRIGGER</span></a>, <a class="xref" href="sql-set-constraints.html" title="SET CONSTRAINTS"><span class="refentrytitle" id="SQL-SET-CONSTRAINTS-TITLE">SET CONSTRAINTS</span></a>, <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createtransform.html" title="CREATE TRANSFORM"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE TRANSFORM</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createtrigger.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createtype.html" title="CREATE TYPE">CREATE TYPE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-createtrigger.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_trigger.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
