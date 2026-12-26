<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE TEXT SEARCH TEMPLATE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createtsparser.html" title="CREATE TEXT SEARCH PARSER" /><link rel="next" href="sql-createtransform.html" title="CREATE TRANSFORM" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE TEXT SEARCH TEMPLATE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createtsparser.html" title="CREATE TEXT SEARCH PARSER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createtransform.html" title="CREATE TRANSFORM">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE TEXT SEARCH PARSER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE TRANSFORM</td></tr></table></div><div class="refentry" id="SQL-CREATETSTEMPLATE"><div class="titlepage"></div><a id="id-1.9.3.91.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE TEXT SEARCH TEMPLATE</span></h2><p>CREATE TEXT SEARCH TEMPLATE — définir un nouveau modèle de recherche plein texte</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
CREATE TEXT SEARCH TEMPLATE <em class="replaceable"><code>nom</code></em> (
    [ INIT = <em class="replaceable"><code>fonction_init</code></em> , ]
    LEXIZE = <em class="replaceable"><code>fonction_lexize</code></em>
)
  </pre></div><div class="refsect1" id="id-1.9.3.91.5"><h2>Description</h2><p>
   <code class="command">CREATE TEXT SEARCH TEMPLATE</code> crée un nouveau modèle de
   recherche plein texte. Les modèles de recherche plein texte définissent
   les fonctions qui implémentent les dictionnaires de recherche plein texte.
   Un modèle n'est pas utile en lui-même mais doit être instancié par un
   dictionnaire pour être utilisé. Le dictionnaire spécifie typiquement les
   paramètres à donner aux fonctions modèle.
  </p><p>
   Si un nom de schéma est précisé, alors le modèle de recherche plein texte
   est créé dans le schéma indiqué. Sinon il est créé dans le schéma en cours.
  </p><p>
   Vous devez être un superutilisateur pour utiliser <code class="command">CREATE TEXT SEARCH
    TEMPLATE</code>. Cette restriction est faite parce que la définition
   d'un modèle de recherche plein texte peut gêner, voire arrêter brutalement
   le serveur. La raison de la séparation des modèles et des dictionnaires est
   qu'un modèle encapsule les aspects <span class="quote">« <span class="quote">non sûrs</span> »</span> de la définition
   d'un dictionnaire. Les paramètres qui peuvent être définis lors de la mise
   en place d'un dictionnaire sont suffisamment sûrs pour être utilisé par des
   utilisateurs sans droits. Du coup, la création d'un dictionnaire ne demande
   pas de droits particuliers.
  </p><p>
   Voir <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a> pour plus d'informations.
  </p></div><div class="refsect1" id="id-1.9.3.91.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du modèle de recherche plein texte (pouvant être qualifié
      du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>fonction_init</code></em></span></dt><dd><p>
      Le nom de la fonction d'initialisation du modèle.
     </p></dd><dt><span class="term"><em class="replaceable"><code>fonction_lexize</code></em></span></dt><dd><p>
      Le nom de la fonction lexize du modèle.
     </p></dd></dl></div><p>
   Les noms des fonctions peuvent se voir qualifier du nom du schéma si
   nécessaire. Le type des arguments n'est pas indiqué car la liste d'argument
   pour chaque type de fonction est prédéterminé. La fonction lexize est
   obligatoire mais la fonction init est optionnelle.
  </p><p>
   Les arguments peuvent apparaître dans n'importe quel ordre, pas seulement
   dans celui indiqué ci-dessus.
  </p></div><div class="refsect1" id="id-1.9.3.91.7"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">CREATE TEXT SEARCH TEMPLATE</code>
   dans le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.91.8"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-altertstemplate.html" title="ALTER TEXT SEARCH TEMPLATE"><span class="refentrytitle">ALTER TEXT SEARCH TEMPLATE</span></a>, <a class="xref" href="sql-droptstemplate.html" title="DROP TEXT SEARCH TEMPLATE"><span class="refentrytitle">DROP TEXT SEARCH TEMPLATE</span></a></span></div></div></div></body></html>