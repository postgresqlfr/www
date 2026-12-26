<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.7. pg_file_settings</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-cursors.html" title="54.6. pg_cursors" /><link rel="next" href="view-pg-group.html" title="54.8. pg_group" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_file_settings</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-cursors.html" title="54.6. pg_cursors">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-group.html" title="54.8. pg_group">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.6. <code class="structname">pg_cursors</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.8. <code class="structname">pg_group</code></td></tr></table></div><div class="sect1" id="VIEW-PG-FILE-SETTINGS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.7. <code class="structname">pg_file_settings</code> <a href="#VIEW-PG-FILE-SETTINGS" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.11.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_file_settings</code> fournit un
   résumé du contenu des fichiers de configuration du serveur. Une
   ligne apparaît dans cette vue pour chaque entrée <span class="quote">« <span class="quote">nom =
    valeur</span> »</span> apparaissant dans les fichiers, avec des annotations
   indiquant si la valeur peut être appliquée avec succès. Des lignes
   additionnelles peuvent apparaître pour des problèmes non liés aux
   entrées <span class="quote">« <span class="quote">nom = valeur</span> »</span>, comme des erreurs de syntaxe
   dans les fichiers.
  </p><p>
   Cette vue est utile pour vérifier que les changements envisagés
   dans les fichiers de configuration fonctionneront, ou pour
   diagnostiquer une erreur intervenue. Notez que cette vue rapporte
   sur le contenu <span class="emphasis"><em>courant</em></span> des fichiers, pas sur
   ce qui a été appliqué dernièrement par le serveur. (La vue <a class="link" href="view-pg-settings.html" title="54.24. pg_settings"><code class="structname">pg_settings</code></a>
   est généralement suffisante pour indiquer cela.)
  </p><p>
   Par défaut, la vue <code class="structname">pg_file_settings</code> peut être
   seulement lue par les superutilisateurs.
  </p><div class="table" id="id-1.10.5.11.6"><p class="title"><strong>Tableau 54.7. Colonnes de <code class="structname">pg_file_settings</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_file_settings" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sourcefile</code> <code class="type">text</code>
       </p>
       <p>
        Chemin complet du fichier de configuration
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sourceline</code> <code class="type">int4</code>
       </p>
       <p>
        Numéro de ligne dans le fichier de configuration où l'entrée apparaît
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqno</code> <code class="type">int4</code>
       </p>
       <p>
        L'ordre dans lequel les entrées sont traitées
        (1..<em class="replaceable"><code>n</code></em>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">name</code> <code class="type">text</code>
       </p>
       <p>
        Nom du paramètre de configuration
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">setting</code> <code class="type">text</code>
       </p>
       <p>
        Valeur à assigner au paramètre
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">applied</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si la valeur peut être appliquée avec succès
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">error</code> <code class="type">text</code>
       </p>
       <p>
        Si non NULL, un message d'erreur indiquant pourquoi cette
        entrée ne peut pas être appliquée
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Si le fichier de configuration contient des erreurs de syntaxe ou des
   noms de paramètres invalides, le serveur n'essaiera pas d'appliquer
   les réglages correspondants, et en conséquence tous les champs
   correspondants auront false pour valeur <code class="structfield">applied</code>.
   Dans de tels cas, il y aura une ou plusieurs lignes avec
   des champs <code class="structfield">error</code> non NULL indiquant
   le ou les problèmes. Dans le cas contraire, les réglages
   individuels seront appliquées si possible. Si un réglage
   individuel ne peut être appliqué (par exemple, une valeur
   invalide, ou le réglage ne peut être modifié qu'après le
   démarrage du serveur), il y aura un message approprié dans le
   champ <code class="structfield">error</code>. Une autre manière d'avoir
   une entrée avec un champ <code class="structfield">applied</code> à false
   est que le réglage est réécrit par une entrée ultérieure dans le
   fichier de configuration. Ce cas n'est pas considéré comme une erreur,
   aussi rien n'apparaît dans le champ <code class="structfield">error</code>.
  </p><p>
   Voir <a class="xref" href="config-setting.html" title="20.1. Paramètres de configuration">Section 20.1</a> pour plus d'informations
   concernant les diverses manières de modifier les paramètres
   d'exécution.
  </p></div></div></body></html>