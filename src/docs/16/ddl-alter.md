<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>5.6. Modification des tables</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ddl-system-columns.html" title="5.5. Colonnes système" /><link rel="next" href="ddl-priv.html" title="5.7. Droits" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Modification des tables</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ddl-system-columns.html" title="5.5. Colonnes système">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ddl.html" title="Chapitre 5. Définition des données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ddl-priv.html" title="5.7. Droits">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">5.5. Colonnes système </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 5.7. Droits</td></tr></table></div><div class="sect1" id="DDL-ALTER"><div class="titlepage"><div><div><h2 class="title" style="clear: both">5.6. Modification des tables <a href="#DDL-ALTER" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-ADDING-A-COLUMN">5.6.1. Ajouter une colonne</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-REMOVING-A-COLUMN">5.6.2. Supprimer une colonne</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-ADDING-A-CONSTRAINT">5.6.3. Ajouter une contrainte</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-REMOVING-A-CONSTRAINT">5.6.4. Supprimer une contrainte</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-COLUMN-DEFAULT">5.6.5. Modifier la valeur par défaut d'une colonne</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-COLUMN-TYPE">5.6.6. Modifier le type de données d'une colonne</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-RENAMING-COLUMN">5.6.7. Renommer une colonne</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-RENAMING-TABLE">5.6.8. Renommer une table</a></span></dt></dl></div><a id="id-1.5.4.8.2" class="indexterm"></a><p>
   Lorsqu'une table est créée et qu'une erreur a été commise ou que les
   besoins de l'application changent, il est alors possible de la supprimer
   et de la récréer. Cela n'est toutefois pas pratique si la table contient
   déjà des données ou qu'elle est référencée par d'autres objets de la base
   de données (une contrainte de clé étrangère, par exemple). C'est pourquoi
   <span class="productname">PostgreSQL</span> offre une série de commandes
   permettant de modifier une table existante. Cela n'a rien à voir avec la
   modification des données contenues dans la table ; il ne s'agit ici
   que de modifier la définition, ou structure, de la table.
  </p><p>
   Il est possible :

   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: disc; "><li class="listitem"><p>d'ajouter des colonnes ;</p></li><li class="listitem"><p>de supprimer des colonnes ;</p></li><li class="listitem"><p>d'ajouter des contraintes ;</p></li><li class="listitem"><p>de supprimer des contraintes ;</p></li><li class="listitem"><p>de modifier des valeurs par défaut ;</p></li><li class="listitem"><p>de modifier les types de données des colonnes ;</p></li><li class="listitem"><p>de renommer des colonnes ;</p></li><li class="listitem"><p>de renommer des tables.</p></li></ul></div><p>

   Toutes ces actions sont réalisées à l'aide de la commande <a class="xref" href="sql-altertable.html" title="ALTER TABLE"><span class="refentrytitle">ALTER TABLE</span></a>, dont la page de référence est bien plus
   détaillée.
  </p><div class="sect2" id="DDL-ALTER-ADDING-A-COLUMN"><div class="titlepage"><div><div><h3 class="title">5.6.1. Ajouter une colonne <a href="#DDL-ALTER-ADDING-A-COLUMN" class="id_link">#</a></h3></div></div></div><a id="id-1.5.4.8.5.2" class="indexterm"></a><p>
    La commande d'ajout d'une colonne ressemble à :

    </p><pre class="programlisting">ALTER TABLE produits ADD COLUMN description text;</pre><p>

    La nouvelle colonne est initialement remplie avec la valeur par défaut
    précisée (NULL en l'absence de clause <code class="literal">DEFAULT</code>).
   </p><div class="tip"><h3 class="title">Astuce</h3><p>
     À partir de <span class="productname">PostgreSQL</span> 11, ajouter une colonne
     avec une valeur par défaut constante ne signifie plus que chaque ligne
     de la table doit être mise à jour quand l'instruction <code class="command">ALTER
     TABLE</code> doit être exécutée. À la place, la valeur par défaut
     sera renvoyée à chaque accès à la ligne et appliquée quand la table est
     réécrite, rendant ainsi la commande <code class="command">ALTER TABLE</code> bien
     plus rapide, même sur des tables volumineuses.
    </p><p>
     Néanmoins, si la valeur par défaut est volatile (par exemple
     <code class="function">clock_timestamp()</code>), chaque ligne devra être mise à
     jour avec la valeur calculée à l'exécution du <code class="command">ALTER
     TABLE</code>. Pour éviter une opération de mise à jour
     potentiellement longue, et en particulier si vous avez de toute façon
     l'intention de remplir la colonne avec des valeurs qui ne sont pas par
     défaut, il pourrait être préférable d'ajouter la colonne sans valeur par
     défaut, d'insérer les valeurs correctes en utilisant l'instruction
     <code class="command">UPDATE</code>, et enfin d'ajouter la valeur par désirée
     comme décrit ci-dessous.
    </p></div><p>
    Des contraintes de colonne peuvent être définies dans la même commande, à
    l'aide de la syntaxe habituelle :

    </p><pre class="programlisting">ALTER TABLE produits ADD COLUMN description text CHECK (description &lt;&gt; '');</pre><p>

    En fait, toutes les options applicables à la description d'une colonne
    dans <code class="command">CREATE TABLE</code> peuvent être utilisées ici. Il ne
    faut toutefois pas oublier que la valeur par défaut doit satisfaire les
    contraintes données. Dans le cas contraire, <code class="literal">ADD</code>
    échoue. Il est aussi possible d'ajouter les contraintes ultérieurement
    (voir ci-dessous) après avoir rempli la nouvelle colonne correctement.
   </p></div><div class="sect2" id="DDL-ALTER-REMOVING-A-COLUMN"><div class="titlepage"><div><div><h3 class="title">5.6.2. Supprimer une colonne <a href="#DDL-ALTER-REMOVING-A-COLUMN" class="id_link">#</a></h3></div></div></div><a id="id-1.5.4.8.6.2" class="indexterm"></a><p>
    La commande de suppression d'une colonne ressemble à celle-ci :

    </p><pre class="programlisting">ALTER TABLE produits DROP COLUMN description;</pre><p>

    Toute donnée dans cette colonne disparaît. Les contraintes de table
    impliquant la colonne sont également supprimées. Néanmoins, si la colonne
    est référencée par une contrainte de clé étrangère d'une autre table,
    <span class="productname">PostgreSQL</span> ne supprime pas silencieusement
    cette contrainte. La suppression de tout ce qui dépend de la colonne peut
    être autorisée en ajoutant <code class="literal">CASCADE</code> :

    </p><pre class="programlisting">ALTER TABLE produits DROP COLUMN description CASCADE;</pre><p>

    Voir la <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a> pour une description du mécanisme
    général.
   </p><div class="note"><h3 class="title">Note</h3><p>
     <span class="productname">PostgreSQL</span> ne supporte pas les contraintes
     <code class="literal">CHECK</code> qui référencent les données d'autres tables que
     celle contenant la nouvelle ligne ou la ligne mise à jour en cours de
     vérification. Alors qu'une contrainte <code class="literal">CHECK</code> qui viole
     cette règle pourrait apparaitre fonctionner dans des tests simples, il
     est possible que la base de données atteigne un état dans lequel la
     condition de la contrainte est fausse (à cause de changements
     supplémentaires en dehors de la ligne impliquée). Ceci sera la cause
     d'un échec du rechargement de la sauvegarde d'une base. La restauration
     pourrait échouer même quand l'état complet de la base est cohérent avec
     la contrainte, à cause de lignes chargées dans un autre différent qui
     satisferait la contrainte. Si possible, utilisez les contraintes
     <code class="literal">UNIQUE</code>, <code class="literal">EXCLUDE</code>, et
     <code class="literal">FOREIGN KEY</code> pour exprimer des restrictions
     inter-lignes et inter-tables.
    </p><p>
     Si ce que vous désirez est une vérification unique avec certaines lignes
     au moment de l'insertion, plutôt qu'une garantie de cohérence maintenue
     en permanence, un <a class="link" href="triggers.html" title="Chapitre 39. Triggers (triggers)">trigger</a> personnalisé
     peut être utilisé pour l'implémenter. (Cette approche évite le problème
     de sauvegarde/restauration car <span class="application">pg_dump</span> ne
     réinstalle les triggers qu'après chargement des données, donc cette
     vérification ne sera pas effectuée pendant une
     sauvegarde/restauration.)
    </p></div><div class="note"><h3 class="title">Note</h3><p>
     <span class="productname">PostgreSQL</span> suppose que les conditions des
     contraintes <code class="literal">CHECK</code> sont immutables, c'est-à-dire
     qu'elles donneront toujours le même résultat pour la même ligne en
     entrée. Cette supposition est ce qui justifie l'examen des contraintes
     <code class="literal">CHECK</code> uniquement quand les lignes sont insérées ou
     mises à jour, et non pas à d'autres moments. (Cet avertissement sur la
     non référence aux données d'autres tables est en fait un cas particulier
     de cette restriction.)
    </p><p>
     Un exemple d'une façon habituelle de casser cette supposition est de
     référencer une fonction utilisateur dans une expression
     <code class="literal">CHECK</code>, puis de changer le comportement de cette
     fonction. <span class="productname">PostgreSQL</span> n'interdit pas cela,
     mais il ne notera pas qu'il y a des lignes dans la table qui violent
     maintenant la contrainte <code class="literal">CHECK</code>. Ceci sera la cause
     d'un échec de la restauration d'une sauvegarde de cette base. La façon
     recommandée de gérer de tels changements revient à supprimer la
     contrainte (en utilisant <code class="command">ALTER TABLE</code>), d'ajuster la
     définition de la fonction, et d'ajouter de nouveau la contrainte, ce qui
     causera une nouvelle vérification des lignes de la table.
    </p></div></div><div class="sect2" id="DDL-ALTER-ADDING-A-CONSTRAINT"><div class="titlepage"><div><div><h3 class="title">5.6.3. Ajouter une contrainte <a href="#DDL-ALTER-ADDING-A-CONSTRAINT" class="id_link">#</a></h3></div></div></div><a id="id-1.5.4.8.7.2" class="indexterm"></a><p>
    Pour ajouter une contrainte, la syntaxe de contrainte de table est
    utilisée. Par exemple :

    </p><pre class="programlisting">ALTER TABLE produits ADD CHECK (nom &lt;&gt; '');
ALTER TABLE produits ADD CONSTRAINT autre_nom UNIQUE (no_produit);
ALTER TABLE produits ADD FOREIGN KEY (id_groupe_produit) REFERENCES groupes_produits;</pre><p>

    Pour ajouter une contrainte NOT NULL, qui ne peut pas être écrite sous
    forme d'une contrainte de table, la syntaxe suivante est utilisée :

    </p><pre class="programlisting">ALTER TABLE produits ALTER COLUMN no_produit SET NOT NULL;</pre><p>
   </p><p>
    La contrainte étant immédiatement vérifiée, les données de la table
    doivent satisfaire la contrainte avant qu'elle ne soit ajoutée.
   </p></div><div class="sect2" id="DDL-ALTER-REMOVING-A-CONSTRAINT"><div class="titlepage"><div><div><h3 class="title">5.6.4. Supprimer une contrainte <a href="#DDL-ALTER-REMOVING-A-CONSTRAINT" class="id_link">#</a></h3></div></div></div><a id="id-1.5.4.8.8.2" class="indexterm"></a><p>
    Pour supprimer une contrainte, il faut connaître son nom. Si elle a été
    explicitement nommée, il n'y a aucune difficulté. Dans le cas contraire,
    le système a affecté un nom généré qu'il faudra identifier. La commande
    <code class="literal">\d <em class="replaceable"><code>table</code></em></code> de
    <span class="application">psql</span> peut être utile ici ; d'autres
    interfaces offrent aussi la possibilité d'examiner les détails de table.
    La commande est :

    </p><pre class="programlisting">ALTER TABLE produits DROP CONSTRAINT un_nom;</pre><p>
   </p><p>
    Comme pour la suppression d'une colonne, <code class="literal">CASCADE</code> peut
    être ajouté pour supprimer une contrainte dont dépendent d'autres objets.
    Une contrainte de clé étrangère, par exemple, dépend d'une contrainte de
    clé primaire ou d'unicité sur la(les) colonne(s) référencée(s).
   </p><p>
    Cela fonctionne de la même manière pour tous les types de contraintes, à
    l'exception des contraintes NOT NULL. Pour supprimer une contrainte NOT
    NULL, on écrit :

    </p><pre class="programlisting">ALTER TABLE produits ALTER COLUMN no_produit DROP NOT NULL;</pre><p>

    (Les contraintes NOT NULL n'ont pas de noms.)
   </p></div><div class="sect2" id="DDL-ALTER-COLUMN-DEFAULT"><div class="titlepage"><div><div><h3 class="title">5.6.5. Modifier la valeur par défaut d'une colonne <a href="#DDL-ALTER-COLUMN-DEFAULT" class="id_link">#</a></h3></div></div></div><a id="id-1.5.4.8.9.2" class="indexterm"></a><p>
    La commande de définition d'une nouvelle valeur par défaut de colonne
    ressemble à celle-ci :

    </p><pre class="programlisting">ALTER TABLE produits ALTER COLUMN prix SET DEFAULT 7.77;</pre><p>

    Cela n'affecte pas les lignes existantes de la table, mais uniquement la
    valeur par défaut pour les futures commandes <code class="command">INSERT</code>.
   </p><p>
    Pour retirer toute valeur par défaut, on écrit :

    </p><pre class="programlisting">ALTER TABLE produits ALTER COLUMN prix DROP DEFAULT;</pre><p>

    C'est équivalent à mettre la valeur par défaut à NULL. En conséquence, il
    n'y a pas d'erreur à retirer une valeur par défaut qui n'a pas été
    définie car NULL est la valeur par défaut implicite.
   </p></div><div class="sect2" id="DDL-ALTER-COLUMN-TYPE"><div class="titlepage"><div><div><h3 class="title">5.6.6. Modifier le type de données d'une colonne <a href="#DDL-ALTER-COLUMN-TYPE" class="id_link">#</a></h3></div></div></div><a id="id-1.5.4.8.10.2" class="indexterm"></a><p>
    La commande de conversion du type de données d'une colonne ressemble à
    celle-ci :

    </p><pre class="programlisting">ALTER TABLE produits ALTER COLUMN prix TYPE numeric(10,2);</pre><p>

    Elle ne peut réussir que si chaque valeur de la colonne peut être
    convertie dans le nouveau type par une conversion implicite. Si une
    conversion plus complexe est nécessaire, une clause
    <code class="literal">USING</code> peut être ajoutée qui indique comment calculer
    les nouvelles valeurs à partir des anciennes.
   </p><p>
    <span class="productname">PostgreSQL</span> tente de convertir la valeur par
    défaut de la colonne le cas échéant, ainsi que toute contrainte
    impliquant la colonne. Mais ces conversions peuvent échouer ou produire
    des résultats surprenants. Il est souvent préférable de supprimer les
    contraintes de la colonne avant d'en modifier le type, puis d'ajouter
    ensuite les contraintes convenablement modifiées.
   </p></div><div class="sect2" id="DDL-ALTER-RENAMING-COLUMN"><div class="titlepage"><div><div><h3 class="title">5.6.7. Renommer une colonne <a href="#DDL-ALTER-RENAMING-COLUMN" class="id_link">#</a></h3></div></div></div><a id="id-1.5.4.8.11.2" class="indexterm"></a><p>
    Pour renommer une colonne :

    </p><pre class="programlisting">ALTER TABLE produits RENAME COLUMN no_produit TO numero_produit;</pre><p>
   </p></div><div class="sect2" id="DDL-ALTER-RENAMING-TABLE"><div class="titlepage"><div><div><h3 class="title">5.6.8. Renommer une table <a href="#DDL-ALTER-RENAMING-TABLE" class="id_link">#</a></h3></div></div></div><a id="id-1.5.4.8.12.2" class="indexterm"></a><p>
    Pour renommer une table :

    </p><pre class="programlisting">ALTER TABLE produits RENAME TO elements;</pre><p>
   </p></div></div></div></body></html>