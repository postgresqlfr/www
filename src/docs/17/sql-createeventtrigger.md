---
title: "CREATE EVENT TRIGGER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE EVENT TRIGGER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createeventtrigger.html">18</a> / <strong>17</strong> / <a href="../16/sql-createeventtrigger.html">16</a> / <a href="../15/sql-createeventtrigger.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createdomain.html" title="CREATE DOMAIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE DOMAIN</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createeventtrigger.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createextension.html" title="CREATE EXTENSION">CREATE EXTENSION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATEEVENTTRIGGER"></a><div class="titlepage"></div><a id="id-1.9.3.63.1" class="indexterm"></a></div>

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

   </p></div>

```sql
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
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="SQL-CREATEEVENTTRIGGER-COMPATIBILITY" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">CREATE EVENT TRIGGER</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.63.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altereventtrigger.html" title="ALTER EVENT TRIGGER"><span class="refentrytitle">ALTER EVENT TRIGGER</span></a>, <a class="xref" href="sql-dropeventtrigger.html" title="DROP EVENT TRIGGER"><span class="refentrytitle">DROP EVENT TRIGGER</span></a>, <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createdomain.html" title="CREATE DOMAIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE DOMAIN</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createeventtrigger.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createextension.html" title="CREATE EXTENSION">CREATE EXTENSION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-createeventtrigger.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_event_trigger.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
