<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>75.4. Commandes BKI</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="bki-format.html" title="75.3. Format des fichiers BKI" /><link rel="next" href="bki-structure.html" title="75.5. Structure du fichier BKI de « bootstrap »" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="bki.html">Déclaration du catalogue système et contenu initial</a></span> » <span class="breadcrumb-node">Commandes <acronym class="acronym">BKI</acronym></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="bki-format.html" title="75.3. Format des fichiers BKI">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="bki.html" title="Chapitre 75. Déclaration du catalogue système et contenu initial">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="bki-structure.html" title="75.5. Structure du fichier BKI de « bootstrap »">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">75.3. Format des fichiers <acronym class="acronym">BKI</acronym> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 75.5. Structure du fichier <acronym class="acronym">BKI</acronym> de <span class="quote">« <span class="quote">bootstrap</span> »</span></td></tr></table></div><div class="sect1" id="BKI-COMMANDS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">75.4. Commandes <acronym class="acronym">BKI</acronym> <a href="#BKI-COMMANDS" class="id_link">#</a></h2></div></div></div><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="literal">create</code>
     <em class="replaceable"><code>tablename</code></em>
     <em class="replaceable"><code>tableoid</code></em>
     [<span class="optional"><code class="literal">bootstrap</code></span>]
     [<span class="optional"><code class="literal">shared_relation</code></span>]
     [<span class="optional"><code class="literal">rowtype_oid</code> <em class="replaceable"><code>oid</code></em></span>]
     (<em class="replaceable"><code>name1</code></em> =
     <em class="replaceable"><code>type1</code></em>
     [<span class="optional">FORCE NOT NULL | FORCE NULL </span>] [<span class="optional">,
      <em class="replaceable"><code>name2</code></em> =
      <em class="replaceable"><code>type2</code></em>
      [<span class="optional">FORCE NOT NULL | FORCE NULL </span>],
      ...</span>])
    </span></dt><dd><p>
      Crée une table nommée <em class="replaceable"><code>nomtable</code></em>,
      possédant l'OID
      <em class="replaceable"><code>tableoid</code></em> et composée des colonnes
      données entre parenthèses.
     </p><p>
      Les types de colonnes suivants sont supportés directement par
      <code class="filename">bootstrap.c</code>: <code class="type">bool</code>,
      <code class="type">bytea</code>, <code class="type">char</code> (1 byte),
      <code class="type">name</code>, <code class="type">int2</code>,
      <code class="type">int4</code>, <code class="type">regproc</code>, <code class="type">regclass</code>,
      <code class="type">regtype</code>, <code class="type">text</code>,
      <code class="type">oid</code>, <code class="type">tid</code>, <code class="type">xid</code>,
      <code class="type">cid</code>, <code class="type">int2vector</code>, <code class="type">oidvector</code>,
      <code class="type">_int4</code> (array), <code class="type">_text</code> (array),
      <code class="type">_oid</code> (array), <code class="type">_char</code> (array),
      <code class="type">_aclitem</code> (array). Bien qu'il soit possible de créer des
      tables contenant des colonnes d'autres types, cela ne peut pas être
      réalisé avant que <code class="structname">pg_type</code> ne soit créé et
      rempli avec les entrées
      appropriées. (Ce qui signifie en fait que seuls ces types de colonnes
      peuvent être utilisés dans les tables utilisant le
      <span class="quote">« <span class="quote">bootstrap</span> »</span> mais que les catalogues ne l'utilisant pas
      peuvent contenir tout type interne.)
     </p><p>
      Quand <code class="literal">bootstrap</code> est précisé, la table est
      uniquement construite sur disque ; rien n'est entré dans
      <code class="structname">pg_class</code>, <code class="structname">pg_attribute</code>,
      etc, pour cette table. Du coup, la table n'est pas accessible par les
      opérations SQL standard tant que ces entrées ne sont pas
      réalisées en dur (à l'aide de commandes <code class="literal">insert</code>).
      Cette option est utilisée pour créer <code class="structname">pg_class</code>, etc.
     </p><p>
      La table est créée partagée si <code class="literal">shared_relation</code> est
      indiqué. L'OID du type de ligne
      de la table (OID de <code class="structname">pg_type</code>) peut en option
      être indiquée via la clause <code class="literal">rowtype_oid</code> ; dans
      le cas contraire, un OID est automatiquement généré pour lui. (La clause
      <code class="literal">rowtype_oid</code> est inutile si
      <code class="literal">bootstrap</code> est spécifié, mais il peut néanmoins être
      fourni pour documentation.)
     </p></dd><dt><span class="term">
     <code class="literal">open</code> <em class="replaceable"><code>nomtable</code></em>
    </span></dt><dd><p>
      Ouvre la table nommée
      <em class="replaceable"><code>nomtable</code></em>
      pour l'ajout de données. Toute table alors ouverte est fermée.
     </p></dd><dt><span class="term">
     <code class="literal">close</code> <em class="replaceable"><code>nomtable</code></em>
    </span></dt><dd><p>
      Ferme la table ouverte. Le nom de la
      table peut être indiqué pour vérification mais ce n'est pas nécessaire.
     </p></dd><dt><span class="term">
     <code class="literal">insert</code> <code class="literal">(</code> [<span class="optional"><em class="replaceable"><code>valeur_oid</code></em></span>] <em class="replaceable"><code>valeur1</code></em> <em class="replaceable"><code>valeur2</code></em> ... <code class="literal">)</code>
    </span></dt><dd><p>
      Insère une nouvelle ligne dans la table ouverte en utilisant
      <em class="replaceable"><code>valeur1</code></em>,
      <em class="replaceable"><code>valeur2</code></em>, etc., comme valeurs de
      colonnes.
     </p><p>
      La valeur NULL peut être indiquée en utilisant le mot clé spécial
      <code class="literal">_null_</code>. Les valeurs qui ne ressemblent pas à des
      identifiants ou à des chaînes de nombres doivent être placées entre
      guillemets simples. (Pour inclure un guillemet simple dans une valeur,
      écrivez la deux fois. Les caractères d'échappement de chaîne
      (les antislash) sont aussi autorisés dans une chaîne.)
     </p></dd><dt><span class="term">
     <code class="literal">declare</code> [<span class="optional"><code class="literal">unique</code></span>]
     <code class="literal">index</code> <em class="replaceable"><code>nomindex</code></em>
     <em class="replaceable"><code>oidindex</code></em>
     <code class="literal">on</code> <em class="replaceable"><code>nomtable</code></em>
     <code class="literal">using</code> <em class="replaceable"><code>nomam</code></em>
     <code class="literal">(</code> <em class="replaceable"><code>classeop1</code></em>
     <em class="replaceable"><code>nom1</code></em>
     [<span class="optional">, ...</span>] <code class="literal">)</code>
    </span></dt><dd><p>
      Crée un index nommé
      <em class="replaceable"><code>nomindex</code></em>, d'OID
      <em class="replaceable"><code>indexoid</code></em>, sur la table nommée
      <em class="replaceable"><code>nomtable</code></em> en utilisant la
      méthode d'accès nommée <em class="replaceable"><code>nomam</code></em>.
      Les champs à indexer sont appelés
      <em class="replaceable"><code>nom1</code></em>,
      <em class="replaceable"><code>nom2</code></em> etc., et les classes d'opérateurs à
      utiliser sont respectivement
      <em class="replaceable"><code>classeop1</code></em>,
      <em class="replaceable"><code>classeop2</code></em> etc.
      Le fichier index est créé et les entrées appropriées du catalogue sont
      ajoutées pour lui, mais le contenu de l'index n'est pas initialisé par
      cette commande.
     </p></dd><dt><span class="term">
     <code class="literal">declare toast</code>
     <em class="replaceable"><code>toasttableoid</code></em>
     <em class="replaceable"><code>toastindexoid</code></em>
     <code class="literal">on</code> <em class="replaceable"><code>nomtable</code></em>
    </span></dt><dd><p>
      Crée une table TOAST pour la table nommée
      <em class="replaceable"><code>nomtable</code></em>.
      La table TOAST se voit affecter l'OID
      <em class="replaceable"><code>toasttableoid</code></em>
      et son index l'OID
      <em class="replaceable"><code>toastindexoid</code></em>.
      Comme avec <code class="literal">declare index</code>, le remplissage de l'index
      est reporté.
     </p></dd><dt><span class="term"><code class="literal">build indices</code></span></dt><dd><p>
      Remplit les index précédemment déclarés.
     </p></dd></dl></div></div></div></body></html>