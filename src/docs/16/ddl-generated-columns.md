<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>5.3. Colonnes générées</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ddl-default.html" title="5.2. Valeurs par défaut" /><link rel="next" href="ddl-constraints.html" title="5.4. Contraintes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Colonnes générées</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ddl-default.html" title="5.2. Valeurs par défaut">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ddl.html" title="Chapitre 5. Définition des données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ddl-constraints.html" title="5.4. Contraintes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">5.2. Valeurs par défaut </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 5.4. Contraintes</td></tr></table></div><div class="sect1" id="DDL-GENERATED-COLUMNS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">5.3. Colonnes générées <a href="#DDL-GENERATED-COLUMNS" class="id_link">#</a></h2></div></div></div><a id="id-1.5.4.5.2" class="indexterm"></a><p>
   Une colonne générée est une colonne spéciale, toujours calculée à partir
   d'autres colonnes. Elle est donc aux colonnes ce qu'une vue est aux
   tables. Il y a deux types de colonnes générées : stockée et
   virtuelle. Une colonne générée stockée est calculée quand elle est écrite
   (insérée ou mise à jour) et occupe de l'espace de stockage comme si elle
   était une colonne normale. Une colonne virtuelle générée n'occupe pas
   d'espace et est calculée à la lecture. Une colonne générée virtuelle est
   donc équivalente à une vue, et une colonne générée stockée est équivalente
   à une vue matérialisée (sauf qu'elle sera toujours mise à jour automatiquement).
   PostgreSQL n'implémente actuellement que les colonnes générées stockées.
  </p><p>
   Pour créer une colonne générée, utilisez la clause <code class="literal">GENERATED
   ALWAYS AS</code> de la commande <code class="command">CREATE TABLE</code>, par
   exemple :

   </p><pre class="programlisting">
CREATE TABLE people (
    ...,
    height_cm numeric,
    height_in numeric <span class="emphasis"><strong>GENERATED ALWAYS AS (height_cm / 2.54) STORED</strong></span>
);</pre><p>

   Le mot-clé <code class="literal">STORED</code> doit être spécifié pour choisir le
   type de colonne générée. Voir <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour plus
   de détails.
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
      Une colonne générée ne peut avoir une valeur par défaut ou être
      définie comme colonne identité.
     </p></li><li class="listitem"><p>
      Une colonne générée ne peut faire partie d'une clé de partitionnement.
     </p></li><li class="listitem"><p>
      Les tables distantes peuvent porter des colonnes générées. Voir <a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a> pour les détails.
     </p></li><li class="listitem"><p>Pour l'héritage et le partitionnement :</p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: circle; "><li class="listitem"><p>
        Si une colonne parent est une colonne générée, la colonne enfant doit
        aussi être une colonne générée ; néanmoins, la colonne enfant peut
        avoir une expression de génération différente. L'expression de
        génération qui est réellement appliquée lors de l'insertion ou de la
        mise à jour d'une ligne est celle qui est associée avec la table qui
        contiendra physiquement la ligne. (Ceci est contraire au comportement
        pour la valeur par défaut d'une colonne : pour ces dernières,
        la valeur par défaut appliquée est celle associée avec la table nommée
        dans la requête.)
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
     </p></li><li class="listitem"><p>
      Conceptuellement, les colonnes générées sont mises à jour après le
      déclenchement des triggers <code class="literal">BEFORE</code>. Les changements
      dans les colonnes de base au sein d'un trigger
      <code class="literal">BEFORE</code> seront donc répercutés dans les colonnes
      générées. Mais à l'inverse, il n'est pas permis d'accéder aux colonnes
      générées dans les triggers <code class="literal">BEFORE</code>.
     </p></li></ul></div><p>
  </p></div></div></body></html>