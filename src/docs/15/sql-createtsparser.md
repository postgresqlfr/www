---
title: "CREATE TEXT SEARCH PARSER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE TEXT SEARCH PARSER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createtsparser.html">18</a> / <a href="../17/sql-createtsparser.html">17</a> / <a href="../16/sql-createtsparser.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createtsdictionary.html" title="CREATE TEXT SEARCH DICTIONARY">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createtstemplate.html" title="CREATE TEXT SEARCH TEMPLATE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE TEXT SEARCH DICTIONARY </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE TEXT SEARCH TEMPLATE</td></tr></table></div><a id="SQL-CREATETSPARSER"></a><div class="titlepage"></div><a id="id-1.9.3.90.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE TEXT SEARCH PARSER</span>

<div class="pgContent"><p>CREATE TEXT SEARCH PARSER — définir un nouvel analyseur de recherche plein texte</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CREATE TEXT SEARCH PARSER <em class="replaceable"><code>nom</code></em> (
    START = <em class="replaceable"><code>fonction_debut</code></em> ,
    GETTOKEN = <em class="replaceable"><code>function_gettoken</code></em> ,
    END = <em class="replaceable"><code>fonction_fin</code></em> ,
    LEXTYPES = <em class="replaceable"><code>fonction_lextypes</code></em>
    [, HEADLINE = <em class="replaceable"><code>fonction_headline</code></em> ]
)
  </pre></div>

## Description { id="id-1.9.3.90.5" }

<div class="pgContent"><p>
   <code class="command">CREATE TEXT SEARCH PARSER</code> crée un nouvel analyseur de
   recherche plein texte. Un analyseur de recherche plein texte définit une
   méthode pour diviser une chaîne en plusieurs jetons et pour assigner des
   types (catégories) aux jetons. Un analyseur n'est pas particulièrement
   utile en lui-même mais doit être limité dans une configuration de recherche
   plein texte avec certains dictionnaires de recherche plein texte à utiliser
   pour la recherche.
  </p><p>
   Si un nom de schéma est précisé, alors le dictionnaire de recherche plein
   texte est créé dans le schéma indiqué. Sinon il est créé dans le schéma en
   cours.
  </p><p>
   Vous devez être un superutilisateur pour utiliser <code class="command">CREATE TEXT
    SEARCH PARSER</code>.
   (Cette restriction est faite parce que la définition d'un analyseur de
   recherche plein texte peut gêner, voire arrêter brutalement, le serveur.)
  </p><p>
   Voir <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a> pour plus d'informations.
  </p></div>

## Paramètres { id="id-1.9.3.90.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>name</code></em></span></dt><dd><p>
      Le nom d'un analyseur de recherche plein texte (pouvant être qualifié
      du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>fonction_debut</code></em></span></dt><dd><p>
      Le nom d'une fonction de démarrage pour l'analyseur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>fonction_gettoken</code></em></span></dt><dd><p>
      Le nom d'une fonction pour l'obtention du prochain jeton
      (get-next-token) pour l'analyseur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>fonction_fin</code></em></span></dt><dd><p>
      Le nom de la fonction d'arrêt de l'analyseur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>fonction_lextypes</code></em></span></dt><dd><p>
      Le nom de la fonction lextypes pour l'analyseur (une fonction qui renvoie
      de l'information sur l'ensemble de types de jeton qu'il produit).
     </p></dd><dt><span class="term"><em class="replaceable"><code>fonction_headline</code></em></span></dt><dd><p>
      Le nom de la fonction headline pour l'analyseur (une fonction qui résume
      un ensemble de jetons).
     </p></dd></dl></div><p>
   Les noms des fonctions peuvent se voir qualifier du nom du schéma si
   nécessaire. Le type des arguments n'est pas indiqué car la liste d'argument
   pour chaque type de fonction est prédéterminé. Toutes les fonctions sont
   obligatoires sauf headline.
  </p><p>
   Les options peuvent apparaître dans n'importe quel ordre, pas seulement celui
   indiqué ci-dessus.
  </p></div>

## Compatibilité { id="id-1.9.3.90.7" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">CREATE TEXT SEARCH PARSER</code>
   dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.90.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altertsparser.html" title="ALTER TEXT SEARCH PARSER"><span class="refentrytitle">ALTER TEXT SEARCH PARSER</span></a>, <a class="xref" href="sql-droptsparser.html" title="DROP TEXT SEARCH PARSER"><span class="refentrytitle">DROP TEXT SEARCH PARSER</span></a></span></div>
