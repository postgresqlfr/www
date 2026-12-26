<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>TRUNCATE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-start-transaction.html" title="START TRANSACTION" /><link rel="next" href="sql-unlisten.html" title="UNLISTEN" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">TRUNCATE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-start-transaction.html" title="START TRANSACTION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-unlisten.html" title="UNLISTEN">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">START TRANSACTION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> UNLISTEN</td></tr></table></div><div class="refentry" id="SQL-TRUNCATE"><div class="titlepage"></div><a id="id-1.9.3.181.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">TRUNCATE</span></h2><p>TRUNCATE — vide une table ou un ensemble de tables</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">TRUNCATE [ TABLE ] [ ONLY ] <em class="replaceable"><code>nom</code></em> [ * ] [, ... ]
    [ RESTART IDENTITY | CONTINUE IDENTITY ] [ CASCADE | RESTRICT ]
  </pre></div><div class="refsect1" id="id-1.9.3.181.5"><h2>Description</h2><p>
   La commande <code class="command">TRUNCATE</code> supprime rapidement toutes les
   lignes d'un ensemble de tables. Elle a le même effet qu'un
   <code class="command">DELETE</code> non qualifié sur chaque table, mais comme elle ne
   parcourt par la table, elle est plus rapide. De plus, elle récupère
   immédiatement l'espace disque, évitant ainsi une opération
   <code class="command">VACUUM</code>. Cette commande est particulièrement utile pour
   les tables volumineuses.
  </p></div><div class="refsect1" id="id-1.9.3.181.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une table à vider (pouvant être qualifié par le schéma). Si la
      clause <code class="literal">ONLY</code> est précisée avant le nom de la table,
      seule cette table est tronquée. Dans le cas contraire, la table et toutes
      ses tables filles (si elle en a) sont tronquées. En option,
      <code class="literal">*</code> peut être ajouté après le nom de la table pour
      indiquer explicitement que les tables filles sont inclues.
     </p></dd><dt><span class="term"><code class="literal">RESTART IDENTITY</code></span></dt><dd><p>
      Redémarre les séquences intégrées aux colonnes des tables tronquées.
     </p></dd><dt><span class="term"><code class="literal">CONTINUE IDENTITY</code></span></dt><dd><p>
      Ne change pas la valeur des séquences. C'est la valeur par défaut.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Vide toutes les tables qui ont des références de clés étrangères sur une
      des tables nommées et sur toute table ajoutée au groupe à cause du
      <code class="literal">CASCADE</code>.
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse le vidage si une des tables a des références de clés étrangères
      sur une table qui ne sont pas listées dans la commande. Cette option est
      active par défaut.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.181.7"><h2>Notes</h2><p>
   Vous devez avoir le droit <code class="literal">TRUNCATE</code> sur la table que vous
   voulez tronquer.
  </p><p>
   <code class="command">TRUNCATE</code> nécessite un verrou d'accès exclusif
   (<code class="literal">ACCESS EXCLUSIVE</code>) sur chaque table qu'il traite, ce qui
   bloque toutes les autres opérations en parallèle sur cette table. Quand
   <code class="literal">RESTART IDENTITY</code> est spécifié, toutes les séquences qui
   doivent être réinitialisées ont un verrou exclusif. Si un
   accès concurrent est nécessaire, alors la commande
   <code class="command">DELETE</code> doit être utilisée.
  </p><p>
   <code class="command">TRUNCATE</code> ne peut pas être utilisé sur une table
   référencée par d'autres tables au travers de clés étrangères, sauf si ces
   tables sont aussi comprises dans la commande. Dans le cas contraire, la
   vérification nécessiterait des parcours complets de tables, ce qui n'est pas
   le but de la commande <code class="command">TRUNCATE</code>. L'option
   <code class="literal">CASCADE</code> est utilisable pour inclure automatiquement
   toutes les tables dépendantes  --  faites attention lorsque vous utilisez
   cette option parce que vous pourriez perdre des données que vous auriez
   souhaitez conserver ! Notez en particulier que, quand la table à
   tronquer est une partition, les partitions filles ne sont pas touchées mais
   la cascade survient pour toutes les tables référencées et toutes leurs
   partitions sans distinction.
  </p><p>
   <code class="command">TRUNCATE</code> ne déclenchera aucun trigger <code class="literal">ON
    DELETE</code> qui pourrait exister sur les tables. Par contre, il
   déclenchera les triggers <code class="literal">ON TRUNCATE</code>. Si des triggers
   <code class="literal">ON TRUNCATE</code> sont définis sur certaines des tables,
   alors tous les triggers <code class="literal">BEFORE TRUNCATE</code> sont déclenchés
   avant que le troncage n'intervienne, et tous les triggers <code class="literal">AFTER
    TRUNCATE</code> sont déclenchés après la réalisation du dernier
   troncage et toutes les séquences sont réinitialisées. Les triggers se
   déclencheront dans l'ordre de traitement des
   tables (tout d'abord celles listées dans la commande, puis celles ajoutées
   à cause des cascades).
  </p><p>
   <code class="command">TRUNCATE</code> n'est pas sûre au niveau MVCC. Après la
   troncature, la table apparaîtra vide aux transactions concurrentes si elles
   utilisent une image prise avant la troncature. Voir <a class="xref" href="mvcc-caveats.html" title="13.6. Avertissements">Section 13.6</a> pour plus de détails.
  </p><p>
   <code class="command">TRUNCATE</code> est compatible avec le système des transactions.
   Les données seront toujours disponibles si la transaction est annulée.
  </p><p>
   Quand <code class="literal">RESTART IDENTITY</code> est spécifié, les opérations
   <code class="command">ALTER SEQUENCE RESTART</code> impliquées sont aussi réalisées
   de façon transactionnelles. Autrement dit, elles seront annulées si la
   transaction n'est pas validée. Faites attention au fait que si
   des opérations supplémentaires sur les séquences impliquées est faite avant
   l'annulation de la transaction, les effets de ces opérations sur les
   séquences seront aussi annulés mais pas les effets sur
   <code class="function">currval()</code> ; autrement dit, après la transaction,
   <code class="function">currval()</code> continuera à refléter la dernière valeur de
   la séquence obtenue au sein de la transaction échouée, même si la séquence
   elle-même pourrait ne plus être en adéquation avec cela. C'est similaire
   au comportement habituel de <code class="function">currval()</code> après une
   transaction échouée.
  </p><p>
   <code class="command">TRUNCATE</code> peut être utilisé pour les tables distantes si
   c'est supporté par le <span class="quote">« <span class="quote">Foreign Data Wrapper</span> »</span>. Voir, par exemple,
   <a class="xref" href="postgres-fdw.html" title="F.38. postgres_fdw -- accéder à des données enregistrées dans des serveurs PostgreSQL externes">postgres_fdw</a>.
  </p></div><div class="refsect1" id="id-1.9.3.181.8"><h2>Exemples</h2><p>
   Vider les tables <code class="literal">grossetable</code> et
   <code class="literal">grandetable</code> :

   </p><pre class="programlisting">TRUNCATE grossetable, grandetable;
   </pre><p>
  </p><p>
   La même chose, en réinitialisant les générateurs des séquences
   associées :

   </p><pre class="programlisting">
TRUNCATE bigtable, fattable RESTART IDENTITY;
   </pre><p>
  </p><p>
   Vide la table <code class="literal">uneautretable</code>, et cascade cela à toutes
   les tables qui référencent <code class="literal">uneautretable</code> via des
   contraintes de clés étrangères :

   </p><pre class="programlisting">
TRUNCATE uneautretable CASCADE;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.181.9"><h2>Compatibilité</h2><p>
   Le standard SQL:2008 inclut une commande <code class="command">TRUNCATE</code> avec la
   syntaxe <code class="literal">TRUNCATE TABLE <em class="replaceable"><code>nom_table</code></em></code>.
   Les clauses <code class="literal">CONTINUE IDENTITY</code>/<code class="literal">RESTART IDENTITY</code>
   font aussi partie du standard mais ont une signification légèrement différente,
   quoique en rapport. Certains des comportements de concurrence de cette commande
   sont laissés au choix de l'implémentation par le standard, donc les notes
   ci-dessus doivent être comprises et comparées avec les autres implémentations
   si nécessaire.
  </p></div><div class="refsect1" id="id-1.9.3.181.10"><h2>Voir également</h2><span class="simplelist"><a class="xref" href="sql-delete.html" title="DELETE"><span class="refentrytitle">DELETE</span></a></span></div></div></div></body></html>