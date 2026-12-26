<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE RULE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createrole.html" title="CREATE ROLE" /><link rel="next" href="sql-createschema.html" title="CREATE SCHEMA" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE RULE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createrole.html" title="CREATE ROLE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createschema.html" title="CREATE SCHEMA">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE ROLE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE SCHEMA</td></tr></table></div><div class="refentry" id="SQL-CREATERULE"><div class="titlepage"></div><a id="id-1.9.3.79.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE RULE</span></h2><p>CREATE RULE — Définir une nouvelle règle de réécriture</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">CREATE [ OR REPLACE ] RULE <em class="replaceable"><code>nom</code></em> AS ON <em class="replaceable"><code>événement</code></em>
    TO <em class="replaceable"><code>nom_table</code></em> [ WHERE <em class="replaceable"><code>condition</code></em> ]
    DO [ ALSO | INSTEAD ] { NOTHING | <em class="replaceable"><code>commande</code></em> | ( <em class="replaceable"><code>commande</code></em> ; <em class="replaceable"><code>commande</code></em> ... ) }

<span class="phrase">où <em class="replaceable"><code>événement</code></em> fait partie de :</span>

    SELECT | INSERT | UPDATE | DELETE
  </pre></div><div class="refsect1" id="id-1.9.3.79.5"><h2>Description</h2><p>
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
   <a class="xref" href="rules.html" title="Chapitre 41. Système de règles">Chapitre 41</a>.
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
   </p></div></div><div class="refsect1" id="id-1.9.3.79.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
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
  </p></div><div class="refsect1" id="id-1.9.3.79.7"><h2>Notes</h2><p>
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

   </p><pre class="programlisting">CREATE RULE "_RETURN" AS
    ON SELECT TO t1
    DO INSTEAD
	SELECT * FROM t2;

CREATE RULE "_RETURN" AS
    ON SELECT TO t2
    DO INSTEAD
	SELECT * FROM t1;

SELECT * FROM t1;
   </pre><p>
  </p><p>
   Actuellement, si l'action d'une règle contient une commande
   <code class="command">NOTIFY</code>, cette commande est exécutée sans condition,
   c'est-à-dire que <code class="command">NOTIFY</code> est déclenché même si la règle
   ne s'applique à aucune ligne. Par exemple, dans :
   </p><pre class="programlisting">CREATE RULE notify_me AS ON UPDATE TO matable DO ALSO NOTIFY matable;

UPDATE matable SET name = 'foo' WHERE id = 42;
   </pre><p>
   un événement <code class="command">NOTIFY</code> est lancé durant un
   <code class="command">UPDATE</code>, qu'il y ait ou non des lignes satisfaisant la
   condition <code class="literal">id = 42</code>. Cette restriction
   pourrait être corrigée dans les prochaines versions.
  </p></div><div class="refsect1" id="id-1.9.3.79.8"><h2>Compatibilité</h2><p>
   <code class="command">CREATE RULE</code> est une extension
   <span class="productname">PostgreSQL</span>, tout comme l'est le système
   complet de réécriture de requêtes.
  </p></div><div class="refsect1" id="id-1.9.3.79.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-alterrule.html" title="ALTER RULE"><span class="refentrytitle">ALTER RULE</span></a>, <a class="xref" href="sql-droprule.html" title="DROP RULE"><span class="refentrytitle">DROP RULE</span></a></span></div></div></div></body></html>