---
title: "29.6. Réplication d'une colonne générée"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Réplication d'une colonne générée</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication-col-lists.html" title="29.5. Listes de colonnes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 29. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-conflicts.html" title="29.7. Conflits">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">29.5. Listes de colonnes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 29.7. Conflits</td></tr></table></div></div>

## 29\.6\. Réplication d'une colonne générée { id="LOGICAL-REPLICATION-GENCOLS" }

<div class="pgContent"><p>
   Typiquement, une table sur un abonné doit être définie de la même façon que
   sur le publieur, donc si une table sur le publieur a une <a class="link" href="ddl-generated-columns.html" title="5.4. Colonnes générées"><code class="literal">colonne GENERATED</code></a>,
   alors la table sur l'abonné aura une colonne générée correspondante. Dans ce
   cas, c'est la valeur de la colonne générée sur l'abonné qui est utilisée.
  </p><p>
   Par exemple, notez ci-dessous que la valeur de la colonne générée sur la
   table côté abonné vient du calcul de la colonne sur l'abonné.
</p><pre class="programlisting">
/* pub # */ CREATE TABLE tab_gen_to_gen (a int, b int GENERATED ALWAYS AS (a + 1) STORED);
/* pub # */ INSERT INTO tab_gen_to_gen VALUES (1),(2),(3);
/* pub # */ CREATE PUBLICATION pub1 FOR TABLE tab_gen_to_gen;
/* pub # */ SELECT * FROM tab_gen_to_gen;
 a | b
---+---
 1 | 2
 2 | 3
 3 | 4
(3 rows)

/* sub # */ CREATE TABLE tab_gen_to_gen (a int, b int GENERATED ALWAYS AS (a * 100) STORED);
/* sub # */ CREATE SUBSCRIPTION sub1 CONNECTION 'dbname=test_pub' PUBLICATION pub1;
/* sub # */ SELECT * from tab_gen_to_gen;
 a | b
---+----
 1 | 100
 2 | 200
 3 | 300
(3 rows)
</pre><p>
  </p><p>
   En fait, avant la version 18, la réplication logique ne publie jamais les
   colonnes de type <code class="literal">GENERATED</code>.
  </p><p>
   Mais répliquer une colonne générée vers une colonne standard peut parfois
   être souhaitable.
   </p><div class="tip"><h3 class="title">Astuce</h3><p>
     Cette fonctionnalité pourrait être utile lors de la réplication de données
     vers une base autre que PostgreSQL via un plugin de sortie, tout
     spécialement si la base cible ne prend pas en compte les colonnes générées.
    </p></div><p>
  </p><p>
   Les colonnes générées ne sont pas publiées par défaut mais les utilisateurs
   peuvent opter pour la publication des colonnes générées stockées comme
   pour les colonnes standards.
  </p><p>
   Il existe deux façons de le faire :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Configurer le paramètre <code class="command">PUBLICATION</code>
       <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH-GENERATED-COLUMNS">
       <code class="literal">publish_generated_columns</code></a> à <code class="literal">stored</code>.
       Ceci force la réplication logique de PostgreSQL à publier les colonnes
       générées stockées actuelles et futures des tables de la publication.
      </p></li><li class="listitem"><p>
       Spécifier une <a class="link" href="logical-replication-col-lists.html" title="29.5. Listes de colonnes">liste de
       colonnes</a> d'une table pour nommer explicitement les colonnes
       générées stockées à publier.
      </p><div class="note"><h3 class="title">Note</h3><p>
        Lors de la détermination des colonnes à publier, une liste de colonnes
        a la priorité, surchargeant les effets du paramètre
        <code class="literal">publish_generated_columns</code>.
       </p></div></li></ul></div><p>
  </p><p>
   La table suivante résume le comportement quand des colonnes générées sont
   impliquées dans la réplication logique. Les résultats sont affichés quand
   la publication des colonnes générées est activée et quand elle est
   désactivée.
  </p><div class="table" id="LOGICAL-REPLICATION-GENCOLS-TABLE-SUMMARY"><p class="title"><strong>Tableau 29.2. Résumé du résultat de réplication</strong></p><div class="table-contents"><table class="table" summary="Résumé du résultat de réplication" border="1"><colgroup><col /><col /><col /><col /></colgroup><thead><tr><th>Colonnes générées publiées ?</th><th>Colonne côté publieur</th><th>Colonne côté abonné</th><th>Résultat</th></tr></thead><tbody><tr><td>Non</td><td>GENERATED</td><td>GENERATED</td><td>La colonne côté publieur n'est pas répliquée. Utilise la valeur de la colonne côté abonné.</td></tr><tr><td>Non</td><td>GENERATED</td><td>standard</td><td>La colonne côté publieur n'est pas répliquée. Utilise la valeur par défaut de la colonne côté abonné.</td></tr><tr><td>Non</td><td>GENERATED</td><td>--manquante--</td><td>La colonne côté publieur n'est pas répliquée. Rien ne se passe.</td></tr><tr><td>Oui</td><td>GENERATED</td><td>GENERATED</td><td>ERREUR. Non pris en compte.</td></tr><tr><td>Oui</td><td>GENERATED</td><td>standard</td><td>La colonne côté publieur est répliquée sur la colonne côté abonné.</td></tr><tr><td>Oui</td><td>GENERATED</td><td>--manquante--</td><td>ERREUR. La colonne est rapportée comme manquant côté abonné.</td></tr></tbody></table></div></div><br class="table-break" /><div class="warning"><h3 class="title">Avertissement</h3><p>
    Il n'y a actuellement pas de prise en compte des souscriptions comprenant
    plusieurs publications où la même table est publiée avec des listes de
    colonnes différentes. Voir <a class="xref" href="logical-replication-col-lists.html" title="29.5. Listes de colonnes">Section 29.5</a>.
   </p><p>
    Cette même situation peut survenir si une publication a publié des colonnes
    générées alors qu'une autre publication dans le même abonnement n'a pas
    publiée les colonnes générées pour la même table.
   </p></div><div class="note"><h3 class="title">Note</h3><p>
    Si l'abonné est d'une version antérieure à la 18, la synchronisation initiale
    de la table ne copiera pas les colonnes générées même si elles ont été
    définies dans le publieur.
   </p></div></div>
