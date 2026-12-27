---
title: "GET DESCRIPTOR"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">GET DESCRIPTOR</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-sql-get-descriptor.html">18</a> / <strong>17</strong> / <a href="../16/ecpg-sql-get-descriptor.html">16</a> / <a href="../15/ecpg-sql-get-descriptor.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-execute-immediate.html" title="EXECUTE IMMEDIATE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="34.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-open.html" title="OPEN">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">EXECUTE IMMEDIATE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> OPEN</td></tr></table></div><a id="ECPG-SQL-GET-DESCRIPTOR"></a><div class="titlepage"></div></div>

## GET DESCRIPTOR

<div class="pgContent"><p>GET DESCRIPTOR — récupère des informations d'une zone de descripteur SQL</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
GET DESCRIPTOR <em class="replaceable"><code>nom_descripteur</code></em> <em class="replaceable"><code>:cvariable</code></em> = <em class="replaceable"><code>element_entete_descripteur</code></em>
GET DESCRIPTOR <em class="replaceable"><code>nom_descripteur</code></em> VALUE <em class="replaceable"><code>numero_colonne</code></em> <em class="replaceable"><code>:cvariable</code></em> = <em class="replaceable"><code>element_descripteur</code></em> [, ... ]
   </pre></div>

## Description { id="id-1.7.5.20.11.3" }

<div class="pgContent"><p>
    <code class="command">GET DESCRIPTOR</code> récupère des informations
    à propos du résultat d'une requête à partir d'une zone de
    descripteur SQL et les stocke dans des variables hôtes. Une
    zone de descripteur est d'ordinaire remplie en utilisant
    <code class="command">FETCH</code> ou <code class="command">SELECT</code> avant
    d'utiliser cette commande pour transférer l'information dans des
    variables du langage hôte.
   </p><p>
    Cette commande a deux formes : la première forme récupère les
    objets de <span class="quote">« <span class="quote">l'entête</span> »</span> du descripteur, qui s'appliquent
    au jeu de résultat dans son ensemble. Un exemple est le nombre
    d'enregistrements. La seconde forme, qui nécessite le nombre de
    colonnes comme paramètre additionnel, récupère des informations
    sur une colonne particulière. Par exemple, le type de la colonne,
    et la valeur réelle de la colonne.
   </p></div>

## Paramètres { id="id-1.7.5.20.11.4" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-GET-DESCRIPTOR-DESCRIPTOR-NAME"><span class="term"><em class="replaceable"><code>nom_descripteur</code></em></span> <a href="#ECPG-SQL-GET-DESCRIPTOR-DESCRIPTOR-NAME" class="id_link">#</a></dt><dd><p>
       Un nom de descripteur.
      </p></dd><dt id="ECPG-SQL-GET-DESCRIPTOR-DESCRIPTOR-HEADER-ITEM"><span class="term"><em class="replaceable"><code>element_entete_descripteur</code></em></span> <a href="#ECPG-SQL-GET-DESCRIPTOR-DESCRIPTOR-HEADER-ITEM" class="id_link">#</a></dt><dd><p>
       Un marqueur identifiant de quel objet de l'entête récupérer l'information.
       Seul <code class="literal">COUNT</code>, qui donne le nombre de colonnes dans le résultat,
       est actuellement supporté.
      </p></dd><dt id="ECPG-SQL-GET-DESCRIPTOR-COLUMN-NUMBER"><span class="term"><em class="replaceable"><code>numero_colonne</code></em></span> <a href="#ECPG-SQL-GET-DESCRIPTOR-COLUMN-NUMBER" class="id_link">#</a></dt><dd><p>
       Le numéro de la colonne à propos duquel on veut récupérer
       des informations. Le compte commence à 1.
      </p></dd><dt id="ECPG-SQL-GET-DESCRIPTOR-DESCRIPTOR-ITEM"><span class="term"><em class="replaceable"><code>element_descripteur</code></em></span> <a href="#ECPG-SQL-GET-DESCRIPTOR-DESCRIPTOR-ITEM" class="id_link">#</a></dt><dd><p>
       Un marqueur identifiant quel élément d'information récupérer
       d'une colonne. Voir <a class="xref" href="ecpg-descriptors.html#ECPG-NAMED-DESCRIPTORS" title="34.7.1. Zones de Descripteur SQL nommées">Section 34.7.1</a>
       pour une liste d'objets supportés.
      </p></dd><dt id="ECPG-SQL-GET-DESCRIPTOR-CVARIABLE"><span class="term"><em class="replaceable"><code>cvariable</code></em></span> <a href="#ECPG-SQL-GET-DESCRIPTOR-CVARIABLE" class="id_link">#</a></dt><dd><p>
       Une variable hôte qui recevra les données récupérées de la
       zone de descripteur.
      </p></dd></dl></div></div>

## Exemples { id="id-1.7.5.20.11.5" }

<div class="pgContent"><p>
    Un exemple de récupération du nombre de colonnes dans un résultat:
    </p><pre class="programlisting">
EXEC SQL GET DESCRIPTOR d :d_count = COUNT;
    </pre><p>
   </p><p>
    Un exemple de récupération de la longueur des données de la première colonne:
    </p><pre class="programlisting">
EXEC SQL GET DESCRIPTOR d VALUE 1 :d_returned_octet_length = RETURNED_OCTET_LENGTH;
    </pre><p>
   </p><p>
    Un exemple de récupération des données de la seconde colonne en
    tant que chaîne:
    </p><pre class="programlisting">
EXEC SQL GET DESCRIPTOR d VALUE 2 :d_data = DATA;
    </pre><p>
   </p><p>
    Voici un exemple pour la procédure complète, lors de l'exécution
    de <code class="literal">SELECT current_database();</code> et montrant le
    nombre de colonnes, la longueur de la colonne, et la données de
    la colonne:
    </p><pre class="programlisting">
int
main(void)
{
EXEC SQL BEGIN DECLARE SECTION;
    int  d_count;
    char d_data[1024];
    int  d_returned_octet_length;
EXEC SQL END DECLARE SECTION;

    EXEC SQL CONNECT TO testdb AS con1 USER testuser;
    EXEC SQL ALLOCATE DESCRIPTOR d;

    /* Déclarer un curseur, l'ouvrir, et assigner un descripteur au curseur */
    EXEC SQL DECLARE cur CURSOR FOR SELECT current_database();
    EXEC SQL OPEN cur;
    EXEC SQL FETCH NEXT FROM cur INTO SQL DESCRIPTOR d;

    /* Récupérer le nombre total de colonnes */
    EXEC SQL GET DESCRIPTOR d :d_count = COUNT;
    printf("d_count                 = %d\n", d_count);

    /* Récupérer la longueur d'une colonne retournée */
    EXEC SQL GET DESCRIPTOR d VALUE 1 :d_returned_octet_length = RETURNED_OCTET_LENGTH;
    printf("d_returned_octet_length = %d\n", d_returned_octet_length);

    /* Récupérer la colonne retournée en tant que chaîne */
    EXEC SQL GET DESCRIPTOR d VALUE 1 :d_data = DATA;
    printf("d_data                  = %s\n", d_data);

    /* Fermer */
    EXEC SQL CLOSE cur;
    EXEC SQL COMMIT;

    EXEC SQL DEALLOCATE DESCRIPTOR d;
    EXEC SQL DISCONNECT ALL;

    return 0;
}
    </pre><p>
    Quand l'exemple est exécuté, son résultat ressemble à ceci:
    </p><pre class="screen">
d_count                 = 1
d_returned_octet_length = 6
d_data                  = testdb
    </pre><p>
   </p></div>

## Compatibilité { id="id-1.7.5.20.11.6" }

<div class="pgContent"><p>
    <code class="command">GET DESCRIPTOR</code> est spécifié dans le standard SQL.
   </p></div>

## Voir aussi { id="id-1.7.5.20.11.7" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="ecpg-sql-allocate-descriptor.html" title="ALLOCATE DESCRIPTOR">ALLOCATE DESCRIPTOR</a>, <a class="xref" href="ecpg-sql-set-descriptor.html" title="SET DESCRIPTOR">SET DESCRIPTOR</a></span></div>
