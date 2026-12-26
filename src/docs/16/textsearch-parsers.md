<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>12.5. Analyseurs</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="textsearch-features.html" title="12.4. Fonctionnalités supplémentaires" /><link rel="next" href="textsearch-dictionaries.html" title="12.6. Dictionnaires" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="textsearch.html">Recherche plein texte</a></span> » <span class="breadcrumb-node">Analyseurs</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="textsearch-features.html" title="12.4. Fonctionnalités supplémentaires">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="textsearch-dictionaries.html" title="12.6. Dictionnaires">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">12.4. Fonctionnalités supplémentaires </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 12.6. Dictionnaires</td></tr></table></div><div class="sect1" id="TEXTSEARCH-PARSERS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">12.5. Analyseurs <a href="#TEXTSEARCH-PARSERS" class="id_link">#</a></h2></div></div></div><p>
   Les analyseurs de recherche plein texte sont responsables du découpage d'un
   document brut en <em class="firstterm">jetons</em> et d'identifier le type des
   jetons. L'ensemble des types possibles est défini par l'analyseur lui-même.
   Notez qu'un analyseur ne modifie pas le texte  --  il identifie les
   limites plausibles des mots. Comme son domaine est limité, il est moins
   important de pouvoir construire des analyseurs personnalisés pour une
   application. Actuellement, <span class="productname">PostgreSQL</span> fournit
   un seul analyseur interne qui s'est révélé utile pour un ensemble varié
   d'applications.
  </p><p>
   L'analyseur interne est nommé <code class="literal">pg_catalog.default</code>.
   Il reconnaît 23 types de jeton, dont la liste est disponible dans
   <a class="xref" href="textsearch-parsers.html#TEXTSEARCH-DEFAULT-PARSER" title="Tableau 12.1. Types de jeton de l'analyseur par défaut">Tableau 12.1</a>.
  </p><div class="table" id="TEXTSEARCH-DEFAULT-PARSER"><p class="title"><strong>Tableau 12.1. Types de jeton de l'analyseur par défaut</strong></p><div class="table-contents"><table class="table" summary="Types de jeton de l'analyseur par défaut" border="1"><colgroup><col class="col1" /><col class="col2" /><col class="col3" /></colgroup><thead><tr><th>Alias</th><th>Description</th><th>Exemple</th></tr></thead><tbody><tr><td><code class="literal">asciiword</code></td><td>Mot, toute lettre ASCII</td><td><code class="literal">elephant</code></td></tr><tr><td><code class="literal">word</code></td><td>Mot, toute lettre</td><td><code class="literal">mañana</code></td></tr><tr><td><code class="literal">numword</code></td><td>Mot, lettres et chiffres</td><td><code class="literal">beta1</code></td></tr><tr><td><code class="literal">asciihword</code></td><td>Mot composé, en ASCII</td><td><code class="literal">up-to-date</code></td></tr><tr><td><code class="literal">hword</code></td><td>Mot composé, toutes les lettres</td><td><code class="literal">lógico-matemática</code></td></tr><tr><td><code class="literal">numhword</code></td><td>Mot composé, lettre et chiffre</td><td><code class="literal">postgresql-beta1</code></td></tr><tr><td><code class="literal">hword_asciipart</code></td><td>Partie d'un mot composé, en ASCII</td><td><code class="literal">postgresql</code> dans le contexte <code class="literal">postgresql-beta1</code></td></tr><tr><td><code class="literal">hword_part</code></td><td>Partie d'un mot composé, toutes les lettres</td><td><code class="literal">lógico</code> ou <code class="literal">matemática</code>
       dans le contexte <code class="literal">lógico-matemática</code></td></tr><tr><td><code class="literal">hword_numpart</code></td><td>Partie d'un mot composé, lettres et chiffres</td><td><code class="literal">beta1</code> dans le contexte
       <code class="literal">postgresql-beta1</code></td></tr><tr><td><code class="literal">email</code></td><td>Adresse email</td><td><code class="literal">foo@example.com</code></td></tr><tr><td><code class="literal">protocol</code></td><td>En-tête de protocole</td><td><code class="literal">http://</code></td></tr><tr><td><code class="literal">url</code></td><td>URL</td><td><code class="literal">example.com/stuff/index.html</code></td></tr><tr><td><code class="literal">host</code></td><td>Hôte</td><td><code class="literal">example.com</code></td></tr><tr><td><code class="literal">url_path</code></td><td>Chemin URL</td><td><code class="literal">/stuff/index.html</code>, dans le contexte d'une URL</td></tr><tr><td><code class="literal">file</code></td><td>Fichier ou chemin</td><td><code class="literal">/usr/local/foo.txt</code>, en dehors du contexte d'une URL</td></tr><tr><td><code class="literal">sfloat</code></td><td>Notation scientifique</td><td><code class="literal">-1.234e56</code></td></tr><tr><td><code class="literal">float</code></td><td>Notation décimale</td><td><code class="literal">-1.234</code></td></tr><tr><td><code class="literal">int</code></td><td>Entier signé</td><td><code class="literal">-1234</code></td></tr><tr><td><code class="literal">uint</code></td><td>Entier non signé</td><td><code class="literal">1234</code></td></tr><tr><td><code class="literal">version</code></td><td>Numéro de version</td><td><code class="literal">8.3.0</code></td></tr><tr><td><code class="literal">tag</code></td><td>Balise XML</td><td><code class="literal">&lt;a href="dictionaries.html"&gt;</code></td></tr><tr><td><code class="literal">entity</code></td><td>Entité XML</td><td><code class="literal">&amp;amp;</code></td></tr><tr><td><code class="literal">blank</code></td><td>Symboles espaces</td><td>(tout espace blanc, ou signe de ponctuation non reconnu autrement)
      </td></tr></tbody></table></div></div><br class="table-break" /><div class="note"><h3 class="title">Note</h3><p>
    La notion de l'analyseur d'une <span class="quote">« <span class="quote">lettre</span> »</span> est déterminée par la
    configuration de la locale sur la base de données, spécifiquement par
    <code class="varname">lc_ctype</code>. Les mots contenant seulement des lettres ASCII
    basiques sont reportés comme un type de jeton séparé, car il est parfois
    utile de les distinguer. Dans la plupart des langues européennes, les types
    de jeton <code class="literal">word</code> et <code class="literal">asciiword</code> doivent
    toujours être traités de la même façon.
   </p></div><p>
   <code class="literal">email</code> ne supporte pas tous les caractères email valides
   tels qu'ils sont définis par la <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc5322" target="_top">RFC
   5322</a>. Spécifiquement, les seuls
   caractères non alphanumériques supportés sont le point, le tiret et le
   tiret bas.
  </p><p>
   <code class="literal">tag</code> ne supporte pas tous les noms de balise valides
   d'après la définition du
   <a class="ulink" href="https://www.w3.org/TR/xml/" target="_top">W3C Recommendation, XML</a>.
   Spécifiquement, les seuls noms de balise supportés sont ceux commençant
   avec une lettre ASCII, tiret bas, ou un deux-points et contenant seulement
   des lettres, des chiffres, des tirets, des tirets bas et des deux-points.
   <code class="literal">tag</code> inclut aussi les commentaires XML commençant avec
   <code class="literal">&lt;!--</code> et finissant avec <code class="literal">--&gt;</code>, et
   les déclarations XML (mais notez que ceci inclut tout ce qui commence avec
   <code class="literal">&lt;?x</code> et se finit avec <code class="literal">&gt;</code>).
  </p><p>
   Il est possible que l'analyseur produise des jetons qui coïncident à partir
   du même texte. Comme exemple, un mot composé peut être reporté à la fois
   comme un mot entier et pour chaque composante :

   </p><pre class="screen">
SELECT alias, description, token FROM ts_debug('foo-bar-beta1');
      alias      |               description                |     token
-----------------+------------------------------------------+---------------
 numhword        | Hyphenated word, letters and digits      | foo-bar-beta1
 hword_asciipart | Hyphenated word part, all ASCII          | foo
 blank           | Space symbols                            | -
 hword_asciipart | Hyphenated word part, all ASCII          | bar
 blank           | Space symbols                            | -
 hword_numpart   | Hyphenated word part, letters and digits | beta1
   </pre><p>

   Ce comportement est souhaitable, car il autorise le bon fonctionnement de la
   recherche sur le mot composé et sur les composants. Voici un autre exemple
   instructif :

   </p><pre class="screen">
SELECT alias, description, token FROM ts_debug('http://example.com/stuff/index.html');
  alias   |  description  |            token
----------+---------------+------------------------------
 protocol | Protocol head | http://
 url      | URL           | example.com/stuff/index.html
 host     | Host          | example.com
 url_path | URL path      | /stuff/index.html
   </pre><p>
  </p></div></div></body></html>