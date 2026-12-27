---
title: "29.1. Publication"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Publication</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/logical-replication-publication.html">17</a> / <a href="../16/logical-replication-publication.html">16</a> / <a href="../15/logical-replication-publication.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication.html" title="Chapitre 29. Réplication logique">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 29. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-subscription.html" title="29.2. Abonnement">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 29. Réplication logique </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 29.2. Abonnement</td></tr></table></div></div>

## 29\.1\. Publication { id="LOGICAL-REPLICATION-PUBLICATION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="logical-replication-publication.html#LOGICAL-REPLICATION-PUBLICATION-REPLICA-IDENTITY">29.1.1. Identité de réplicat</a></span></dt></dl></div><p>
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
   n'ont pas d'effet pour la commande <code class="command">TRUNCATE</code>. Voir <a class="xref" href="logical-replication-row-filter.html" title="29.4. Filtres de lignes">Section 29.4</a>.)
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
  </p></div>

### 29\.1\.1\. Identité de réplicat { id="LOGICAL-REPLICATION-PUBLICATION-REPLICA-IDENTITY" }

<div class="pgContent"><p>
    Une table publiée doit avoir une <em class="firstterm">identité de réplicat</em>
    configurée pour être capable de répliquer les opérations
    <code class="command">UPDATE</code> et <code class="command">DELETE</code>, pour que les lignes
    ciblées par les mises à jour ou suppressions puissent être identifiées sur
    l'abonné.
   </p><p>
    Par défaut, il s'agit de la clé primaire, s'il en existe une. Une contrainte
    d'unicité (avec quelques prérequis supplémentaires) peut aussi être
    configurée comme une identité de réplicat. Si la table n'a pas de contrainte
    convenable, alors son identité de réplicat peut être configurée à
    <code class="literal">FULL</code>, ce qui signifie que la ligne entière devient la
    clé. Quand l'identité de réplicat <code class="literal">FULL</code> est indiquée,
    les index peuvent être utilisés sur le côté abonné pour rechercher les
    lignes. Les index candidats doivent être des btree ou des hash, non
    partiels, et le champ le plus à gauche doit être une colonne (pas une
    expression) qui référence la colonne de la table publiée. Ces restrictions
    sur les propriétés de l'index (sans unicité) adhèrent à certaines des
    restrictions posées sur les clés primaires. Si aucun index ne convient,
    la recherche sur l'abonné peut être très inefficace, donc l'identité de
    réplicat <code class="literal">FULL</code> doit seulement être utilisée si aucune
    autre solution n'est possible.
   </p><p>
    Si une identité de réplicat autre que <code class="literal">FULL</code> est configuré
    sur le côté publieur, une identité de réplicat comprenant les mêmes colonnes
    ou moins de colonnes doit être configuré sur le côté abonné.
   </p><p>
    Les tables avec une identité de réplicat définie comme
    <code class="literal">NOTHING</code>, <code class="literal">DEFAULT</code> sans une clé
    primaire, ou <code class="literal">USING INDEX</code> avec une clé supprimée, ne
    peuvent pas prendre en compte des opérations <code class="command">UPDATE</code> ou
    <code class="command">DELETE</code> lorsqu'elles sont inclus dans une publication
    répliquant ces actions. Tenter de telles opérations résultera en une erreur
    sur le publieur.
   </p><p>
    Les opérations <code class="command">INSERT</code> peuvent s'exécuter quelque soit
    l'identité de réplicat.
   </p><p>
    Voir <a class="link" href="sql-altertable.html#SQL-ALTERTABLE-REPLICA-IDENTITY"><code class="literal">ALTER
    TABLE...REPLICA IDENTITY</code></a> pour des détails sur la
    configuration de l'identité de réplicat.
   </p></div>
