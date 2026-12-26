<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE EVENT TRIGGER</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createdomain.html" title="CREATE DOMAIN" /><link rel="next" href="sql-createextension.html" title="CREATE EXTENSION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE EVENT TRIGGER</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createdomain.html" title="CREATE DOMAIN">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createextension.html" title="CREATE EXTENSION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE DOMAIN </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE EXTENSION</td></tr></table></div><div class="refentry" id="SQL-CREATEEVENTTRIGGER"><div class="titlepage"></div><a id="id-1.9.3.63.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE EVENT TRIGGER</span></h2><p>CREATE EVENT TRIGGER — définir un nouveau trigger sur événement</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
CREATE EVENT TRIGGER <em class="replaceable"><code>nom</code></em>
  ON <em class="replaceable"><code>evenement</code></em>
  [ WHEN <em class="replaceable"><code>variable_filtre</code></em> IN (<em class="replaceable"><code>valeur_filtre</code></em> [, ... ]) [ AND ... ] ]
  EXECUTE { FUNCTION | PROCEDURE } <em class="replaceable"><code>nom_fonction</code></em>()
  </pre></div><div class="refsect1" id="id-1.9.3.63.5"><h2>Description</h2><p>
   <code class="command">CREATE EVENT TRIGGER</code> crée un nouveau trigger sur
   événement. À chaque fois que l'événement désigné intervient et que la
   condition <code class="literal">WHEN</code> associée au trigger est satisfaite,
   la fonction du trigger est exécutée. Pour une introduction générale aux
   triggers sur événement, voir <a class="xref" href="event-triggers.html" title="Chapitre 40. Triggers sur événement">Chapitre 40</a>. L'utilisateur
   qui crée un trigger sur événement devient son propriétaire.
  </p></div><div class="refsect1" id="id-1.9.3.63.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom à donner au nouveau trigger. Ce nom doit être unique sur la base
      de données.
     </p></dd><dt><span class="term"><em class="replaceable"><code>evenement</code></em></span></dt><dd><p>
      Le nom de l'événement qui déclenche un appel à la fonction donnée. Voir
      <a class="xref" href="event-trigger-definition.html" title="40.1. Aperçu du fonctionnement des triggers sur événement">Section 40.1</a> pour plus d'informations sur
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
     </p></dd></dl></div></div><div class="refsect1" id="SQL-CREATEEVENTTRIGGER-NOTES"><h2>Notes</h2><p>
   Seuls les superutilisateurs peuvent créer des triggers sur événement.
  </p><p>
   Les triggers sur événement sont désactivées en mode simple utilisateur (voir
   <a class="xref" href="app-postgres.html" title="postgres"><span class="refentrytitle"><span class="application">postgres</span></span></a>). Si un trigger sur événement erroné désactive
   la base de données à tel point que vous ne pouvez même pas supprimer le
   trigger, redémarrez le serveur en mode simple utilisateur et vous pourrez
   enfin le faire.
  </p></div><div class="refsect1" id="SQL-CREATEEVENTTRIGGER-EXAMPLES"><h2>Exemples</h2><p>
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
  </p></div><div class="refsect1" id="SQL-CREATEEVENTTRIGGER-COMPATIBILITY"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">CREATE EVENT TRIGGER</code> dans le
   standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.63.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-altereventtrigger.html" title="ALTER EVENT TRIGGER"><span class="refentrytitle">ALTER EVENT TRIGGER</span></a>, <a class="xref" href="sql-dropeventtrigger.html" title="DROP EVENT TRIGGER"><span class="refentrytitle">DROP EVENT TRIGGER</span></a>, <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a></span></div></div></div></body></html>