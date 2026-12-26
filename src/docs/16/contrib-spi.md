<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.41. spi -- exemples et fonctionnalités du Server Programming Interface</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sepgsql.html" title="F.40. sepgsql -- module de sécurité SELinux pour le contrôle d'accès basé sur les labels" /><link rel="next" href="sslinfo.html" title="F.42. sslinfo -- obtenir des informations SSL du client" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">spi  --  exemples et fonctionnalités du Server Programming Interface</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sepgsql.html" title="F.40. sepgsql  -- &#10;   module de sécurité SELinux pour le contrôle d'accès basé sur les labels">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sslinfo.html" title="F.42. sslinfo  --  obtenir des informations SSL du client">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.40. sepgsql  -- 
   module de sécurité SELinux pour le contrôle d'accès basé sur les labels </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.42. sslinfo  --  obtenir des informations SSL du client</td></tr></table></div><div class="sect1" id="CONTRIB-SPI"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.41. spi  --  exemples et fonctionnalités du Server Programming Interface <a href="#CONTRIB-SPI" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="contrib-spi.html#CONTRIB-SPI-REFINT">F.41.1. refint  --  fonctions de codage de l'intégrité
   référentielle</a></span></dt><dt><span class="sect2"><a href="contrib-spi.html#CONTRIB-SPI-AUTOINC">F.41.2. autoinc  --  fonctions pour l'incrémentation automatique
   d'un champ</a></span></dt><dt><span class="sect2"><a href="contrib-spi.html#CONTRIB-SPI-INSERT-USERNAME">F.41.3. insert_username  --  fonctions pour tracer les utilisateurs qui
   ont modifié une table</a></span></dt><dt><span class="sect2"><a href="contrib-spi.html#CONTRIB-SPI-MODDATETIME">F.41.4. moddatetime  --  fonctions pour tracer la date et l'heure
   de la dernière modification</a></span></dt></dl></div><a id="id-1.11.7.52.2" class="indexterm"></a><p>
  Le module <span class="application">spi</span> fournit plusieurs exemples
  fonctionnels d'utilisation de l'<a class="link" href="spi.html" title="Chapitre 47. Interface de programmation serveur">interface de
   programmation du serveur (<span class="foreignphrase"><em class="foreignphrase">Server Programming
    Interface</em></span>)</a> (<acronym class="acronym">SPI</acronym>) et des
  triggers. Bien que ces fonctions aient un
  intérêt certain, elles sont encore plus utiles en tant qu'exemples
  à modifier pour atteindre ses propres buts. Les fonctions sont suffisamment
  généralistes pour être utilisées avec une table quelconque, mais la création d'un
  trigger impose que les noms des tables et des champs soient précisés
  (comme cela est décrit ci-dessous).
 </p><p>
  Chaque groupe de fonctions décrit ci-dessous est fourni comme une extension
  installable séparément.
 </p><div class="sect2" id="CONTRIB-SPI-REFINT"><div class="titlepage"><div><div><h3 class="title">F.41.1. refint  --  fonctions de codage de l'intégrité
   référentielle <a href="#CONTRIB-SPI-REFINT" class="id_link">#</a></h3></div></div></div><p>
   <code class="function">check_primary_key()</code> et
   <code class="function">check_foreign_key()</code> sont utilisées pour vérifier les
   contraintes de clé étrangère. (Cette fonctionnalité est dépassée depuis
   longtemps par le mécanisme interne, mais le module conserve un rôle
   d'exemple. Ce module sera supprimée dans
   <span class="productname">PostgreSQL</span> 20.)
  </p><div class="note"><h3 class="title">Note</h3><p>
    <code class="filename">refint</code> requiert un
    <a class="link" href="ddl-schemas.html#DDL-SCHEMAS-PATTERNS" title="5.9.6. Utilisation">modèle d'utilisation sécurisée du
    schéma</a> et les types de données où l'opérateur d'égalité est
    nommé <code class="literal">=</code>.
   </p></div><p>
   <code class="function">check_primary_key()</code> vérifie la table de référence.
   Pour l'utiliser, on crée un trigger <code class="literal">BEFORE INSERT OR UPDATE</code>
   qui utilise cette fonction sur une table référençant une autre table.
   En arguments du trigger, on trouve : le nom de la colonne
   de la table référençant qui forme la clé étrangère, le nom de la table
   référencée et le nom de la colonne de la table référencée qui forme la
   clé primaire/unique. Il peut y avoir plusieurs colonnes. Pour gérer
   plusieurs clés étrangères, on crée un trigger pour chaque référence.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Les arguments de nom de la table et des colonnes
    <span class="emphasis"><em>référencés</em></span> à <code class="function">check_primary_key()</code>
    sont copiés tels quels dans les requêtes SQL générées en interne et, de ce
    fait, doivent être entre guillemets doubles par l'utilisateur si nécessaire
    dans la commande <code class="command">CREATE TRIGGER</code>. Voir
    <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-IDENTIFIERS" title="4.1.1. identificateurs et mots-clés">Section 4.1.1</a> pour plus d'informations sur la
    mise entre guillemets des identifiants SQL. Inversement, les arguments des
    noms de colonne de la table <span class="emphasis"><em>référençante</em></span> ne doivent pas
    être entre guillemets doubles. Voir l'exemple suivant d'utilisation correcte
    de <code class="function">check_primary_key()</code> :
</p><pre class="programlisting">
CREATE TRIGGER mytrigger
BEFORE INSERT OR UPDATE ON referencing_table
FOR EACH ROW EXECUTE PROCEDURE
check_primary_key (
    'column A', 'column B',         -- colonnes de la table référençante
    'myschema."referenced table"',  -- table référencée
    '"column A"', '"column B"'      -- colonnes de la table référencée
);
</pre><p>
   </p></div><p>
   <code class="function">check_foreign_key()</code> vérifie la table référencée.
   Pour l'utiliser, on crée un trigger <code class="literal">BEFORE DELETE OR UPDATE</code>
   qui utilise cette fonction sur une table référencée par d'autres tables.
   En arguments du trigger, on trouve : le nombre de tables référençant pour
   lesquelles la fonction réalise la vérification, l'action à exécuter si une clé
   de référence est trouvée (<code class="literal">cascade</code>  --  pour supprimer
   une ligne qui référence, <code class="literal">restrict</code>  --  pour annuler la
   transaction si des clés de référence existent, <code class="literal">setnull</code>
    --  pour initialiser les champs des clés référençant à NULL), les noms
   des colonnes de la table surveillées par le trigger, colonnes qui
   forment la clé primaire/unique, puis le nom de la table référençant et les noms des
   colonnes (répétés pour autant de tables référençant que cela est précisé par
   le premier argument). Les colonnes de clé
   primaire/unique doivent être marquées NOT NULL et posséder un index
   d'unicité.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Le nom de la table et colonne <span class="emphasis"><em>référençante</em></span> en arguments
    de <code class="function">check_foreign_key()</code> sont copiés tels quels dans
    les requêtes SQL générées en interne et doivent de ce fait être mises entre
    guillemets doubles par l'utilisateur si nécessaire dans la commande
    <code class="command">CREATE TRIGGER</code>. Voir
    <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-IDENTIFIERS" title="4.1.1. identificateurs et mots-clés">Section 4.1.1</a> pour plus d'informations sur la mise
    entre guillemets des identifiants SQL. À l'inverse, le nom de colonne
    <span class="emphasis"><em>référencée</em></span> en argument ne doit pas être mis entre
    guillemets doubles. Voir l'exemple suivant d'utilisation correcte de
    <code class="function">check_foreign_key()</code> :
</p><pre class="programlisting">
CREATE TRIGGER mytrigger
BEFORE DELETE OR UPDATE ON referenced_table
FOR EACH ROW EXECUTE PROCEDURE
check_foreign_key (
    1,                              -- nombre de tables référençantes
    'cascade',                      -- action
    'column A', 'column B',         -- colonnes référencées
    'myschema."referencing table"', -- table référençante
    '"column A"', '"column B"'      -- colonnes de la table référençante
);
</pre><p>
   </p></div><p>
   Il y a des exemples dans <code class="filename">refint.example</code>.
  </p></div><div class="sect2" id="CONTRIB-SPI-AUTOINC"><div class="titlepage"><div><div><h3 class="title">F.41.2. autoinc  --  fonctions pour l'incrémentation automatique
   d'un champ <a href="#CONTRIB-SPI-AUTOINC" class="id_link">#</a></h3></div></div></div><p>
   <code class="function">autoinc()</code> est un trigger qui stocke la prochaine valeur
   d'une séquence dans un champ de type integer. Cela recouvre quelque peu
   la fonctionnalité interne de la colonne <span class="quote">« <span class="quote">serial</span> »</span>, mais
   ce n'est pas strictement identique : <code class="function">autoinc()</code>
   surcharge les tentatives de substitution d'une valeur différente pour ce
   champ lors des insertions et, optionnellement, peut aussi être utilisé pour
   incrémenter le champ lors des mises à jour.
  </p><p>
   Pour l'utiliser, on crée un trigger <code class="literal">BEFORE INSERT</code> (ou
   en option <code class="literal">BEFORE INSERT OR UPDATE</code>) qui utilise cette
   fonction. Le trigger accepte deux arguments : le nom de la
   colonne de type integer à modifier et le nom de la séquence qui fournit
   les valeurs. (En fait, plusieurs paires de noms peuvent être indiquées pour
   actualiser plusieurs colonnes.)
  </p><p>
   Un exemple est fourni dans <code class="filename">autoinc.example</code>.
  </p></div><div class="sect2" id="CONTRIB-SPI-INSERT-USERNAME"><div class="titlepage"><div><div><h3 class="title">F.41.3. insert_username  --  fonctions pour tracer les utilisateurs qui
   ont modifié une table <a href="#CONTRIB-SPI-INSERT-USERNAME" class="id_link">#</a></h3></div></div></div><p>
   <code class="function">insert_username()</code> est un trigger qui stocke le
   nom de l'utilisateur courant dans un champ texte. C'est utile pour
   savoir quel est le dernier utilisateur à avoir modifié une ligne particulière d'une
   table.
  </p><p>
   Pour l'utiliser, on crée un trigger <code class="literal">BEFORE INSERT</code> et/ou
   <code class="literal">UPDATE</code> qui utilise cette fonction. Le trigger prend
   pour seul argument le nom de la colonne texte à modifier.
  </p><p>
   Un exemple est fourni dans <code class="filename">insert_username.example</code>.
  </p></div><div class="sect2" id="CONTRIB-SPI-MODDATETIME"><div class="titlepage"><div><div><h3 class="title">F.41.4. moddatetime  --  fonctions pour tracer la date et l'heure
   de la dernière modification <a href="#CONTRIB-SPI-MODDATETIME" class="id_link">#</a></h3></div></div></div><p>
   <code class="function">moddatetime()</code> est un trigger qui stocke la date et
   l'heure de la dernière modification dans un champ de type
   <code class="type">timestamp</code>. C'est utile pour savoir quand a eu lieu la
   dernière modification sur une ligne particulière d'une table.
  </p><p>
   Pour l'utiliser, on crée un trigger <code class="literal">BEFORE UPDATE</code> qui
   utilise cette fonction. Le trigger prend pour seul argument le
   nom de la colonne de type à modifier.
   La colonne doit être de type <code class="type">timestamp</code> ou <code class="type">timestamp with
    time zone</code>.
  </p><p>
   Un exemple est fourni dans <code class="filename">moddatetime.example</code>.
  </p></div></div></div></body></html>