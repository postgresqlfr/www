<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>31.1. Publication</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="logical-replication.html" title="Chapitre 31. Réplication logique" /><link rel="next" href="logical-replication-subscription.html" title="31.2. Abonnement" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Publication</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication.html" title="Chapitre 31. Réplication logique">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 31. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-subscription.html" title="31.2. Abonnement">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 31. Réplication logique </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 31.2. Abonnement</td></tr></table></div><div class="sect1" id="LOGICAL-REPLICATION-PUBLICATION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">31.1. Publication <a href="#LOGICAL-REPLICATION-PUBLICATION" class="id_link">#</a></h2></div></div></div><p>
   Une <em class="firstterm">publication</em> peut être définie sur n'importe quel
   serveur primaire de réplication physique. Le nœud sur laquelle la
   publication est définie est nommé <em class="firstterm">publieur</em>. Une
   publication est un ensemble de modifications générées par une table ou un
   groupe de tables et peut aussi être défini comme un ensemble de modifications
   ou un ensemble de réplication. Chaque publication existe au sein d'une seule
   base de données.
  </p><p>
   Les publications sont différenciées du schéma et n'ont pas d'impact sur la
   manière dont la base est accédée. Chaque table peut être ajoutée à
   différentes publications au besoin. Actuellement, les publications ne
   contiennent que les tables et toutes les tables d'un schéma. Les objets
   doivent être ajoutés explicitement, sauf si la publication a été créée pour
   toutes les tables (<code class="literal">ALL TABLES</code>).
  </p><p>
   Les publications peuvent choisir de limiter les changements qu'elles
   produisent avec n'importe quelle combinaison de <code class="command">INSERT</code>,
   <code class="command">UPDATE</code>, <code class="command">DELETE</code> et
   <code class="command">TRUNCATE</code>, ceci d'une façon similaire à l'activation de
   triggers en fonction d'un certain type d'événement. Par défaut, tous les
   types d'opération sont répliqués. Ces spécifications de publication
   s'appliquent seulement pour les opérations DML ; elles n'affectent pas
   la copie initiale de synchronisation des données. (Les filtres de ligne
   n'ont pas d'effet pour la commande <code class="command">TRUNCATE</code>. Voir <a class="xref" href="logical-replication-row-filter.html" title="31.3. Filtres de lignes">Section 31.3</a>.)
  </p><p>
   Une table publiée doit avoir une <em class="firstterm">identité de réplication</em>
   configurée pour être capable de répliquer des opérations
   <code class="command">UPDATE</code> et <code class="command">DELETE</code>, pour que les lignes
   appropriées à modifier ou supprimer puissent être identifiées du côté de
   l'abonné. Par défaut, il s'agit de la clé primaire, si elle existe. Un autre
   index d'unicité (avec quelques prérequis supplémentaires) peut aussi être
   configuré du côté de l'abonné. Si la table n'a pas de clé convenable, alors
   elle peut être configurée pour l'identité de réplica <code class="literal">FULL</code>,
   ce qui signifie que la ligne entière devient la clé.
   Lorsque l'identité de réplica est spécifiée à <code class="literal">FULL</code>,
   des index peuvent être utilisés du côté de l'abonné pour rechercher des lignes.
   Ces index candidats doivent être de type btree, non-partiels, et le champ d'index le plus à gauche
   doit être une colonne (pas une expression) qui référencie la colonne de la table publiée. Ces
   restrictions sur les propriétés non-unique de l'index correspondent à certaines des restrictions
   renforcées par des clés primaires. S'il n'y a pas d'index approprié, la recherche côté abonné
   peut être très peu efficace, par conséquent l'identité de réplica <code class="literal">FULL</code>
   devrait seulement être utilisée comme solution de repli si aucune autre solution n'est
   disponible. Si une identité de réplication est différente de
   <code class="literal">FULL</code> du côté du publieur, une identité de réplication
   comprenant les mêmes colonnes, ou moins de colonnes, peut aussi être
   configuré du côté de l'abonné. Voir <a class="xref" href="sql-altertable.html#SQL-ALTERTABLE-REPLICA-IDENTITY"><code class="literal">REPLICA IDENTITY</code></a> pour les détails sur la
   configuration de l'identité de réplication. Si une table sans identité de
   réplication est ajoutée à une publication qui réplique les opérations
   <code class="command">UPDATE</code> ou <code class="command">DELETE</code>, alors les opérations
   <code class="command">UPDATE</code> ou <code class="command">DELETE</code> suivantes causeront une
   erreur sur le publieur. Les opérations <code class="command">INSERT</code> peuvent se
   réaliser quelle que soit l'identité de réplication.
  </p><p>
   Chaque publication peut avoir plusieurs abonnés.
  </p><p>
   Une publication est créée en utilisant la commande <a class="link" href="sql-createpublication.html" title="CREATE PUBLICATION"><code class="command">CREATE PUBLICATION</code></a>
   et peut ensuite être modifiée ou supprimée en utilisant la commande
   correspondante.
  </p><p>
   Les tables individuelles peuvent être ajoutées ou supprimées dynamiquement en
   utilisant <a class="link" href="sql-alterpublication.html" title="ALTER PUBLICATION"><code class="command">ALTER
   PUBLICATION</code></a>. Les opérations <code class="literal">ADD TABLE</code> et
   <code class="literal">DROP TABLE</code> sont toutes les deux transactionnelles ;
   de ce fait, une table va commencer ou arrêter de répliquer dans le bon
   instantané seulement une fois que la transaction a été validée.
  </p></div></div></body></html>