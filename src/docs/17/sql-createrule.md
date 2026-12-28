---
title: "CREATE RULE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE RULE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createrule.html">18</a> / <strong>17</strong> / <a href="../16/sql-createrule.html">16</a> / <a href="../15/sql-createrule.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createrole.html" title="CREATE ROLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE ROLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createrule.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createschema.html" title="CREATE SCHEMA">CREATE SCHEMA <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATERULE"></a><div class="titlepage"></div><a id="id-1.9.3.79.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE RULE</span>

<div class="pgContent"><p>CREATE RULE — Définir une nouvelle règle de réécriture</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE [ OR REPLACE ] RULE <em class="replaceable"><code>nom</code></em> AS ON <em class="replaceable"><code>événement</code></em>
    TO <em class="replaceable"><code>nom_table</code></em> [ WHERE <em class="replaceable"><code>condition</code></em> ]
    DO [ ALSO | INSTEAD ] { NOTHING | <em class="replaceable"><code>commande</code></em> | ( <em class="replaceable"><code>commande</code></em> ; <em class="replaceable"><code>commande</code></em> ... ) }

<span class="phrase">où <em class="replaceable"><code>événement</code></em> fait partie de :</span>

    SELECT | INSERT | UPDATE | DELETE
  </pre></div>

## Description { id="id-1.9.3.79.5" }

<div class="pgContent"><p>
   <code class="command">CREATE RULE</code> définit une nouvelle règle sur une
   table ou une vue. <code class="command">CREATE OR REPLACE RULE</code> crée une nouvelle
   règle ou remplace la règle si elle existe déjà.
  </p><p>
   Le système de règles de <span class="productname">PostgreSQL</span> autorise la
   définition d'actions alternatives sur les insertions, mises à jour
   ou suppressions dans les tables.
   Pour résumer, une règle impose des commandes supplémentaires lors de l'exécution
   d'une instruction sur une table donnée.
   Une règle <code class="literal">INSTEAD</code>, au contraire, permet de remplacer une commande
   par une autre, voire d'empêcher sa réalisation.
   Ce sont également les règles qui sont utilisées pour implanter les vues.
  </p><p>
   Une règle est un mécanisme de transformation de commandes, une
   «  macro  ». La transformation
   intervient avant l'exécution de la commande.
   Pour obtenir une opération qui s'exécute indépendamment
   pour chaque ligne physique, il faut utiliser des triggers.
   On trouvera plus d'informations sur le système des règles dans
   <a class="xref" href="rules.html" title="Chapitre 39. Système de règles">Chapitre 39</a>.
  </p><p>
   Actuellement, les règles <code class="literal">ON SELECT</code> peuvent seulement être
   attachées aux vues. (En attacher une à une table convertit la table en vue.)
   Une règle de ce type doit être nommée <code class="literal">"_RETURN"</code>, elle doit
   être une règle <code class="literal">INSTEAD</code> inconditionnel, et elle doit avoir
   une action qui consiste en une simple commande <code class="command">SELECT</code>.
   Cette commande définit le contenu visible de la vue. (La vue elle-même est
   dans les faits une table simple sans stockage.) Une règle de ce type est un
   détail d'implémentation. Alors qu'une vue peut être redéfinie via
   <code class="literal">CREATE OR REPLACE RULE "_RETURN" AS ...</code>, il serait
   préférable d'utiliser <code class="literal">CREATE OR REPLACE VIEW</code>.
  </p><p>
   On peut donner l'illusion d'une vue actualisable («  updatable view  »)
   par la définition de règles <code class="literal">ON INSERT</code>,
   <code class="literal">ON UPDATE</code> et <code class="literal">ON DELETE</code> (ou tout sous-ensemble de
   celles-ci) pour remplacer les actions de mises à jour
   de la vue par des mises à jours des tables adéquates. Si vous voulez supporter
   <code class="command">INSERT RETURNING</code>, alors assurez-vous de placer une clause
   <code class="literal">RETURNING</code> adéquate à chacune de ces règles.
  </p><p>
   Il y a quelques chausse-trappes à éviter lors de l'utilisation de
   règles conditionnelles pour la mise à jour de vues complexes :
   à chaque action autorisée sur la vue <span class="emphasis"><em>doit</em></span>
   correspondre une règle <code class="literal">INSTEAD</code> inconditionnelle.
   Si la règle est conditionnelle ou n'est pas une règle <code class="literal">INSTEAD</code>,
   alors le système rejette toute tentative de mise à jour, ceci afin d'éviter
   toute action sur la table virtuelle de la vue.
   Pour gérer tous les cas utiles à l'aide de règles conditionnelles, il convient
   d'ajouter une règle inconditionnelle <code class="literal">DO INSTEAD NOTHING</code>
   afin de préciser au système qu'il ne recevra jamais de demande
   de mise à jour d'une table virtuelle. La clause <code class="literal">INSTEAD</code>
   des règles conditionnelles peut alors être supprimée ;dans les cas
   où ces règles s'appliquent, l'action <code class="literal">INSTEAD NOTHING</code>
   est utilisée. (Néanmoins, cette méthode ne fonctionne pas actuellement avec les
   requêtes <code class="literal">RETURNING</code>.)
  </p><div class="note"><h3 class="title">Note</h3><p>
    Une vue qui est suffisamment simple pour être modifiable automatiquement
    (voir <a class="xref" href="sql-createview.html" title="CREATE VIEW"><span class="refentrytitle">CREATE VIEW</span></a>) ne nécessite pas un règle utilisateur
    pour être modifiable. Bien que vous puissiez de toute façon créer une règle,
    la transformation automatique de la mise à jour sera généralement plus
    performante qu'une règle explicite.
   </p><p>
    Une autre alternative à considérer est l'utilisateur des triggers
    <code class="literal">INSTEAD OF</code> (voir <a class="xref" href="sql-createtrigger.html" title="CREATE TRIGGER"><span class="refentrytitle">CREATE TRIGGER</span></a>) à
    la place des règles.
   </p></div></div>

## Paramètres { id="id-1.9.3.79.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la règle à créer. Elle doit être distincte du nom de toute autre
      règle sur la même table. Les règles multiples sur la même table et le même
      type d'événement sont appliquées dans l'ordre alphabétique des noms.
     </p></dd><dt><span class="term"><em class="replaceable"><code>événement</code></em></span></dt><dd><p>
      <code class="literal">SELECT</code>, <code class="literal">INSERT</code>,
      <code class="literal">UPDATE</code> ou <code class="literal">DELETE</code>. Notez qu'un
      <code class="command">INSERT</code> contenant une clause <code class="literal">ON
       CONFLICT</code> nepeut pas être utilisé sur des tables ayant une
      règle <code class="literal">INSERT</code> ou <code class="literal">UPDATE</code>. Utilisez
      plutôt une vue modifiable automatiquement.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la table ou de la
      vue sur laquelle s'applique la règle.
     </p></dd><dt><span class="term"><em class="replaceable"><code>condition</code></em></span></dt><dd><p>
      Toute expression <acronym class="acronym">SQL</acronym> conditionnelle (renvoyant un type
      <code class="type">boolean</code>). L'expression de la condition ne peut pas
      faire référence à une table autre que <code class="literal">NEW</code> ou
      <code class="literal">OLD</code> ni contenir de fonction d'agrégat.
     </p></dd><dt><span class="term"><code class="option">INSTEAD</code></span></dt><dd><p>
      Les commandes sont
      exécutées <span class="emphasis"><em>à la place de</em></span> la commande originale.
     </p></dd><dt><span class="term"><code class="option">ALSO</code></span></dt><dd><p>
      Les commandes sont exécutées
      <span class="emphasis"><em>en plus de</em></span> la commande originale.
     </p><p>
      En l'absence de <code class="literal">ALSO</code> et de <code class="literal">INSTEAD</code>,
      <code class="literal">ALSO</code> est utilisé par défaut.
     </p></dd><dt><span class="term"><em class="replaceable"><code>commande</code></em></span></dt><dd><p>
      Commande(s) réalisant l'action de la règle. Les commandes valides
      sont <code class="command">SELECT</code>, <code class="command">INSERT</code>,
      <code class="command">UPDATE</code>, <code class="command">DELETE</code> ou
      <code class="command">NOTIFY</code>.
     </p></dd></dl></div><p>
   À l'intérieur d'une <em class="replaceable"><code>condition</code></em>
   ou d'une <em class="replaceable"><code>commande</code></em>, les noms des
   tables spéciales <code class="literal">NEW</code> et <code class="literal">OLD</code> peuvent
   être utilisés pour faire référence aux valeurs de la table référencée.
   <code class="literal">NEW</code> peut être utilisé dans les règles <code class="literal">ON
    INSERT</code> et <code class="literal">ON UPDATE</code> pour faire
   référence à la nouvelle ligne lors d'une insertion
   ou à la nouvelle valeur de la ligne lors d'une mise à jour. <code class="literal">OLD</code> est
   utilisé dans les règles <code class="literal">ON UPDATE</code> et <code class="literal">ON
    DELETE</code> pour référencer la ligne existant avant modification
   ou suppression.
  </p></div>

## Notes { id="id-1.9.3.79.7" }

<div class="pgContent"><p>
   Vous devez être le propriétaire de la table à créer ou sur laquelle vous
   ajoutez des règles.
  </p><p>
   Dans une règle pour l'action <code class="literal">INSERT</code>, <code class="literal">UPDATE</code>
   ou <code class="literal">DELETE</code> sur une vue, vous pouvez ajouter une clause
   <code class="literal">RETURNING</code> qui émet les colonnes de la vue. Cette clause
   sera utilisée pour calculer les sorties si la règle est déclenchée
   respectivement par une commande <code class="command">INSERT RETURNING</code>,
   <code class="command">UPDATE RETURNING</code>ou <code class="command">DELETE RETURNING</code>.
   Quand la règle est déclenchée par une commande sans clause
   <code class="literal">RETURNING</code>, la clause <code class="literal">RETURNING</code> de la
   règle est ignorée. L'implémentation actuelle autorise seulement des règles
   <code class="literal">INSTEAD</code> sans condition pour contenir
   <code class="literal">RETURNING</code> ; de plus, il peut y avoir au plus une
   clause <code class="literal">RETURNING</code> parmi toutes les règles pour le même
   événement. (Ceci nous assure qu'il y a seulement une clause
   <code class="literal">RETURNING</code> candidate utilisée pour calculer les résultats.)
   Les requêtes <code class="literal">RETURNING</code> sur la vue seront rejetées s'il
   n'existe pas de clause <code class="literal">RETURNING</code> dans une des règles
   disponibles.
  </p><p>
   Une attention particulière doit être portée aux règles circulaires.

   Ainsi dans l'exemple suivant, bien que chacune des deux définitions de règles
   soit acceptée par <span class="productname">PostgreSQL</span>, la commande <code class="command">SELECT</code>
   produira une erreur à cause de l'expansion récursive de la règle :

   </p></div>

```sql
CREATE RULE "_RETURN" AS
    ON SELECT TO t1
    DO INSTEAD
	SELECT * FROM t2;

CREATE RULE "_RETURN" AS
    ON SELECT TO t2
    DO INSTEAD
	SELECT * FROM t1;

SELECT * FROM t1;
   
```

<div class="pgContent"><p>
  </p><p>
   Actuellement, si l'action d'une règle contient une commande
   <code class="command">NOTIFY</code>, cette commande est exécutée sans condition,
   c'est-à-dire que <code class="command">NOTIFY</code> est déclenché même si la règle
   ne s'applique à aucune ligne. Par exemple, dans :
   </p></div>

```sql
CREATE RULE notify_me AS ON UPDATE TO matable DO ALSO NOTIFY matable;

UPDATE matable SET name = 'foo' WHERE id = 42;
   
```

<div class="pgContent"><p>
   un événement <code class="command">NOTIFY</code> est lancé durant un
   <code class="command">UPDATE</code>, qu'il y ait ou non des lignes satisfaisant la
   condition <code class="literal">id = 42</code>. Cette restriction
   pourrait être corrigée dans les prochaines versions.
  </p></div>

## Compatibilité { id="id-1.9.3.79.8" }

<div class="pgContent"><p>
   <code class="command">CREATE RULE</code> est une extension
   <span class="productname">PostgreSQL</span>, tout comme l'est le système
   complet de réécriture de requêtes.
  </p></div>

## Voir aussi { id="id-1.9.3.79.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterrule.html" title="ALTER RULE"><span class="refentrytitle">ALTER RULE</span></a>, <a class="xref" href="sql-droprule.html" title="DROP RULE"><span class="refentrytitle">DROP RULE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createrole.html" title="CREATE ROLE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE ROLE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createrule.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createschema.html" title="CREATE SCHEMA">CREATE SCHEMA <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-createrule.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_rule.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
