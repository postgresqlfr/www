<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>12.7. Exemple de configuration</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="textsearch-dictionaries.html" title="12.6. Dictionnaires" /><link rel="next" href="textsearch-debugging.html" title="12.8. Tester et déboguer la recherche plein texte" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="textsearch.html">Recherche plein texte</a></span> » <span class="breadcrumb-node">Exemple de configuration</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="textsearch-dictionaries.html" title="12.6. Dictionnaires">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="textsearch-debugging.html" title="12.8. Tester et déboguer la recherche plein texte">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">12.6. Dictionnaires </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 12.8. Tester et déboguer la recherche plein texte</td></tr></table></div><div class="sect1" id="TEXTSEARCH-CONFIGURATION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">12.7. Exemple de configuration <a href="#TEXTSEARCH-CONFIGURATION" class="id_link">#</a></h2></div></div></div><p>
   Une configuration de recherche plein texte précise toutes les options
   nécessaires pour transformer un document en un <code class="type">tsvector</code> :
   le planificateur à utiliser pour diviser le texte en jetons, et les
   dictionnaires à utiliser pour transformer chaque jeton en un lexème.
   Chaque appel à <code class="function">to_tsvector</code> ou <code class="function">to_tsquery</code>
   a besoin d'une configuration de recherche plein texte pour réaliser le
   traitement. Le paramètre de configuration
   <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TEXT-SEARCH-CONFIG">default_text_search_config</a> indique le nom de la
   configuration par défaut, celle utilisée par les fonctions de recherche
   plein texte si un paramètre explicite de configuration est oublié.
   Il se configure soit dans <code class="filename">postgresql.conf</code> soit dans
   une session individuelle en utilisant la commande <code class="command">SET</code>.
  </p><p>
   Plusieurs configurations de recherche plein texte prédéfinies sont
   disponibles et vous pouvez créer des versions personnalisées facilement.
   Pour faciliter la gestion des objets de recherche plein texte, un ensemble
   de commandes <acronym class="acronym">SQL</acronym> est disponible, et il existe plusieurs
   commandes <span class="application">psql</span> affichant des informations sur
   les objets de la recherche plein texte (<a class="xref" href="textsearch-psql.html" title="12.10. Support de psql">Section 12.10</a>).
  </p><p>
   Comme exemple, nous allons créer une configuration <code class="literal">pg</code>
   en commençant à partir d'une duplication de la configuration
   <code class="literal">english</code>.

   </p><pre class="programlisting">
CREATE TEXT SEARCH CONFIGURATION public.pg ( COPY = pg_catalog.english );
   </pre><p>
  </p><p>
   Nous allons utiliser une liste de synonymes spécifique à PostgreSQL et nous
   allons la stocker dans <code class="filename">$SHAREDIR/tsearch_data/pg_dict.syn</code>.
   Le contenu du fichier ressemble à ceci :

   </p><pre class="programlisting">
postgres    pg
pgsql       pg
postgresql  pg
   </pre><p>

   Nous définissons le dictionnaire des synonymes ainsi :

   </p><pre class="programlisting">
CREATE TEXT SEARCH DICTIONARY pg_dict (
    TEMPLATE = synonym,
    SYNONYMS = pg_dict
);
   </pre><p>

   Ensuite, nous enregistrons le dictionnaire <span class="productname">Ispell</span>
   <code class="literal">english_ispell</code> qui a ses propres fichiers de
   configuration :

   </p><pre class="programlisting">
CREATE TEXT SEARCH DICTIONARY english_ispell (
    TEMPLATE = ispell,
    DictFile = english,
    AffFile = english,
    StopWords = english
);
   </pre><p>

   Maintenant, nous configurons la correspondance des mots dans la
   configuration <code class="literal">pg</code> :

   </p><pre class="programlisting">
ALTER TEXT SEARCH CONFIGURATION pg
    ALTER MAPPING FOR asciiword, asciihword, hword_asciipart,
                      word, hword, hword_part
    WITH pg_dict, english_ispell, english_stem;
   </pre><p>

   Nous choisissons de ne pas indexer certains types de jeton que la
   configuration par défaut peut gérer :

   </p><pre class="programlisting">
ALTER TEXT SEARCH CONFIGURATION pg
    DROP MAPPING FOR email, url, url_path, sfloat, float;
   </pre><p>
  </p><p>
   Maintenant, nous pouvons tester notre configuration :

   </p><pre class="programlisting">
SELECT * FROM ts_debug('public.pg', '
PostgreSQL, the highly scalable, SQL compliant, open source object-relational
database management system, is now undergoing beta testing of the next
version of our software.
');
   </pre><p>
  </p><p>
   La prochaine étape est d'initialiser la session pour utiliser la
   nouvelle configuration qui était créée dans le schéma
   <code class="literal">public</code> :

   </p><pre class="screen">
=&gt; \dF
   List of text search configurations
 Schema  | Name | Description
---------+------+-------------
 public  | pg   |

SET default_text_search_config = 'public.pg';
SET

SHOW default_text_search_config;
 default_text_search_config
----------------------------
 public.pg
   </pre><p>
  </p></div></div></body></html>