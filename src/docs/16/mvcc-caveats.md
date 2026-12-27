---
title: "13.6. Avertissements"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="mvcc.html">Contrôle d'accès simultané</a></span> » <span class="breadcrumb-node">Avertissements</span><div class="supported-versions">Supported Versions: <a href="../18/mvcc-caveats.html">18</a> / <a href="../17/mvcc-caveats.html">17</a> / <strong>16</strong> / <a href="../15/mvcc-caveats.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="mvcc-serialization-failure-handling.html" title="13.5. Gestion des échecs de sérialisation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="locking-indexes.html" title="13.7. Verrous et index">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">13.5. Gestion des échecs de sérialisation </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 13.7. Verrous et index</td></tr></table></div></div>

## 13\.6\. Avertissements { id="MVCC-CAVEATS" }

<div class="pgContent"><p>
   Certaines commandes DDL, actuellement seulement
   <a class="link" href="sql-truncate.html" title="TRUNCATE"><code class="command">TRUNCATE</code></a> et les formes
   d'<a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE</code></a>
   qui réécrivent la table, ne sont pas sûres au niveau MVCC. Ceci signifie
   que, après la validation d'une troncature ou d'une réécriture, la table
   apparaîtra vide aux transactions concurrentes si elles utilisaient une
   image de la base datant d'avant la validation de la commande DDL. Ceci ne
   sera un problème que pour une transaction qui n'a pas encore accédé à la
   table en question avant le lancement de la commande DDL  --  toute
   transaction qui a fait cela détiendra au moins un verrou de type
   <code class="literal">ACCESS SHARE</code> sur la table, ce qui bloquera la commande
   DDL jusqu'à la fin de la transaction. Donc ces commandes ne causeront pas
   d'incohérence apparente dans le contenu de la table pour des requêtes
   successives sur la table cible, mais elles seront la cause d'incohérence
   visible entre le contenu de la table cible et les autres tables de la
   base.
  </p><p>
   L'accès interne aux catalogues système n'est pas faite en utilisant le
   niveau d'isolation de la transaction actuelle. Ceci signifie que les objets
   de base nouvellement créés, comme des tables, sont visibles aux
   transactions concurrentes en Repeatable Read et en Serializable, même si
   les lignes qu'elles contiennent ne le sont pas. À l'inverse les requêtes
   qui examinent les catalogues systèmes ne voient pas les lignes représentant
   les objets créés en concurrence dans les plus haut niveaux d'isolation.
  </p></div>
