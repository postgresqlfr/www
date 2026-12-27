---
title: "5.4. Colonnes générées"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Colonnes générées</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/ddl-generated-columns.html">17</a> / <a href="../16/ddl-generated-columns.html">16</a> / <a href="../15/ddl-generated-columns.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ddl-identity-columns.html" title="5.3. Colonnes d'identité">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ddl.html" title="Chapitre 5. Définition des données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ddl-constraints.html" title="5.5. Contraintes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">5.3. Colonnes d'identité </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 5.5. Contraintes</td></tr></table></div></div>

## 5\.4\. Colonnes générées { id="DDL-GENERATED-COLUMNS" }

<div class="pgContent"><a id="id-1.5.4.6.2" class="indexterm"></a><p>
   Une colonne générée est une colonne spéciale, toujours calculée à partir
   d'autres colonnes. Elle est donc aux colonnes ce qu'une vue est aux
   tables. Il y a deux types de colonnes générées : stockée et
   virtuelle. Une colonne générée stockée est calculée quand elle est écrite
   (insérée ou mise à jour) et occupe de l'espace de stockage comme si elle
   était une colonne normale. Une colonne virtuelle générée n'occupe pas
   d'espace et est calculée à la lecture. Une colonne générée virtuelle est
   donc équivalente à une vue, et une colonne générée stockée est équivalente
   à une vue matérialisée (sauf qu'elle sera toujours mise à jour automatiquement).
  </p><p>
   Pour créer une colonne générée, utilisez la clause <code class="literal">GENERATED
   ALWAYS AS</code> de la commande <code class="command">CREATE TABLE</code>, par
   exemple :

   </p><pre class="programlisting">
CREATE TABLE people (
    ...,
    height_cm numeric,
    height_in numeric <span class="emphasis"><strong>GENERATED ALWAYS AS (height_cm / 2.54)</strong></span>
);</pre><p>

   Une colonne générée est par défaut de type virtuel.
   Utilisez les mots-clés <code class="literal">VIRTUAL</code> ou <code class="literal">STORED</code>
   pour rendre le choix explicite.
   Voir <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour plus de détails.
  </p><p>
   On ne peut écrire directement dans une colonne générée. Une valeur ne peut
   pas y être affectée dans les commandes <code class="command">INSERT</code> ou
   <code class="command">UPDATE</code>, mais le mot-clé <code class="literal">DEFAULT</code> peut
   l'être.
  </p><p>

   Voyons les différences entre une colonne avec une valeur par défaut et une
   colonne générée. La colonne par défaut est calculée une seule fois à la
   première insertion de la ligne si aucune autre valeur n'est fournie ;
   une colonne générée est mise à jour à chaque fois que la ligne change et
   on ne peut y déroger. Une valeur par défaut d'une colonne ne peut se
   référer à d'autres colonnes de la table ; mais c'est ce que fait
   normalement une expression générée. Une valeur par défaut d'une colonne
   peut utiliser des fonctions volatiles, par exemple
   <code class="literal">random()</code> ou des fonctions se référant au temps
   actuel ; ce n'est pas permis pour les colonnes générées.
  </p><p>
   Il existe plusieurs restrictions dans la définition des colonnes générées
   et des tables qui les utilisent :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      L'expression pour générer les valeurs ne peut utiliser que des fonctions
      immutables, ne peut pas utiliser de sous-requêtes, ni référencer
      d'aucune manière quoi que ce soit hors de la ligne en cours.
     </p></li><li class="listitem"><p>
      Une expression ne peut référencer une autre colonne générée.
     </p></li><li class="listitem"><p>
      Une expression ne peut référencer une colonne système, sauf
      <code class="varname">tableoid</code>.
     </p></li><li class="listitem"><p>
      Une colonne virtuelle générée ne peut pas avoir un type défini par
      l'utilisateur, et l'expression de génération d'une colonne virtuelle
      générée ne doit pas référencer des fonctions ou types définis par un
      utilisateur. Autrement dit, elle peut seulement utiliser des fonctions
      et types natifs. Ceci s'applique aussi indirectement, par exemple aux
      fonctions ou types utilisés par des opérateurs ou conversions. (Cette
      restriction n'existe pas pour les colonnes générées stockées.)
     </p></li><li class="listitem"><p>
      Une colonne générée ne peut avoir une valeur par défaut ou être
      définie comme colonne identité.
     </p></li><li class="listitem"><p>
      Une colonne générée ne peut faire partie d'une clé de partitionnement.
     </p></li><li class="listitem"><p>
      Les tables distantes peuvent porter des colonnes générées. Voir <a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a> pour les détails.
     </p></li><li class="listitem"><p>Pour l'héritage et le partitionnement :</p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: circle; "><li class="listitem"><p>
        Si une colonne parent est une colonne générée, la colonne enfant doit
        aussi être une colonne générée de même type (stockée ou virtuelle).
        Néanmoins, la colonne enfant peut
        avoir une expression de génération différente.
       </p><p>
        Pour les colonnes générées stockées,
        lors de l'insertion ou de la mise à jour d'une ligne,
        l'expression de génération réellement appliquée est celle associée à la table
        contenant physiquement la ligne. (Ceci est contraire au comportement
        pour la valeur par défaut d'une colonne : pour ces dernières,
        la valeur par défaut appliquée est celle associée avec la table nommée
        dans la requête.) Pour les colonnes générées virtuelles,
        l'expression de génération de la table nommée dans la requête
        s'applique lors de la lecture de la table.
       </p></li><li class="listitem"><p>
        Si une colonne parent n'est pas une colonne générée, sa colonne enfant
        ne doit pas non plus être une colonne générée.
       </p></li><li class="listitem"><p>
        Pour les tables héritées, si vous écrivez une définition de colonne
        de la table enfant sans clause
        <code class="literal">GENERATED</code> dans <code class="command">CREATE TABLE
        ... INHERITS</code>, alors sa clause <code class="literal">GENERATED</code>
        sera automatiquement copiée du parent. <code class="command">ALTER TABLE
        ... INHERIT</code> insistera que les colonnes parents et enfants
        correspondant déjà au statut de génération, mais il n'obligera pas
        à ce que les expressions de génération correspondent.
       </p></li><li class="listitem"><p>
        De façon similaire pour les tables partitionnées, si vous écrivez la
        définition d'une colonne enfant sans la clause
        <code class="literal">GENERATED</code> clause dans
        <code class="command">CREATE TABLE ... PARTITION OF</code>, alors la clause
        <code class="literal">GENERATED</code> sera automatiquement copiée du parent.
        <code class="command">ALTER TABLE ... ATTACH PARTITION</code> insistera pour
        que les colonnes parents et enfants correspondent déjà au niveau
        du statut de génération, mais il ne reclamera pas que les expressions
        de génération correspondent.
       </p></li><li class="listitem"><p>
        Dans le cas de plusieurs héritages, si une des colonnes parents est une
        colonne générée, alors toutes les colonnes parents doivent être des
        colonnes générées. Si elles n'ont pas toutes la même expression de génération, alors l'expression désirée pour l'enfant doit être indiquée
        explicitement.
       </p></li></ul></div></li></ul></div><p>
  </p><p>
   D'autres considérations s'appliquent à l'utilisation des colonnes
   générées.

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Les colonnes générées maintiennent les droits d'accès séparément des
      colonnes sur lesquelles elles sont basées. On peut donc s'arranger pour
      qu'un rôle défini puisse lire une colonne générée mais pas la colonne
      de base sous-jacente.
     </p><p>
      Pour les colonnes générées virtuelles, ce n'est complètement sécurisé que si
      la génération utilise des fonctions <span class="foreignphrase"><em class="foreignphrase">leakproofs</em></span>
      (voir <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>), mais ce n'est pas imposé par le système.
     </p></li><li class="listitem"><p>
      Les privilèges des fonctions utilisées dans les expressions de génération
      sont contrôlées au moment où la fonction est exécutée, à l'écriture
      ou à la lecture, comme si l'expression avait été appelée directement
      depuis la requête utilisant la colonne générée.
      L'utilisateur d'une colonne générée doit avoir la permission d'appeler
      toutes les fonctions utilisées par l'expression de génération.
      Les fonctions au sein de celle-ci sont exécutées avec les privilèges
      de l'utilisateur exécutant la requête ou le propriétaire de la fonction,
      selon que la fonction est définie <code class="literal">SECURITY INVOKER</code>
      ou <code class="literal">SECURITY DEFINER</code>.
      
     </p></li><li class="listitem"><p>
      Conceptuellement, les colonnes générées sont mises à jour après le
      déclenchement des triggers <code class="literal">BEFORE</code>. Les changements
      dans les colonnes de base au sein d'un trigger
      <code class="literal">BEFORE</code> seront donc répercutés dans les colonnes
      générées. Mais à l'inverse, il n'est pas permis d'accéder aux colonnes
      générées dans les triggers <code class="literal">BEFORE</code>.
     </p></li><li class="listitem"><p>
      Les colonnes générées peuvent être répliquées lors d'une réplication
      logique grâce au paramètre
      <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-WITH-PUBLISH-GENERATED-COLUMNS">
      <code class="literal">publish_generated_columns</code>  </a>
      de <code class="command">CREATE PUBLICATION</code>,
      ou en les incluant dans la liste de colonnes de la commande
      <code class="command">CREATE PUBLICATION</code>.
      Pour le moment, ce n'est supporté que pour les colonnes
      générées stockées.
      Voir <a class="xref" href="logical-replication-gencols.html" title="29.6. Réplication d'une colonne générée">Section 29.6</a> pour les détails.
     </p></li></ul></div><p>
  </p></div>
