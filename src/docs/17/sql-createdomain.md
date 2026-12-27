---
title: "CREATE DOMAIN"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE DOMAIN</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createdomain.html">18</a> / <strong>17</strong> / <a href="../16/sql-createdomain.html">16</a> / <a href="../15/sql-createdomain.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createdatabase.html" title="CREATE DATABASE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createeventtrigger.html" title="CREATE EVENT TRIGGER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE DATABASE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE EVENT TRIGGER</td></tr></table></div><a id="SQL-CREATEDOMAIN"></a><div class="titlepage"></div><a id="id-1.9.3.62.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE DOMAIN</span>

<div class="pgContent"><p>CREATE DOMAIN — Définir un nouveau domaine</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE DOMAIN <em class="replaceable"><code>nom</code></em> [AS] <em class="replaceable"><code>type_donnee</code></em>
    [ COLLATE <em class="replaceable"><code>collation</code></em> ]
    [ DEFAULT <em class="replaceable"><code>expression</code></em> ]
    [ <em class="replaceable"><code>contrainte_domaine</code></em> [ ... ] ]

<span class="phrase">où <em class="replaceable"><code>contrainte_domaine</code></em>
est :</span>

[ CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> ]
{ NOT NULL | NULL | CHECK (<em class="replaceable"><code>expression</code></em>) }
  </pre></div>

## Description { id="id-1.9.3.62.5" }

<div class="pgContent"><p>
   <code class="command">CREATE DOMAIN</code> crée un nouveau domaine. Un domaine est
   essentiellement un type de données avec des contraintes optionnelles
   (restrictions sur l'ensemble de valeurs autorisées). L'utilisateur qui
   définit un domaine devient son propriétaire.
  </p><p>
   Si un nom de schéma est donné (par exemple, <code class="literal">CREATE DOMAIN
    monschema.mondomaine ...</code>), alors le domaine est créé dans le
   schéma spécifié. Sinon, il est créé dans le schéma courant. Le nom du
   domaine doit être unique parmi les types et domaines existant dans son
   schéma.
  </p><p>
   Les domaines permettent d'extraire des contraintes communes à plusieurs
   tables et de les regrouper en un seul emplacement, ce qui en facilite la
   maintenance. Par exemple, plusieurs tables pourraient contenir des colonnes
   d'adresses email, toutes nécessitant la même contrainte de vérification
   (CHECK) permettant de vérifier que le contenu de la colonne est bien une
   adresse email. Définissez un domaine plutôt que de configurer la contrainte
   individuellement sur chaque table.
  </p><p>
   Pour pouvoir créer un domaine, vous devez avoir le droit
   <code class="literal">USAGE</code> sur le type sous-jacent.
  </p></div>

## Paramètres { id="id-1.9.3.62.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du domaine à créer (éventuellement qualifié du nom du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_donnees</code></em></span></dt><dd><p>
      Le type de données sous-jacent au domaine. Il peut contenir des
      spécifications de tableau.
     </p></dd><dt><span class="term"><em class="replaceable"><code>collation</code></em></span></dt><dd><p>
      Un collationement optionnel pour le domaine. Si aucun collationnement
      n'est spécifié, le domaine a le même comportement pour le collationement
      que son type sous-jacent.
     </p></dd><dt><span class="term"><code class="literal">DEFAULT <em class="replaceable"><code>expression</code></em></code></span></dt><dd><p>
      La clause <code class="literal">DEFAULT</code> permet de définir une valeur par
      défaut pour les colonnes d'un type de données du domaine. La valeur est
      une expression quelconque sans variable (les sous-requêtes ne sont pas
      autorisées). Le type de données de l'expression par défaut doit
      correspondre à celui du domaine. Si la valeur par défaut n'est pas
      indiquée, alors il s'agit de la valeur NULL.
     </p><p>
      L'expression par défaut est utilisée dans toute opération d'insertion
      qui ne spécifie pas de valeur pour cette colonne. Si une valeur par
      défaut est définie sur une colonne particulière, elle surcharge toute
      valeur par défaut du domaine. De même, la valeur par défaut surcharge
      toute valeur par défaut associée au type de données sous-jacent.
     </p></dd><dt><span class="term"><code class="literal">CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em></code></span></dt><dd><p>
      Un nom optionnel pour une contrainte. S'il n'est pas spécifié, le
      système en engendre un.
     </p></dd><dt><span class="term"><code class="literal">NOT NULL</code></span></dt><dd><p>
      Les valeurs de ce domaine sont protégées comme les valeurs NULL.
      Cependant, voir les notes ci-dessous.
     </p></dd><dt><span class="term"><code class="literal">NULL</code></span></dt><dd><p>
      Les valeurs de ce domaine peuvent être NULL. C'est la valeur par défaut.
     </p><p>
      Cette clause a pour seul but la compatibilité avec les bases de données
      SQL non standard. Son utilisation est découragée dans les applications
      nouvelles.
     </p></dd><dt><span class="term"><code class="literal">CHECK (<em class="replaceable"><code>expression</code></em>)</code></span></dt><dd><p>
      Les clauses <code class="literal">CHECK</code> spécifient des contraintes
      d'intégrité ou des tests que les valeurs du domaine doivent satisfaire.
      Chaque contrainte doit être une expression produisant un résultat
      booléen. <code class="literal">VALUE</code> est obligatoirement utilisé pour se
      référer à la valeur testée. Les expressions qui renvoient TRUE ou
      UNKNOWN réussissent. Si l'expression produit le résultat FALSE, une
      erreur est rapportée et la valeur n'est pas autorisée à être convertie
      dans le type du domaine.
     </p><p>
      Actuellement, les expressions <code class="literal">CHECK</code> ne peuvent ni
      contenir de sous-requêtes ni se référer à des variables autres que
      <code class="literal">VALUE</code>.
     </p><p>
      Quand un domaine dispose de plusieurs contraintes
      <code class="literal">CHECK</code>, elles seront testées dans l'ordre alphabétique
      de leur nom. (Les versions de <span class="productname">PostgreSQL</span>
      antérieures à la 9.5 n'utilisaient pas un ordre particulier pour la
      vérification des contraintes <code class="literal">CHECK</code>.)
     </p></dd></dl></div></div>

## Notes { id="SQL-CREATEDOMAIN-NOTES" }

<div class="pgContent"><p>
   Les contraintes de domaine, tout particulièrement <code class="literal">NOT
    NULL</code>, sont vérifiées lors de la conversion d'une valeur vers le
   type du domaine. Il est possible qu'une colonne du type du domaine soit lue
   comme un NULL bien qu'il y ait une contrainte spécifiant le contraire. Par
   exemple, ceci peut arriver dans une requête de jointure externe si la
   colonne de domaine est du côté de la jointure qui peut être NULL. En voici
   un exemple :
   </p><pre class="programlisting">
INSERT INTO tab (domcol) VALUES ((SELECT domcol FROM tab WHERE false));
   </pre><p>
   Le sous-SELECT vide produira une valeur NULL qui est considéré du type du
   domaine, donc aucune vérification supplémentaire de la contrainte n'est
   effectuée, et l'insertion réussira.
  </p><p>
   Il est très difficile d'éviter de tels problèmes car l'hypothèse générale
   du SQL est qu'une valeur NULL est une valeur valide pour tout type de
   données. Une bonne pratique est donc de concevoir les contraintes du
   domaine pour qu'une valeur NULL soit acceptée, puis d'appliquer les
   contraintes <code class="literal">NOT NULL</code> aux colonnes du type du domaine
   quand cela est nécessaire, plutôt que de l'appliquer au type du domaine
   lui-même.
  </p><p>
   <span class="productname">PostgreSQL</span> suppose que les conditions
   des contraintes <code class="literal">CHECK</code> sont immuables, c'est-à-dire
   qu'elles produisent toujours les mêmes résultats pour les mêmes valeurs
   d'entrée. Cette supposition justifie que l'examen des contraintes
   <code class="literal">CHECK</code> est effectué seulement quand une valeur est
   initialement convertie vers le type domaine, et pas à d'autres moments.
   (C'est essentiellement le même traitement que les contraintes
   <code class="literal">CHECK</code> s'appliquant aux tables, comme décrit dans
   <a class="xref" href="ddl-constraints.html#DDL-CONSTRAINTS-CHECK-CONSTRAINTS" title="5.5.1. Contraintes de vérification">Section 5.5.1</a>.)
  </p><p>
   Un exemple typique contrevenant à cette supposition consiste à faire
   référence à une fonction définie par l'utilisateur dans l'expression
   <code class="literal">CHECK</code>, puis de modifier le comportement de cette fonction.
   <span class="productname">PostgreSQL</span> n'interdit pas cela,
   mais il ne pourra pas remarquer qu'il y a des valeurs stockées dans
   le type du domaine qui seraient en violation de la contrainte <code class="literal">CHECK</code>.
   Cette situation peut ainsi provoquer l'échec du rechargement d'une
   sauvegarde faite par export. La méthode recommandée pour mener à bien
   ce type de changement consiste à supprimer la contrainte (en utilisant
   <code class="command">ALTER DOMAIN</code>), à changer la définition de la fonction,
   puis à remettre la contrainte, ce qui la testera sur les données stockées.
  </p><p>
   Une bonne pratique revient à s'assurer que les expressions
   <code class="literal">CHECK</code> de domaines ne renvoient pas d'erreurs.
  </p></div>

## Exemples { id="id-1.9.3.62.8" }

<div class="pgContent"><p>
   Créer le type de données <code class="type">code_postal_us</code>, et l'utiliser dans la
   définition d'une table. Un test d'expression rationnelle est utilisé pour
   vérifier que la valeur ressemble à un code postal US valide :

   </p><pre class="programlisting">CREATE DOMAIN code_postal_us AS TEXT
CHECK(
   VALUE ~ '^\d{5}$'
OR VALUE ~ '^\d{5}-\d{4}$'
);

CREATE TABLE courrier_us (
  id_adresse SERIAL PRIMARY KEY,
  rue1 TEXT NOT NULL,
  rue2 TEXT,
  rue3 TEXT,
  ville TEXT NOT NULL,
  code_postal code_postal_us NOT NULL
);
   </pre><p>
  </p></div>

## Compatibilité { id="SQL-CREATEDOMAIN-COMPATIBILITY" }

<div class="pgContent"><p>
   La commande <code class="command">CREATE DOMAIN</code> est conforme au standard SQL.
  </p><p>
   La syntaxe <code class="literal">NOT NULL</code> dans cette commande est une
   extension <span class="productname">PostgreSQL</span>. (Une façon
   conforme au standard d'écrire la même chose pour des types de données
   non composites serait
   <code class="literal">CHECK (VALUE IS NOT NULL)</code>. Néanmoins, d'après
   <a class="xref" href="sql-createdomain.html#SQL-CREATEDOMAIN-NOTES" title="Notes">la section intitulée « Notes »</a>, il est préférable d'éviter
   de telles contraintes de toute façon.) La <span class="quote">« <span class="quote">contrainte</span> »</span>
   <code class="literal">NULL</code> est une extension
   <span class="productname">PostgreSQL</span> (voir aussi <a class="xref" href="sql-createtable.html#SQL-CREATETABLE-COMPATIBILITY" title="Compatibilité">Compatibilité</a>).
  </p></div>

## Voir aussi { id="SQL-CREATEDOMAIN-SEE-ALSO" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterdomain.html" title="ALTER DOMAIN"><span class="refentrytitle">ALTER DOMAIN</span></a>, <a class="xref" href="sql-dropdomain.html" title="DROP DOMAIN"><span class="refentrytitle">DROP DOMAIN</span></a></span></div>
