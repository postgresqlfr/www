<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>9.28. Fonctions trigger</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="functions-admin.html" title="9.27. Fonctions d'administration système" /><link rel="next" href="functions-event-triggers.html" title="9.29. Fonctions de trigger d'événement" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions trigger</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-admin.html" title="9.27. Fonctions d'administration système">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-event-triggers.html" title="9.29. Fonctions de trigger d'événement">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.27. Fonctions d'administration système </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.29. Fonctions de trigger d'événement</td></tr></table></div><div class="sect1" id="FUNCTIONS-TRIGGER"><div class="titlepage"><div><div><h2 class="title" style="clear: both">9.28. Fonctions trigger <a href="#FUNCTIONS-TRIGGER" class="id_link">#</a></h2></div></div></div><p>
Bien que la très grande majorité des triggers implique des fonctions
triggers écrites par les utilisateurs,
<span class="productname">PostgreSQL</span> fournit quelques fonctions triggers
natives, pouvant être utilisées directement dans des triggers définis par
un utilisateur. Elles sont résumées dans <a class="xref" href="functions-trigger.html#BUILTIN-TRIGGERS-TABLE" title="Tableau 9.103. Fonctions triggers natives">Tableau 9.103</a>. (Des fonctions triggers natives
supplémentaires existent pour implémenter des contraintes de clés
étrangères et des contraintes d'index différés. Ce ne sont pas celles
documentées ici car les utilisateurs ne les utilisent pas directement.)
</p><p>
Pour plus d'informations sur la création de triggers, voir <a class="xref" href="sql-createtrigger.html" title="CREATE TRIGGER"><span class="refentrytitle">CREATE TRIGGER</span></a>.
</p><div class="table" id="BUILTIN-TRIGGERS-TABLE"><p class="title"><strong>Tableau 9.103. Fonctions triggers natives</strong></p><div class="table-contents"><table class="table" summary="Fonctions triggers natives" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
     Fonction
    </p>
    <p>
     Description
    </p>
    <p>
     Exemple d'utilisation
    </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.34.4.2.2.1.1.1.1" class="indexterm"></a>
     <code class="function">suppress_redundant_updates_trigger</code> ( )
     → <code class="returnvalue">trigger</code>
    </p>
    <p>
     Supprime les opérations de mise à jour à vide. Voir ci-dessous pour
     les détails.
    </p>
    <p>
     <code class="literal">CREATE TRIGGER ... suppress_redundant_updates_trigger()</code>
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.34.4.2.2.2.1.1.1" class="indexterm"></a>
     <code class="function">tsvector_update_trigger</code> ( )
     → <code class="returnvalue">trigger</code>
    </p>
    <p>
     Met à jour automatiquement une colonne <code class="type">tsvector</code> à partir
     de la ou les colonnes documents associées. La configuration de
     recherche plein texte à utiliser est indiquée par son nom comme
     argument du trigger. Voir <a class="xref" href="textsearch-features.html#TEXTSEARCH-UPDATE-TRIGGERS" title="12.4.3. Triggers pour les mises à jour automatiques">Section 12.4.3</a>
     pour les détails.
    </p>
    <p>
     <code class="literal">CREATE TRIGGER ... tsvector_update_trigger(tsvcol, 'pg_catalog.swedish', title, body)</code>
    </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
     <a id="id-1.5.8.34.4.2.2.3.1.1.1" class="indexterm"></a>
     <code class="function">tsvector_update_trigger_column</code> ( )
     → <code class="returnvalue">trigger</code>
    </p>
    <p>
     Met à jour automatiquement une colonne <code class="type">tsvector</code> à partir
     d'une ou plusieurs colonnes textes associées. La configuration de
     recherche plein texte à utiliser est prise à partir d'une colonne de
     type <code class="type">regconfig</code> dans la table. Voir <a class="xref" href="textsearch-features.html#TEXTSEARCH-UPDATE-TRIGGERS" title="12.4.3. Triggers pour les mises à jour automatiques">Section 12.4.3</a> pour les détails.
    </p>
    <p>
     <code class="literal">CREATE TRIGGER ... tsvector_update_trigger_column(tsvcol, tsconfigcol, title, body)</code>
    </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
La fonction <code class="function">suppress_redundant_updates_trigger</code>, quand
appliqué sur un trigger <code class="literal">BEFORE UPDATE</code> niveau ligne,
empêchera toute mise à jour qui ne change pas réellement les données dans
la ligne. Ceci surcharge le comportement habituel qui est de toujours
réaliser une mise à jour physique de la ligne, que les données changent ou
pas. (Ce comportement habituel rend les mises à jour plus rapides vu qu'il
n'est pas besoin de vérifier, et est aussi plus utile dans certains cas.)
</p><p>
Idéalement, vous devriez éviter d'exécuter des mises à jour qui ne
changent pas vraiment les données de l'enregistrement. Des mises à jour
redondantes peuvent prendre un temps considérable, tout spécialement si
beaucoup d'index sont à mettre à jour, et l'espace des lignes mortes sera
à nettoyer plus tard. Cependant, détecter ce genre de cas dans le code
client n'est pas toujours simple, voire possible, et écrire des
expressions pour les détecter peut être source d'erreurs. Une alternative
revient à utiliser
<code class="function">suppress_redundant_updates_trigger</code>, qui ignorera les
mises à jour qui ne modifient pas les données. Vous devez faire attention
en l'utilisant. Le trigger prend un peu de temps pour chaque
enregistrement, donc si la majorité des enregistrements affectés par les
mises à jour fait un changement, l'utilisation de ce trigger rendra les
mises à jour plus lentes en moyenne.
</p><p>
La fonction <code class="function">suppress_redundant_updates_trigger</code> peut
être ajoutée ainsi à une table :
</p><pre class="programlisting">
CREATE TRIGGER z_min_update
BEFORE UPDATE ON tablename
FOR EACH ROW EXECUTE FUNCTION suppress_redundant_updates_trigger();
</pre><p>
Dans la plupart des cas, vous avez besoin d'exécuter ce trigger à la fin
pour chaque ligne, pour qu'il n'écrase pas l'exécution d'autres triggers
qui voudraient modifier la ligne. Gardez en tête que les triggers sont
exécutés dans l'ordre alphabétique de leur nom, vous devez de ce fait
choisir un nom de trigger qui le fait arriver en dernier parmi les
triggers de cette table. (D'où le préfixe <span class="quote">« <span class="quote">z</span> »</span> dans
l'exemple.)
</p></div></div></body></html>