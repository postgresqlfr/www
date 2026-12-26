<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.48. unaccent -- un dictionnaire de recherche plein texte qui supprime les accents</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tsm-system-time.html" title="F.47. tsm_system_time -- méthode d'échantillonnage SYSTEM_TIME pour TABLESAMPLE" /><link rel="next" href="uuid-ossp.html" title="F.49. uuid-ossp -- un générateur d'UUID" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">unaccent  --  un dictionnaire de recherche plein texte qui supprime
  les accents</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tsm-system-time.html" title="F.47. tsm_system_time  -- &#10;  méthode d'échantillonnage SYSTEM_TIME pour&#10;  TABLESAMPLE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="uuid-ossp.html" title="F.49. uuid-ossp  --  un générateur d'UUID">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.47. tsm_system_time  -- 
  méthode d'échantillonnage <code class="literal">SYSTEM_TIME</code> pour
  <code class="literal">TABLESAMPLE</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.49. uuid-ossp  --  un générateur d'UUID</td></tr></table></div><div class="sect1" id="UNACCENT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.48. unaccent  --  un dictionnaire de recherche plein texte qui supprime
  les accents <a href="#UNACCENT" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="unaccent.html#UNACCENT-CONFIGURATION">F.48.1. Configuration</a></span></dt><dt><span class="sect2"><a href="unaccent.html#UNACCENT-USAGE">F.48.2. Utilisation</a></span></dt><dt><span class="sect2"><a href="unaccent.html#UNACCENT-FUNCTIONS">F.48.3. Fonctions</a></span></dt></dl></div><a id="id-1.11.7.59.2" class="indexterm"></a><p>
  <code class="filename">unaccent</code> est un dictionnaire de recherche plein texte
  qui supprime les
  accents d'un lexème. C'est un dictionnaire de filtre, ce qui signifie que sa
  sortie est passée au prochain dictionnaire (s'il y en a un), contrairement
  au comportement normal des dictionnaires. Cela permet le traitement des
  accents pour la recherche plein texte.
 </p><p>
  L'implémentation actuelle d'<code class="filename">unaccent</code> ne peut pas être
  utilisée comme un dictionnaire de normalisation pour un dictionnaire
  <code class="filename">thesaurus</code>.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut
  <code class="literal">CREATE</code> sur la base de données courante.
 </p><div class="sect2" id="UNACCENT-CONFIGURATION"><div class="titlepage"><div><div><h3 class="title">F.48.1. Configuration <a href="#UNACCENT-CONFIGURATION" class="id_link">#</a></h3></div></div></div><p>
   Le dictionnaire <code class="literal">unaccent</code> accepte les options
   suivantes :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     <code class="literal">RULES</code> est le nom de base du fichier contenant la liste
     des règles de traduction. Ce fichier doit être stocké dans le répertoire
     <code class="filename">$SHAREDIR/tsearch_data/</code> (<code class="literal">$SHAREDIR</code>
     étant le répertoire des données partagées de
     <span class="productname">PostgreSQL</span>). Son nom doit se terminer avec
     l'extension <code class="literal">.rules</code> (qui ne doit pas être inclus dans
     le paramètre <code class="literal">RULES</code>).
    </p></li></ul></div><p>
   Le fichier des règles a le format suivant :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Chaque ligne représente une règle de traduction, consistant en un
     caractère avec accent, suivi d'un caractère sans accent. Le premier est
     traduit avec le second. Par exemple :
     </p><pre class="programlisting">À        A
Á        A
Â         A
Ã        A
Ä          A
Å         A
Æ         AE</pre><p>
     Les deux caractères doivent être séparés par des espaces blancs, et tout
     espace blanc au début et à la fin d'une ligne est ignoré.
    </p></li><li class="listitem"><p>
     Sinon, si seulement un caractère est donné sur une ligne, les occurrences
     de ce caractère sont supprimées. Ceci est utile dans les langues où les
     accents sont représentés par des caractères séparés.
    </p></li><li class="listitem"><p>
     Actuellement, chaque caractère peut être une chaîne ne contenant pas
     d'espace blanc, pour que les dictionnaires <code class="filename">unaccent</code>
     puissent être utilisés pour d'autres types de substitutions de sous-
     chaînes au delà des suppressions de signes diacritiques.
    </p></li><li class="listitem"><p>
     Comme avec d'autres fichiers de configuration de la recherche plein texte
     avec <span class="productname">PostgreSQL</span>, le fichier de règles doit
     être stocké dans l'encodage UTF-8. Les données sont automatiquement
     traduites dans l'encodage courant de la base de données lors du
     chargement. Toute ligne contenant des caractères non traduisibles est
     ignorée silencieusement, de façon à ce que les fichiers de règles
     puissent contenir des règles qui ne sont pas applicables dans l'encodage
     courant.
    </p></li></ul></div><p>
   Un exemple plus complet, qui est directement utile pour les langages
   européens, se trouve dans <code class="filename">unaccent.rules</code>, qui est
   installé dans le répertoire <code class="filename">$SHAREDIR/tsearch_data/</code>
   une fois le module <code class="filename">unaccent</code> installé. Ce fichier
   de règles traduit les caractères avec accent vers le même caractère
   sans accent. Il étend aussi les ligatures en une série équivalente de
   caractères simples (par exemple, Æ devient AE).
  </p></div><div class="sect2" id="UNACCENT-USAGE"><div class="titlepage"><div><div><h3 class="title">F.48.2. Utilisation <a href="#UNACCENT-USAGE" class="id_link">#</a></h3></div></div></div><p>
   Installer l'extension <code class="literal">unaccent</code> crée
   un modèle de recherche de texte appelé <code class="literal">unaccent</code> et un
   dictionnaire basé sur ce modèle, appelé lui-aussi
   <code class="literal">unaccent</code>. Le dictionnaire <code class="literal">unaccent</code> a
   le paramètre par défaut <code class="literal">RULES='unaccent'</code>, qui le rend
   directement utilisable avec le fichier standard
   <code class="filename">unaccent.rules</code>. Si vous le souhaitez, vous pouvez
   modifier le paramètre. Par exemple :

</p><pre class="programlisting">
ma_base=# ALTER TEXT SEARCH DICTIONARY unaccent (RULES='mes_regles');
     </pre><p>

     Vous pouvez aussi créer de nouveaux dictionnaires basés sur le modèle.
    </p><p>
     Pour tester le dictionnaire, vous pouvez essayer la requête suivante :

     </p><pre class="programlisting">
ma_base=# select ts_lexize('unaccent','Hôtel');
 ts_lexize
-----------
 {Hotel}
(1 row)
     </pre><p>
    </p><p>
     Voici un exemple montrant comment installer le dictionnaire
     <code class="filename">unaccent</code> dans une configuration de recherche plein
     texte :
     </p><pre class="programlisting">
ma_base=# CREATE TEXT SEARCH CONFIGURATION fr ( COPY = french );
ma_base=# ALTER TEXT SEARCH CONFIGURATION fr
        ALTER MAPPING FOR hword, hword_part, word
        WITH unaccent, french_stem;
ma_base=# select to_tsvector('fr','Hôtels de la Mer');
    to_tsvector
-------------------
 'hotel':1 'mer':4
(1 row)

ma_base=# select to_tsvector('fr','Hôtel de la Mer') @@ to_tsquery('fr','Hotels');
 ?column?
----------
 t
(1 row)
ma_base=# select ts_headline('fr','Hôtel de la Mer',to_tsquery('fr','Hotels'));
      ts_headline
------------------------
  &lt;b&gt;Hôtel&lt;/b&gt;de la Mer
(1 row)

     </pre><p>
    </p></div><div class="sect2" id="UNACCENT-FUNCTIONS"><div class="titlepage"><div><div><h3 class="title">F.48.3. Fonctions <a href="#UNACCENT-FUNCTIONS" class="id_link">#</a></h3></div></div></div><p>
     La fonction <code class="function">unaccent()</code> supprime les accents d'une
     chaîne de caractères donnée. Elle utilise un dictionnaire de type
     <code class="filename">unaccent</code> mais elle peut être utilisé en dehors du
     contexte normal de la recherche plein texte.
    </p><a id="id-1.11.7.59.8.3" class="indexterm"></a><pre class="synopsis">
unaccent([<span class="optional"><em class="replaceable"><code>dictionary</code></em> <code class="type">regdictionary</code>, </span>] <em class="replaceable"><code>string</code></em> <code class="type">text</code>) returns <code class="type">text</code>
    </pre><p>
     Si l'argument <em class="replaceable"><code>dictionary</code></em> est
     omis, le dictionnaire de recherche plein texte nommé
     <code class="literal">unaccent</code> et apparaissant dans le même schéma que la
     fonction <code class="function">unaccent()</code> elle-même est utilisé
    </p><p>
     </p><pre class="programlisting">
SELECT unaccent('unaccent','Hôtel');
SELECT unaccent('Hôtel');
     </pre><p>
    </p></div></div></div></body></html>