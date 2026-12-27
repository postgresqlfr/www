---
title: "CREATE EVENT TRIGGER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE EVENT TRIGGER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createeventtrigger.html">18</a> / <strong>17</strong> / <a href="../16/sql-createeventtrigger.html">16</a> / <a href="../15/sql-createeventtrigger.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createdomain.html" title="CREATE DOMAIN">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createextension.html" title="CREATE EXTENSION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE DOMAIN </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE EXTENSION</td></tr></table></div><a id="SQL-CREATEEVENTTRIGGER"></a><div class="titlepage"></div><a id="id-1.9.3.63.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE EVENT TRIGGER</span>

<div class="pgContent"><p>CREATE EVENT TRIGGER — définir un nouveau trigger sur événement</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CREATE EVENT TRIGGER <em class="replaceable"><code>nom</code></em>
  ON <em class="replaceable"><code>evenement</code></em>
  [ WHEN <em class="replaceable"><code>variable_filtre</code></em> IN (<em class="replaceable"><code>valeur_filtre</code></em> [, ... ]) [ AND ... ] ]
  EXECUTE { FUNCTION | PROCEDURE } <em class="replaceable"><code>nom_fonction</code></em>()
  </pre></div>

## Description { id="id-1.9.3.63.5" }

<div class="pgContent"><p>
   <code class="command">CREATE EVENT TRIGGER</code> crée un nouveau trigger sur
   événement. À chaque fois que l'événement désigné intervient et que la
   condition <code class="literal">WHEN</code> associée au trigger est satisfaite,
   la fonction du trigger est exécutée. Pour une introduction générale aux
   triggers sur événement, voir <a class="xref" href="event-triggers.html" title="Chapitre 38. Triggers sur événement">Chapitre 38</a>. L'utilisateur
   qui crée un trigger sur événement devient son propriétaire.
  </p></div>

## Paramètres { id="id-1.9.3.63.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom à donner au nouveau trigger. Ce nom doit être unique sur la base
      de données.
     </p></dd><dt><span class="term"><em class="replaceable"><code>evenement</code></em></span></dt><dd><p>
      Le nom de l'événement qui déclenche un appel à la fonction donnée. Voir
      <a class="xref" href="event-trigger-definition.html" title="38.1. Aperçu du fonctionnement des triggers sur événement">Section 38.1</a> pour plus d'informations sur
      les noms d'événements.
     </p></dd><dt><span class="term"><em class="replaceable"><code>variable_filtre</code></em></span></dt><dd><p>
      Le nom d'une variable utilisée pour filtrer les événements. Ceci rend
      possible de restreindre l'exécution du trigger sur un sous-ensemble des
      cas dans lesquels ceci est supporté. Actuellement la seule valeur
      autorisée pour <em class="replaceable"><code>variable_filtre</code></em>
      est <code class="literal">TAG</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>valeur_filtre</code></em></span></dt><dd><p>
      Une liste de valeurs pour la <em class="replaceable"><code>variable_filtre</code></em> associée, pour laquelle le
      trigger sera déclenché. Pour <code class="literal">TAG</code>, cela signifie une
      liste de balises de commande (par exemple <code class="literal">'DROP
       FUNCTION'</code>).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_fonction</code></em></span></dt><dd><p>
      Une fonction fournie par un utilisateur, déclarée ne prendre aucun
      argument et renvoyant le type de données <code class="literal">event_trigger</code>.
     </p><p>
      Dans la syntaxe de <code class="literal">CREATE EVENT TRIGGER</code>, les mots
      clés <code class="literal">FUNCTION</code> et <code class="literal">PROCEDURE</code> sont
      équivalents mais la fonction référencée doit dans tous les cas être une
      fonction, et non pas une procédure. L'utilisation du mot-clé
      <code class="literal">PROCEDURE</code> est ici historique et dépréciée.
     </p></dd></dl></div></div>

## Notes { id="SQL-CREATEEVENTTRIGGER-NOTES" }

<div class="pgContent"><p>
   Seuls les superutilisateurs peuvent créer des triggers sur événement.
  </p><p>
   Les triggers sur événement sont désactivées en mode simple utilisateur (voir
   <a class="xref" href="app-postgres.html" title="postgres"><span class="refentrytitle"><span class="application">postgres</span></span></a>) ainsi que quand
   <a class="xref" href="runtime-config-client.html#GUC-EVENT-TRIGGERS">event_triggers</a> est configuré à
   <code class="literal">false</code>.
   Si un trigger sur événement erroné désactive
   la base de données à tel point que vous ne pouvez même pas supprimer le
   trigger, redémarrez le serveur avec <a class="xref" href="runtime-config-client.html#GUC-EVENT-TRIGGERS">event_triggers</a>
   configuré à <code class="literal">false</code> pour désactiver temporairement les
   triggers sur événement, ou redémarrez le serveur en mode simple
   utilisateur, et vous pourrez enfin supprimer le trigger.
  </p></div>

## Exemples { id="SQL-CREATEEVENTTRIGGER-EXAMPLES" }

<div class="pgContent"><p>
   Empêche l'exécution de toute commande <a class="link" href="ddl.html" title="Chapitre 5. Définition des données">DDL</a> :

   </p><pre class="programlisting">
CREATE OR REPLACE FUNCTION annule_toute_commande()
  RETURNS event_trigger
 LANGUAGE plpgsql
  AS $$
BEGIN
  RAISE EXCEPTION 'la commande % est désactivée', tg_tag;
END;
$$;

CREATE EVENT TRIGGER annule_ddl ON ddl_command_start
   EXECUTE FUNCTION annule_toute_commande();
   </pre><p>
  </p></div>

## Compatibilité { id="SQL-CREATEEVENTTRIGGER-COMPATIBILITY" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">CREATE EVENT TRIGGER</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.63.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altereventtrigger.html" title="ALTER EVENT TRIGGER"><span class="refentrytitle">ALTER EVENT TRIGGER</span></a>, <a class="xref" href="sql-dropeventtrigger.html" title="DROP EVENT TRIGGER"><span class="refentrytitle">DROP EVENT TRIGGER</span></a>, <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a></span></div>
