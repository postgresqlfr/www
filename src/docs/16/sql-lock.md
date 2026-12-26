<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>LOCK</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-load.html" title="LOAD" /><link rel="next" href="sql-merge.html" title="MERGE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">LOCK</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-load.html" title="LOAD">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-merge.html" title="MERGE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">LOAD </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> MERGE</td></tr></table></div><div class="refentry" id="SQL-LOCK"><div class="titlepage"></div><a id="id-1.9.3.155.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">LOCK</span></h2><p>LOCK — verrouiller une table</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">LOCK [ TABLE ] [ ONLY ] <em class="replaceable"><code>nom</code></em> [ * ] [, ...] [ IN <em class="replaceable"><code>mode_verrou</code></em> MODE ] [ NOWAIT ]

<span class="phrase">où <em class="replaceable"><code>mode_verrou</code></em> peut être :</span>

    ACCESS SHARE | ROW SHARE | ROW EXCLUSIVE | SHARE UPDATE EXCLUSIVE | SHARE | SHARE ROW EXCLUSIVE | EXCLUSIVE | ACCESS EXCLUSIVE
  </pre></div><div class="refsect1" id="id-1.9.3.155.5"><h2>Description</h2><p>
   <code class="command">LOCK TABLE</code> prend un verrou de niveau table, attendant
   si nécessaire que tout verrou conflictuel soit relâché. Si
   <code class="literal">NOWAIT</code> est spécifié, <code class="command">LOCK TABLE</code>
   n'attend pas l'acquisition du verrou désiré : s'il ne peut pas être
   obtenu immédiatement, la commande est annulée et une erreur est émise. Une
   fois obtenu, le verrou est conservé jusqu'à la fin de la transaction en cours.
   (Il n'y a pas de commande <code class="command">UNLOCK TABLE</code> ; les verrous
   sont systématiquement relâchés à la fin de la transaction.)
  </p><p>
   Quand une vue est verrouillée, toutes les relations apparaissant dans la
   requête de définition de la vue sont aussi verrouillée récursivement avec
   le même mode de verrou.
  </p><p>
   Lors de l'acquisition automatique de verrous pour les commandes qui
   référencent des tables, <span class="productname">PostgreSQL</span> utilise
   toujours le mode de verrou le moins restrictif possible. <code class="command">LOCK
    TABLE</code> est utilisable lorsqu'il est nécessaire d'obtenir des
   verrous plus restrictifs.
  </p><p>
   Soit, par exemple, une application qui exécute
   une transaction de niveau d'isolation <code class="literal">READ COMMITTED</code>. Pour
   s'assurer que les données de la table sont immuables pendant toute la durée
   de la transaction, un verrou <code class="literal">SHARE</code> de niveau table
   peut être obtenu avant d'effectuer la requête. Cela empêche toute modification
   concurrente des données. Cela assure également que toute lecture intervenant
   ensuite sur la table accède à la même vue des données validées. En effet, un
   verrou <code class="literal">SHARE</code> entre en conflit avec le verrou
   <code class="literal">ROW EXCLUSIVE</code> pris par les modificateurs et l'instruction
   <code class="command">LOCK TABLE <em class="replaceable"><code>nom</code></em> IN SHARE MODE</code>
   attend que tout détenteur concurrent de verrous de mode
   <code class="literal">ROW EXCLUSIVE</code> valide ou annule. De ce fait, une fois le verrou obtenu,
   il ne reste aucune écriture non validée en attente ; de plus, aucune ne peut
   commencer tant que le verrou acquis n'est pas relâché.
  </p><p>
   Pour obtenir un effet similaire lors de l'exécution d'une transaction de
   niveau d'isolation <code class="literal">REPEATABLE READ</code> ou <code class="literal">SERIALIZABLE</code>,
   il est nécessaire d'exécuter l'instruction
   <code class="command">LOCK TABLE</code> avant toute instruction
   <code class="command">SELECT</code> ou de modification de données. La vue des données
   utilisée par une transaction
   <code class="literal">REPEATABLE READ</code> or <code class="literal">SERIALIZABLE</code> est figée au moment où débute la
   première instruction <code class="command">SELECT</code> ou de modification des données.
   Un <code class="command">LOCK TABLE</code> ultérieur empêche encore les écritures concurrentes
    --  mais il n'assure pas que la transaction lit les dernières données validées.
  </p><p>
   Si une telle transaction modifie les données de la table,
   elle doit utiliser le mode de verrou <code class="literal">SHARE ROW EXCLUSIVE</code> au
   lieu du mode <code class="literal">SHARE</code>. Cela assure l'exécution d'une seule
   transaction de ce type à la fois. Sans cela, une situation de verrou mort est
   possible : deux transactions peuvent acquérir le mode
   <code class="literal">SHARE</code> et être ensuite incapables d'acquérir aussi le mode
   <code class="literal">ROW EXCLUSIVE</code> pour réellement effectuer leurs mises à jour.
   (Les verrous d'une transaction ne sont jamais en conflit. Une
   transaction peut de ce fait acquérir le mode <code class="literal">ROW EXCLUSIVE</code>
   alors qu'elle détient le mode <code class="literal">SHARE</code>
    --  mais pas si une autre transaction détient le
   mode <code class="literal">SHARE</code>.) Pour éviter les verrous bloquants, il est
   préférable que toutes les transactions qui acquièrent des verrous sur les
   mêmes objets le fassent dans le même ordre. De plus si de multiples modes
   de verrous sont impliqués pour un même objet, le verrou de mode le plus
   restrictif doit être acquis le premier.
  </p><p>
   Plus d'informations sur les modes de verrou et les stratégies de verrouillage
   sont disponibles dans <a class="xref" href="explicit-locking.html" title="13.3. Verrouillage explicite">Section 13.3</a>.
  </p></div><div class="refsect1" id="id-1.9.3.155.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une table à verrouiller (éventuellement qualifié du nom du
      schéma). Si <code class="literal">ONLY</code> est précisé avant le nom de la table,
      seule cette table est verrouillée. Dans le cas contraire, la table et
      toutes ses tables filles (si elle en a) sont verrouillées. En option,
      <code class="literal">*</code> peut être placé après le nom de la table pour indiquer
      explicitement que les tables filles sont inclues.
     </p><p>
      La commande <code class="literal">LOCK a, b;</code> est équivalente à <code class="literal">LOCK a; LOCK
       b;</code>. Les tables sont verrouillées une par une dans l'ordre
      précisé par la commande <code class="command">LOCK TABLE</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>modeverrou</code></em></span></dt><dd><p>
      Le mode de verrou précise les verrous avec lesquels ce verrou entre en conflit.
      Les modes de verrou sont décrits dans <a class="xref" href="explicit-locking.html" title="13.3. Verrouillage explicite">Section 13.3</a>.
     </p><p>
      Si aucun mode de verrou n'est précisé,
      <code class="literal">ACCESS EXCLUSIVE</code>, mode le plus restrictif, est utilisé.
     </p></dd><dt><span class="term"><code class="literal">NOWAIT</code></span></dt><dd><p>
      <code class="command">LOCK TABLE</code> n'attend pas que les verrous
      conflictuels soient relâchés : si le verrou indiqué ne peut être
      acquis immédiatement sans attente, la transaction est annulée.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.155.7"><h2>Notes</h2><p>
   Pour verrouiller une table, l'utilisateur doit avoir le bon droit pour
   le <em class="replaceable"><code>mode_verrou</code></em> indiqué
   ou être le propriétaire de la table ou encore être un superutilisateur.
   Si l'utilisateur a les droits
   <code class="literal">UPDATE</code>, <code class="literal">DELETE</code> ou
   <code class="literal">TRUNCATE</code> sur la table, tout <em class="replaceable"><code>mode_verrou</code></em> est autorisé. Si l'utilisateur
   a le droit <code class="literal">INSERT</code> sur la table, <code class="literal">ROW EXCLUSIVE
   MODE</code> (ou un mode plus fiable comme décrit dans <a class="xref" href="explicit-locking.html" title="13.3. Verrouillage explicite">Section 13.3</a>) est autorisé. Si un utilisateur a le droit
   <code class="literal">SELECT</code> sur la table, <code class="literal">ACCESS SHARE
   MODE</code> est autorisé.
  </p><p>
   L'utilisateur réalisant un verrou sur la vue doit avoir le droit
   correspondant sur la vue. De plus, par défaut, le propriétaire de la vue doit
   avoir les droits correspondants sur les relations de base sous-jacentes mais
   l'utilisateur réalisant le verrou n'a pas besoin de ces droits.  Néanmoins,
   si la vue a l'option <code class="literal">security_invoker</code> configurée à
   <code class="literal">true</code> (voir <a class="link" href="sql-createview.html" title="CREATE VIEW"><code class="command">CREATE
   VIEW</code></a>), l'utilisateur réalisant le verrou, plutôt que le
   propriétaire de la vue, doit avoir les droits adéquats pour les relations
   sous-jacentes.
  </p><p>
   <code class="command">LOCK TABLE</code> est inutile à l'extérieur d'un bloc de
   transaction : le verrou est détenu jusqu'à la fin de l'instruction.
   Du coup, <span class="productname">PostgreSQL</span> renvoie une erreur si
   <code class="command">LOCK</code> est utilisé en dehors d'un bloc de transaction.
   Utilisez <a class="link" href="sql-begin.html" title="BEGIN"><code class="command">BEGIN</code></a> et
   <a class="link" href="sql-commit.html" title="COMMIT"><code class="command">COMMIT</code></a>
   (ou <a class="link" href="sql-rollback.html" title="ROLLBACK"><code class="command">ROLLBACK</code></a>) pour
   définir un bloc de transaction.
  </p><p>
   <code class="command">LOCK TABLE</code> ne concernent que les verrous de niveau table.
   Les noms de mode contenant <code class="literal">ROW</code> sont donc tous mal nommés. Ces
   noms de modes doivent généralement être compris comme indiquant l'intention de
   l'utilisateur d'acquérir des verrous de niveau ligne à l'intérieur de la
   table verrouillée. Le mode <code class="literal">ROW EXCLUSIVE</code> est également un verrou
   de table partageable. Tous les modes de verrou ont des
   sémantiques identiques en ce qui concerne <code class="command">LOCK TABLE</code> ;
   ils ne diffèrent que dans les règles de conflit entre les modes. Pour des
   informations sur la façon d'acquérir un vrai verrou de niveau ligne, voir
   <a class="xref" href="explicit-locking.html#LOCKING-ROWS" title="13.3.2. Verrous au niveau ligne">Section 13.3.2</a> et
   <a class="xref" href="sql-select.html#SQL-FOR-UPDATE-SHARE" title="Clause de verrouillage">Clause de verrouillage</a>
   dans la documentation de référence de <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
  </p></div><div class="refsect1" id="id-1.9.3.155.8"><h2>Exemples</h2><p>
   Obtenir un verrou <code class="literal">SHARE</code> sur une table avec clé primaire avant
   de réaliser des insertions dans une table disposant de la clé
   étrangère :

   </p><pre class="programlisting">BEGIN WORK;
LOCK TABLE films IN SHARE MODE;
SELECT id FROM films
    WHERE nom = 'Star Wars : Episode I - La menace fantôme';
-- Effectuer un ROLLBACK si aucun enregistrement n'est retourné
INSERT INTO commentaires_films VALUES
    (_id_, 'SUPER ! Je l''attendais depuis si longtemps !');
COMMIT WORK;
   </pre><p>
  </p><p>
   Prendre un verrou <code class="literal">SHARE ROW EXCLUSIVE</code> sur une table avec clé
   primaire lors du début des opérations de suppression :

   </p><pre class="programlisting">BEGIN WORK;
LOCK TABLE films IN SHARE ROW EXCLUSIVE MODE;
DELETE FROM commentaires_films WHERE id IN
    (SELECT id FROM films WHERE score &lt; 5);
DELETE FROM films WHERE score &lt; 5;
COMMIT WORK;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.155.9"><h2>Compatibilité</h2><p>
   <code class="command">LOCK TABLE</code> n'existe pas dans le standard SQL. À la
   place, il utilise <code class="command">SET TRANSACTION</code> pour spécifier les niveaux
   de concurrence entre transactions. <span class="productname">PostgreSQL</span> en
   dispose également ; voir
   <a class="xref" href="sql-set-transaction.html" title="SET TRANSACTION"><span class="refentrytitle">SET TRANSACTION</span></a> pour les détails.
  </p><p>
   À l'exception des modes de verrous <code class="literal">ACCESS SHARE</code>,
   <code class="literal">ACCESS EXCLUSIVE</code> et <code class="literal">SHARE UPDATE EXCLUSIVE</code>,
   les modes de verrou <span class="productname">PostgreSQL</span> et la syntaxe
   <code class="command">LOCK TABLE</code> sont compatibles avec ceux présents dans
   <span class="productname">Oracle</span>.
  </p></div></div></div></body></html>