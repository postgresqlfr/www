---
title: "29.6. Réplication d'une colonne générée"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Réplication d'une colonne générée</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="logical-replication-col-lists.html" title="29.5. Listes de colonnes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 29.5. Listes de colonnes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/logical-replication-gencols.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-conflicts.html" title="29.7. Conflits">29.7. Conflits <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 29\.6\. Réplication d'une colonne générée { id="LOGICAL-REPLICATION-GENCOLS" }

<div class="pgContent"><p>
   Typiquement, une table sur un abonné doit être définie de la même façon que
   sur le publieur, donc si une table sur le publieur a une <a class="link" href="ddl-generated-columns.html" title="5.4. Colonnes générées"><code class="literal">colonne GENERATED</code></a>,
   alors la table sur l'abonné aura une colonne générée correspondante. Dans ce
   cas, c'est la valeur de la colonne générée sur l'abonné qui est utilisée.
  </p><p>
   Par exemple, notez ci-dessous que la valeur de la colonne générée sur la
   table côté abonné vient du calcul de la colonne sur l'abonné.
</p></div>

```sql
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
```

<div class="pgContent"><p>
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
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="logical-replication-col-lists.html" title="29.5. Listes de colonnes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 29.5. Listes de colonnes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/logical-replication-gencols.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-conflicts.html" title="29.7. Conflits">29.7. Conflits <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/logical-replication-gencols.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/logical-replication.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
