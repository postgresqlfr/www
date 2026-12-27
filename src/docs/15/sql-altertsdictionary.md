---
title: "ALTER TEXT SEARCH DICTIONARY"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER TEXT SEARCH DICTIONARY</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altertsdictionary.html">18</a> / <a href="../17/sql-altertsdictionary.html">17</a> / <a href="../16/sql-altertsdictionary.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altertsconfig.html" title="ALTER TEXT SEARCH CONFIGURATION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altertsparser.html" title="ALTER TEXT SEARCH PARSER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER TEXT SEARCH CONFIGURATION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER TEXT SEARCH PARSER</td></tr></table></div><a id="SQL-ALTERTSDICTIONARY"></a><div class="titlepage"></div><a id="id-1.9.3.38.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER TEXT SEARCH DICTIONARY</span>

<div class="pgContent"><p>ALTER TEXT SEARCH DICTIONARY — modifier la définition d'un dictionnaire de recherche plein texte</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER TEXT SEARCH DICTIONARY <em class="replaceable"><code>nom</code></em> (
    <em class="replaceable"><code>option</code></em> [ = <em class="replaceable"><code>valeur</code></em> ] [, ... ]
)
ALTER TEXT SEARCH DICTIONARY <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER TEXT SEARCH DICTIONARY <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER TEXT SEARCH DICTIONARY <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
  </pre></div>

## Description { id="id-1.9.3.38.5" }

<div class="pgContent"><p>
   <code class="command">ALTER TEXT SEARCH DICTIONARY</code> modifie la définition d'un
   dictionnaire de recherche plein texte. Vous pouvez modifier les options
   spécifiques au modèle d'un dictionnaire. Vous pouvez aussi modifier le nom du
   dictionnaire et son propriétaire.
  </p><p>
   Vous devez être superutilisateur pour utiliser <code class="command">ALTER TEXT SEARCH
   DICTIONARY</code>.
  </p></div>

## Paramètres { id="id-1.9.3.38.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du dictionnaire de recherche plein texte (pouvant être qualifié du
      schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>option</code></em></span></dt><dd><p>
      Le nom d'une option, spécifique au modèle, à configurer pour ce
      dictionnaire.
     </p></dd><dt><span class="term"><em class="replaceable"><code>valeur</code></em></span></dt><dd><p>
      La nouvelle valeur à utiliser pour une option spécifique au modèle.  Si le
      signe égal et la valeur sont omises, alors toute valeur précédente de
      cette option est supprimée du dictionnaire, permettant ainsi l'utilisation
      de la valeur par défaut.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom du dictionnaire de recherche plein texte.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_proprietaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire du dictionnaire de recherche plein texte.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma du dictionnaire de recherche plein texte.
     </p></dd></dl></div><p>
   Les options spécifiques au modèle peuvent apparaître dans n'importe quel
   ordre.
  </p></div>

## Exemples { id="id-1.9.3.38.7" }

<div class="pgContent"><p>
   La commande exemple suivante modifie la liste des mots d'arrêt par un
   dictionnaire basé sur Snowball. Les autres paramètres restent inchangés.
  </p><pre class="programlisting">
ALTER TEXT SEARCH DICTIONARY mon_dico ( StopWords = nouveaurusse );
  </pre><p>
   La commande exemple suivante modifie la langue par le hollandais et supprime
   complètement l'option des mots d'arrêt.
  </p><pre class="programlisting">
ALTER TEXT SEARCH DICTIONARY mon_dico ( language = dutch, StopWords );
  </pre><p>
   La commande exemple suivante <span class="quote">« <span class="quote">met à jour</span> »</span> la définition du
   dictionnaire sans rien modifier.

   </p><pre class="programlisting">
ALTER TEXT SEARCH DICTIONARY mon_dico ( dummy );
   </pre><p>

   (Ceci fonctionne parce que le code de suppression de l'option ne se plaint
   pas s'il n'y a pas d'options.) Cette astuce est utile lors de la modification
   des fichiers de configuration pour le dictionnaire : la commande
   <code class="command">ALTER</code> forcera les sessions existantes à relire les
   fichiers de configuration, ce qu'elles ne feraient jamais si elles les
   avaient déjà lus.
  </p></div>

## Compatibilité { id="id-1.9.3.38.8" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">ALTER TEXT SEARCH DICTIONARY</code>
   dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.38.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createtsdictionary.html" title="CREATE TEXT SEARCH DICTIONARY"><span class="refentrytitle">CREATE TEXT SEARCH DICTIONARY</span></a>, <a class="xref" href="sql-droptsdictionary.html" title="DROP TEXT SEARCH DICTIONARY"><span class="refentrytitle">DROP TEXT SEARCH DICTIONARY</span></a></span></div>
