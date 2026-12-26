<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.29. pg_language</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-init-privs.html" title="53.28. pg_init_privs" /><link rel="next" href="catalog-pg-largeobject.html" title="53.30. pg_largeobject" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_language</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-init-privs.html" title="53.28. pg_init_privs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-largeobject.html" title="53.30. pg_largeobject">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.28. <code class="structname">pg_init_privs</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.30. <code class="structname">pg_largeobject</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-LANGUAGE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.29. <code class="structname">pg_language</code> <a href="#CATALOG-PG-LANGUAGE" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.31.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_language</code> enregistre les langages
   utilisables pour l'écriture de fonctions ou
   procédures stockées. Voir <a class="xref" href="sql-createlanguage.html" title="CREATE LANGUAGE"><span class="refentrytitle">CREATE LANGUAGE</span></a> et dans le
   <a class="xref" href="xplang.html" title="Chapitre 42. Langages de procédures">Chapitre 42</a> pour plus d'information sur les gestionnaires
   de langages.
  </p><div class="table" id="id-1.10.4.31.4"><p class="title"><strong>Tableau 53.29. Colonnes de <code class="structname">pg_language</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_language" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oid</code> <code class="type">oid</code>
       </p>
       <p>
        Identifiant de ligne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">lanname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du langage
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">lanowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire du langage
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">lanispl</code> <code class="type">bool</code>
       </p>
       <p>
        Faux pour les langages internes (comme <acronym class="acronym">SQL</acronym>) et
        vrai pour les langages utilisateur. À l'heure actuelle,
        <span class="application">pg_dump</span> utilise ce champ pour déterminer
        les langages à sauvegarder mais cela peut être
        un jour remplacé par un mécanisme différent.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">lanpltrusted</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai s'il s'agit d'un langage de confiance
        (<span class="foreignphrase"><em class="foreignphrase">trusted</em></span>), ce qui signifie qu'il
        est supposé ne pas donner accès à ce qui dépasse
        l'exécution normale des requêtes SQL. Seuls les superutilisateurs
        peuvent créer des fonctions dans des langages qui ne sont pas dignes de
        confiance.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">lanplcallfoid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Pour les langages non-internes, ceci référence le gestionnaire de
        langage, fonction spéciale en charge de l'exécution de toutes
        les fonctions écrites dans ce langage. Zéro pour les langages internes.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">laninline</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Ceci référence une fonction qui est capable d'exécuter des blocs de
        code anonyme <span class="quote">« <span class="quote">en ligne</span> »</span> (blocs <a class="xref" href="sql-do.html" title="DO"><span class="refentrytitle">DO</span></a>).
        Zéro si les blocs en ligne ne sont pas supportés
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">lanvalidator</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Ceci référence une fonction de validation de langage, en charge de
        vérifier la syntaxe et la validité des nouvelles fonctions lors de
        leur création. 0 si aucun validateur n'est fourni.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">lanacl</code> <code class="type">aclitem[]</code>
       </p>
       <p>
        Droits d'accès ;; voir <a class="xref" href="ddl-priv.html" title="5.7. Droits">Section 5.7</a>
        pour les détails.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div></div></body></html>