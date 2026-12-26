<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>23.6. Tablespaces</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="manage-ag-dropdb.html" title="23.5. Détruire une base de données" /><link rel="next" href="charset.html" title="Chapitre 24. Localisation" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="managing-databases.html">Administration des bases de données</a></span> » <span class="breadcrumb-node">Tablespaces</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="manage-ag-dropdb.html" title="23.5. Détruire une base de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="managing-databases.html" title="Chapitre 23. Administration des bases de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="charset.html" title="Chapitre 24. Localisation">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">23.5. Détruire une base de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 24. Localisation</td></tr></table></div><div class="sect1" id="MANAGE-AG-TABLESPACES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">23.6. Tablespaces <a href="#MANAGE-AG-TABLESPACES" class="id_link">#</a></h2></div></div></div><a id="id-1.6.10.9.2" class="indexterm"></a><p>
   Les tablespaces dans <span class="productname">PostgreSQL</span> permettent aux
   administrateurs de bases de données de définir l'emplacement dans le
   système de fichiers où seront stockés les fichiers représentant les objets
   de la base de données. Une fois créé, un tablespace peut être référencé
   par son nom lors de la création d'objets.
  </p><p>
   En utilisant les tablespaces, un administrateur peut contrôler les
   emplacements sur le disque d'une installation
   <span class="productname">PostgreSQL</span>. Ceci est utile dans au moins deux
   cas. Tout d'abord, si la partition ou le volume sur lequel le groupe a été
   initialisé arrive à court d'espace disque mais ne peut pas être étendu, un
   tablespace peut être créé sur une partition différente et utilisé jusqu'à
   ce que le système soit reconfiguré.
  </p><p>
   Deuxièmement, les tablespaces permettent à un administrateur d'utiliser sa
   connaissance des objets de la base pour optimiser les performances. Par
   exemple, un index qui est très utilisé peut être placé sur un disque très
   rapide et disponible, comme un périphérique mémoire. En même temps, une
   table stockant des données archivées et peu utilisée ou dont les
   performances ne portent pas à conséquence pourra être stockée sur un disque
   système plus lent, moins cher.
  </p><div class="warning"><h3 class="title">Avertissement</h3><p>
    Même s'ils sont positionnés en dehors du répertoire de données principal
    de PostgreSQL, les tablespaces font partie intégrante de l'instance et
    <span class="emphasis"><em>ne peuvent pas</em></span> être considérés comme des ensembles
    autonomes de fichiers de données et ne peuvent par conséquent pas être
    rattachés à une autre instance ou sauvegardés individuellement.  De la
    même façon, si un tablespace est perdu (fichier supprimé, défaillance du
    disque dur, etc),  l'instance pourrait devenir illisible ou même incapable
    de démarrer.  Positionner un tablespace sur un système de fichiers
    temporaire comme un disque RAM met en péril la fiabilité de l'instance
    entière.
   </p></div><p>
   Pour définir un tablespace, utilisez la commande <a class="xref" href="sql-createtablespace.html" title="CREATE TABLESPACE"><span class="refentrytitle">CREATE TABLESPACE</span></a>, par exemple :
   <a id="id-1.6.10.9.7.2" class="indexterm"></a>

</p><pre class="programlisting">CREATE TABLESPACE espace_rapide LOCATION '/ssd1/postgresql/data';</pre><p>
   L'emplacement doit être un répertoire existant, dont le propriétaire doit
   être l'utilisateur du système d'exploitation démarrant
   <span class="productname">PostgreSQL</span>. Tous les objets créés par la suite
   dans le tablespace seront stockés dans des fichiers contenus dans ce
   répertoire. Cet emplacement ne doit pas être amovible ou volatile, sinon
   l'instance pourrait cesser de fonctionner si le tablespace venait à
   manquer ou être perdu.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Il n'y a généralement aucune raison de créer plus d'un tablespace sur un
    système de fichiers logique car vous ne pouvez pas contrôler
    l'emplacement des fichiers individuels à l'intérieur de ce système de
    fichiers logique. Néanmoins, <span class="productname">PostgreSQL</span> ne
    vous impose aucune limitation et, en fait, il n'est pas directement
    conscient des limites du système de fichiers sur votre système. Il stocke
    juste les fichiers dans les répertoires que vous lui indiquez.
   </p></div><p>
   La création d'un tablespace lui-même doit être fait en tant que
   superutilisateur de la base de données mais, après cela, vous pouvez
   autoriser des utilisateurs standards de la base de données à l'utiliser.
   Pour cela, donnez-leur le droit <code class="literal">CREATE</code> sur le
   tablespace.
  </p><p>
   Les tables, index et des bases de données entières peuvent être affectés à
   des tablespaces particuliers. Pour cela, un utilisateur disposant du droit
   <code class="literal">CREATE</code> sur un tablespace donné doit passer le nom du
   tablespace comme paramètre de la commande. Par exemple, ce qui suit crée
   une table dans le tablespace <code class="literal">espace1</code> :
</p><pre class="programlisting">CREATE TABLE foo(i int) TABLESPACE espace1;</pre><p>
  </p><p>
   Autrement, utilisez le paramètre <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TABLESPACE">default_tablespace</a> :
</p><pre class="programlisting">SET default_tablespace = espace1;
CREATE TABLE foo(i int);</pre><p>
   Quand <code class="varname">default_tablespace</code> est configuré avec autre chose
   qu'une chaîne vide, il fournit une clause <code class="literal">TABLESPACE</code>
   implicite pour les commandes <code class="command">CREATE TABLE</code> et
   <code class="command">CREATE INDEX</code> qui n'en ont pas d'explicites.
  </p><p>
   Il existe aussi un paramètre <a class="xref" href="runtime-config-client.html#GUC-TEMP-TABLESPACES">temp_tablespaces</a>, qui
   détermine l'emplacement des tables et index temporaires, ainsi les
   fichiers temporaires qui sont utilisés pour le tri de gros ensembles de
   données. Ce paramètre peut aussi contenir une liste de tablespaces, plutôt
   qu'une seule, pour que la charge associée aux objets temporaires soit
   répartie sur plusieurs tablespaces. Un membre de la liste est pris au
   hasard à chaque fois qu'un objet temporaire doit être créé.
  </p><p>
   Le tablespace associé avec une base de données est utilisé pour stocker
   les catalogues système de la base. De plus, il est l'espace par défaut
   pour les tables, index et fichiers temporaires créés à l'intérieur de
   cette base de données si aucune clause <code class="literal">TABLESPACE</code> n'est
   fournie et qu'aucune sélection n'est spécifiée par
   <code class="varname">default_tablespace</code> ou
   <code class="varname">temp_tablespaces</code> (comme approprié). Si une base de
   données est créée sans spécifier de tablespace pour elle, le serveur
   utilise le même tablespace que celui de la base modèle utilisée comme
   copie.
  </p><p>
   Deux tablespaces sont automatiquement créés lors de l'initialisation du
   cluster de bases de données. Le tablespace <code class="literal">pg_global</code>
   est utilisé pour les catalogues système partagés. Le tablespace
   <code class="literal">pg_default</code> est le tablespace par défaut des bases de
   données <code class="literal">template1</code> et <code class="literal">template0</code> (et,
   du coup, sera le tablespace par défaut pour les autres bases de données
   sauf en cas de surcharge par une clause <code class="literal">TABLESPACE</code> dans
   <code class="command">CREATE DATABASE</code>).
  </p><p>
   Une fois créé, un tablespace peut être utilisé à partir de toute base de
   données si l'utilisateur le souhaitant dispose du droit nécessaire. Ceci
   signifie qu'un tablespace ne peut pas supprimé tant que tous les objets de
   toutes les bases de données utilisant le tablespace n'ont pas été
   supprimés.
  </p><p>
   Pour supprimer un tablespace vide, utilisez la commande <a class="xref" href="sql-droptablespace.html" title="DROP TABLESPACE"><span class="refentrytitle">DROP TABLESPACE</span></a>.
  </p><p>
   Pour déterminer l'ensemble des tablespaces existants, examinez le
   catalogue système <a class="link" href="catalog-pg-tablespace.html" title="53.56. pg_tablespace"><code class="structname">pg_tablespace</code></a>,
   par exemple
</p><pre class="synopsis">SELECT spcname FROM pg_tablespace;</pre><p>
   La métacommande <code class="literal">\db</code> du programme <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a> est aussi utile pour afficher les tablespaces
   existants.
  </p><p>
   Le répertoire <code class="filename">$PGDATA/pg_tblspc</code> contient des liens
   symboliques qui pointent vers chacun des tablespaces utilisateur dans le
   groupe. Bien que non recommandé, il est possible d'ajuster la
   configuration des tablespaces à la main en redéfinissant ces liens. Cette
   opération ne doit jamais être réalisée alors que le serveur est en cours
   d'exécution. Notez qu'avec les versions 9.1 et antérieures de PostgreSQL
   9.1, vous aurez aussi besoin de mettre à jour le catalogue
   <code class="structname">pg_tablespace</code> avec les nouveaux emplacements. (Si
   vous ne le faites pas, <code class="literal">pg_dump</code> continuera à afficher
   les anciens emplacements des tablespaces.)
  </p></div></div></body></html>