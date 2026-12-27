---
title: "SAVEPOINT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SAVEPOINT</span><div class="supported-versions">Supported Versions: <a href="../18/sql-savepoint.html">18</a> / <a href="../17/sql-savepoint.html">17</a> / <strong>16</strong> / <a href="../15/sql-savepoint.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-security-label.html" title="SECURITY LABEL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ROLLBACK TO SAVEPOINT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SECURITY LABEL</td></tr></table></div><a id="SQL-SAVEPOINT"></a><div class="titlepage"></div><a id="id-1.9.3.170.1" class="indexterm"></a><a id="id-1.9.3.170.2" class="indexterm"></a></div>

## <span class="refentrytitle">SAVEPOINT</span>

<div class="pgContent"><p>SAVEPOINT — définit un nouveau point de sauvegarde à l'intérieur de la
   transaction en cours</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">SAVEPOINT <em class="replaceable"><code>nom_pointsauvegarde</code></em>
  </pre></div>

## Description { id="id-1.9.3.170.6" }

<div class="pgContent"><p>
   <code class="command">SAVEPOINT</code> établit un nouveau point de sauvegarde à
   l'intérieur de la transaction en cours.
  </p><p>
   Un point de sauvegarde est une marque spéciale à l'intérieur d'une transaction
   qui autorise l'annulation de toutes les commandes exécutées après son
   établissement, restaurant la transaction dans l'état où elle était au moment de
   l'établissement du point de sauvegarde.
  </p></div>

## Paramètres { id="id-1.9.3.170.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_pointsauvegarde</code></em></span></dt><dd><p>
      Le nom du nouveau point de sauvegarde. Si des points de sauvegarde de même
      nom existent déjà, ils deviendront inaccessibles jusqu'à ce que les points
      de sauvegarde de même nom mais plus récents ne soient libérés.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.170.8" }

<div class="pgContent"><p>
   Utilisez <a class="link" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT"><code class="command">ROLLBACK TO</code></a>
   pour annuler un point de sauvegarde. Utilisez <a class="link" href="sql-release-savepoint.html" title="RELEASE SAVEPOINT"><code class="command">RELEASE SAVEPOINT</code></a>
   pour détruire un point de sauvegarde, conservant l'effet des commandes
   exécutées après son établissement.
  </p><p>
   Les points de sauvegarde peuvent seulement être établis à l'intérieur d'un
   bloc de transaction. Plusieurs points de sauvegarde peuvent être définis dans
   une transaction.
  </p></div>

## Exemples { id="id-1.9.3.170.9" }

<div class="pgContent"><p>
   Pour établir un point de sauvegarde et annuler plus tard les effets des
   commandes exécutées après son établissement :
   </p><pre class="programlisting">BEGIN;
    INSERT INTO table1 VALUES (1);
    SAVEPOINT mon_pointsauvegarde;
    INSERT INTO table1 VALUES (2);
    ROLLBACK TO SAVEPOINT mon_pointsauvegarde;
    INSERT INTO table1 VALUES (3);
COMMIT;
   </pre><p>
   La transaction ci-dessus insère les valeurs 1 et 3, mais pas 2.
  </p><p>
   Pour établir puis détruire un point de sauvegarde :
   </p><pre class="programlisting">BEGIN;
    INSERT INTO table1 VALUES (3);
    SAVEPOINT mon_pointsauvegarde;
    INSERT INTO table1 VALUES (4);
    RELEASE SAVEPOINT mon_pointsauvegarde;
COMMIT;
   </pre><p>
   La transaction ci-dessus insère à la fois les valeurs 3 et 4.
  </p><p>
   Pour utiliser un seul point de transaction :
</p><pre class="programlisting">
BEGIN;
    INSERT INTO table1 VALUES (1);
    SAVEPOINT my_savepoint;
    INSERT INTO table1 VALUES (2);
    SAVEPOINT my_savepoint;
    INSERT INTO table1 VALUES (3);

    -- rollback jusqu'au deuxième point de sauvegarde
    ROLLBACK TO SAVEPOINT my_savepoint;
    SELECT * FROM table1;               -- affiche les lignes 1 et 2

    -- libère le deuxième point de sauvegarde
    RELEASE SAVEPOINT my_savepoint;

    -- annule jusqu'au premier point de sauvegarde
    ROLLBACK TO SAVEPOINT my_savepoint;
    SELECT * FROM table1;               -- affiche seulement la ligne 1
COMMIT;
</pre><p>
   La transaction ci-dessus montre que la ligne 3 est annulée en premier, puis
   c'est au tour de la ligne 2.
  </p></div>

## Compatibilité { id="id-1.9.3.170.10" }

<div class="pgContent"><p>
   SQL requiert la destruction automatique d'un point de sauvegarde quand un
   autre point de sauvegarde du même nom est créé. Avec
   <span class="productname">PostgreSQL</span>, l'ancien point de sauvegarde est conservé, mais
   seul le plus récent est utilisé pour une annulation ou une libération.
   (Libérer avec <code class="command">RELEASE SAVEPOINT</code> le point de sauvegarde
   le plus récent fait que l'ancien est de
   nouveau accessible aux commandes <code class="command">ROLLBACK TO SAVEPOINT</code> et
   <code class="command">RELEASE SAVEPOINT</code>.) Sinon, <code class="command">SAVEPOINT</code> est
   totalement conforme à SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.170.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-release-savepoint.html" title="RELEASE SAVEPOINT"><span class="refentrytitle">RELEASE SAVEPOINT</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a>, <a class="xref" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT"><span class="refentrytitle">ROLLBACK TO SAVEPOINT</span></a></span></div>
