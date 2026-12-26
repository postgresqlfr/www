<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE TEXT SEARCH CONFIGURATION</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createtablespace.html" title="CREATE TABLESPACE" /><link rel="next" href="sql-createtsdictionary.html" title="CREATE TEXT SEARCH DICTIONARY" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE TEXT SEARCH CONFIGURATION</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createtablespace.html" title="CREATE TABLESPACE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createtsdictionary.html" title="CREATE TEXT SEARCH DICTIONARY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE TABLESPACE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE TEXT SEARCH DICTIONARY</td></tr></table></div><div class="refentry" id="SQL-CREATETSCONFIG"><div class="titlepage"></div><a id="id-1.9.3.88.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE TEXT SEARCH CONFIGURATION</span></h2><p>CREATE TEXT SEARCH CONFIGURATION — définir une nouvelle configuration de recherche plein texte</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
CREATE TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em> (
    PARSER = <em class="replaceable"><code>nom_analyseur</code></em> |
    COPY = <em class="replaceable"><code>config_source</code></em>
)
  </pre></div><div class="refsect1" id="id-1.9.3.88.5"><h2>Description</h2><p>
   <code class="command">CREATE TEXT SEARCH CONFIGURATION</code> crée une nouvelle
   configuration de recherche plein texte. Une configuration indique l'analyseur
   qui peut diviser une chaîne en jetons, ainsi que les dictionnaires pouvant
   être utilisés pour déterminer les jetons intéressants à rechercher.
  </p><p>
   Si seul l'analyseur est indiqué, la nouvelle configuration de recherche
   plein texte n'a initialement aucune relation entre les types de jeton et
   les dictionnaires et, du coup, ignorera tous les mots. De nouveaux appels
   aux commandes <code class="command">ALTER TEXT SEARCH CONFIGURATION</code> doivent
   être utilisés pour créer les correspondances et rendre la configuration
   réellement utile. Autrement, une configuration de recherche plein texte peut
   être copiée.
  </p><p>
   Si un nom de schéma est précisé, alors le modèle de recherche plein texte
   est créé dans le schéma indiqué. Sinon il est créé dans le schéma en cours.
  </p><p>
   L'utilisateur qui définit une configuration de recherche plein texte en
   devient son propriétaire.
  </p><p>
   Voir <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a> pour plus d'informations.
  </p></div><div class="refsect1" id="id-1.9.3.88.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la configuration de recherche plein texte (pouvant être qualifié
      du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>parser_name</code></em></span></dt><dd><p>
      Le nom de l'analyseur de recherche plein texte à utiliser pour cette
      configuration.
     </p></dd><dt><span class="term"><em class="replaceable"><code>source_config</code></em></span></dt><dd><p>
      Le nom d'une configuration existante de recherche plein texte à copier.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.88.7"><h2>Notes</h2><p>
   Les options <code class="literal">PARSER</code> et <code class="literal">COPY</code> sont
   mutuellement exclusives car, quand une configuration existante est copiée,
   sa sélection de son analyseur est aussi copiée.
  </p></div><div class="refsect1" id="id-1.9.3.88.8"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">CREATE TEXT SEARCH
    CONFIGURATION</code> dans le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.88.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-altertsconfig.html" title="ALTER TEXT SEARCH CONFIGURATION"><span class="refentrytitle">ALTER TEXT SEARCH CONFIGURATION</span></a>, <a class="xref" href="sql-droptsconfig.html" title="DROP TEXT SEARCH CONFIGURATION"><span class="refentrytitle">DROP TEXT SEARCH CONFIGURATION</span></a></span></div></div></div></body></html>