<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE TEXT SEARCH DICTIONARY</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createtsconfig.html" title="CREATE TEXT SEARCH CONFIGURATION" /><link rel="next" href="sql-createtsparser.html" title="CREATE TEXT SEARCH PARSER" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE TEXT SEARCH DICTIONARY</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createtsconfig.html" title="CREATE TEXT SEARCH CONFIGURATION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createtsparser.html" title="CREATE TEXT SEARCH PARSER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE TEXT SEARCH CONFIGURATION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE TEXT SEARCH PARSER</td></tr></table></div><div class="refentry" id="SQL-CREATETSDICTIONARY"><div class="titlepage"></div><a id="id-1.9.3.89.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE TEXT SEARCH DICTIONARY</span></h2><p>CREATE TEXT SEARCH DICTIONARY — définir un dictionnaire de recherche plein texte</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
CREATE TEXT SEARCH DICTIONARY <em class="replaceable"><code>nom</code></em> (
    TEMPLATE = <em class="replaceable"><code>modele</code></em>
    [, <em class="replaceable"><code>option</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ]]
)
  </pre></div><div class="refsect1" id="id-1.9.3.89.5"><h2>Description</h2><p>
   <code class="command">CREATE TEXT SEARCH DICTIONARY</code> crée un nouveau dictionnaire
   de recherche plein texte. Un dictionnaire de recherche plein texte indique
   une façon de distinguer les mots intéressants à rechercher des mots
   inintéressants. Un dictionnaire dépend d'un modèle de recherche plein texte
   qui spécifie les fonctions qui font réellement le travail. Typiquement, le
   dictionnaire fournit quelques options qui contrôlent le comportement détaillé
   des fonctions du modèle.
  </p><p>
   Si un nom de schéma est précisé, alors le dictionnaire de recherche plein
   texte est créé dans le schéma indiqué. Sinon il est créé dans le schéma en
   cours.
  </p><p>
   L'utilisateur qui définit un dictionnaire de recherche plein texte en
   devient son propriétaire.
  </p><p>
   Voir <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a> pour plus d'informations.
  </p></div><div class="refsect1" id="id-1.9.3.89.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du dictionnaire de recherche plein texte (pouvant être qualifié
      du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>modele</code></em></span></dt><dd><p>
      Le nom du modèle de recherche plein texte qui définira le comportement
      basique de ce dictionnaire.
     </p></dd><dt><span class="term"><em class="replaceable"><code>option</code></em></span></dt><dd><p>
      Le nom d'une option, spécifique au modèle, à configurer pour ce
      dictionnaire.
     </p></dd><dt><span class="term"><em class="replaceable"><code>valeur</code></em></span></dt><dd><p>
      La valeur à utiliser pour une option spécifique au modèle. Si la valeur
      n'est pas un simple identifiant ou un nombre, elle doit être entre
      guillemets simples (mais vous pouvez toujours le faire si vous le
      souhaitez).
     </p></dd></dl></div><p>
   Les options peuvent apparaître dans n'importe quel ordre.
  </p></div><div class="refsect1" id="id-1.9.3.89.7"><h2>Exemples</h2><p>
   La commande exemple suivante crée un dictionnaire basé sur Snowball avec une
   liste spécifique de mots d'arrêt.
  </p><pre class="programlisting">
CREATE TEXT SEARCH DICTIONARY mon_dico_russe (
    template = snowball,
    language = russian,
    stopwords = myrussian
);
  </pre></div><div class="refsect1" id="id-1.9.3.89.8"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instructions <code class="command">CREATE TEXT SEARCH DICTIONARY</code>
   dans le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.89.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-altertsdictionary.html" title="ALTER TEXT SEARCH DICTIONARY"><span class="refentrytitle">ALTER TEXT SEARCH DICTIONARY</span></a>, <a class="xref" href="sql-droptsdictionary.html" title="DROP TEXT SEARCH DICTIONARY"><span class="refentrytitle">DROP TEXT SEARCH DICTIONARY</span></a></span></div></div></div></body></html>