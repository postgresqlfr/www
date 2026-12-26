<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER VIEW</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-alterusermapping.html" title="ALTER USER MAPPING" /><link rel="next" href="sql-analyze.html" title="ANALYZE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER VIEW</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterusermapping.html" title="ALTER USER MAPPING">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-analyze.html" title="ANALYZE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER USER MAPPING </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ANALYZE</td></tr></table></div><div class="refentry" id="SQL-ALTERVIEW"><div class="titlepage"></div><a id="id-1.9.3.45.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER VIEW</span></h2><p>ALTER VIEW — modifier la définition d'une vue</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET DEFAULT <em class="replaceable"><code>expression</code></em>
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> DROP DEFAULT
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>name</code></em> RENAME [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> TO <em class="replaceable"><code>nouveau_nom_colonne</code></em>
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> SET ( <em class="replaceable"><code>nom_option</code></em> [= <em class="replaceable"><code>valeur_option</code></em>] [, ... ] )
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> RESET ( <em class="replaceable"><code>nom_option</code></em> [, ... ] )</pre></div><div class="refsect1" id="id-1.9.3.45.5"><h2>Description</h2><p>
   <code class="command">ALTER VIEW</code> modifie différentes propriétés d'une vue. Si
   vous voulez modifier la requête définissant la vue, utilisez <code class="command">CREATE
   OR REPLACE VIEW</code>.)
  </p><p>
   Vous devez être le propriétaire de la vue pour utiliser <code class="command">ALTER
   VIEW</code>. Pour modifier le schéma d'une vue, vous devez aussi avoir le
   droit <code class="literal">CREATE</code> sur le nouveau schéma. Pour modifier le
   propriétaire, vous devez être capable d'utiliser <code class="literal">SET ROLE</code>
   vers le nouveau rôle propriétaire,
   et ce rôle doit avoir le droit <code class="literal">CREATE</code>
   sur le schéma de la vue. Ces restrictions permettent de s'assurer que le
   changement de propriétaire ne fera pas plus que ce que vous pourriez faire en
   supprimant et en recréant la vue. Néanmoins, un superutilisateur peut
   changer le propriétaire de n'importe quelle vue.
  </p></div><div class="refsect1" id="id-1.9.3.45.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la vue (pouvant être qualifié du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Nom de la colonne existante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom_colonne</code></em></span></dt><dd><p>
      NOuveau nom de la colonne existante.
     </p></dd><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne renvoie par d'erreur si la vue n'existe pas. Seul un message
      d'avertissement est renvoyé dans ce cas.
     </p></dd><dt><span class="term"><code class="literal">SET</code>/<code class="literal">DROP DEFAULT</code></span></dt><dd><p>
      Ces formes ajoutent ou suppriment la valeur par défaut pour une colonne.
      La valeur par défaut d'une colonne de la vue est substituée dans toute
      commande <code class="command">INSERT</code> ou <code class="command">UPDATE</code> dont la
      vue est la cible, avant d'appliquer les règles et triggers de la vue. Le
      comportement par défaut de la vue prendra précédence sur toute valeur par
      défaut à partir des relations sous-jacentes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Nom utilisateur du nouveau propriétaire de la vue.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Nouveau nom de la vue.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Nouveau schéma de la vue.
     </p></dd><dt><span class="term"><code class="literal">SET ( <em class="replaceable"><code>nom_option</code></em> [= <em class="replaceable"><code>valeur_option</code></em>] [, ... ] )</code><br /></span><span class="term"><code class="literal">RESET ( <em class="replaceable"><code>nom_option</code></em> [, ... ] )</code></span></dt><dd><p>
      Configure ou annule la configuration d'une option d'une vue. Les options
      actuellement supportées sont :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">check_option</code> (<code class="type">enum</code>)</span></dt><dd><p>
          Modifie l'option de vérification d'une valeur. Les valeurs autorisées
          sont <code class="literal">local</code> et <code class="literal">cascaded</code>.
         </p></dd><dt><span class="term"><code class="literal">security_barrier</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Modifie la propriété security_barrier de la vue. Il s'agit d'une
          valeur booléenne, <code class="literal">true</code> ou <code class="literal">false</code>.
         </p></dd><dt><span class="term"><code class="literal">security_invoker</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Modifie la propriété security-invoker de la vue. Il s'agit d'une
          valeur booléenne, <code class="literal">true</code> ou <code class="literal">false</code>.
         </p></dd></dl></div><p>
      </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.45.7"><h2>Notes</h2><p>
   Pour des raisons historiques, <code class="command">ALTER TABLE</code> peut aussi être
   utilisé avec des vues ; mais seules les variantes de <code class="command">ALTER
   TABLE</code> qui sont acceptées avec les vues sont équivalentes à celles
   affichées ci-dessus.
  </p></div><div class="refsect1" id="id-1.9.3.45.8"><h2>Exemples</h2><p>
   Pour renommer la vue <code class="literal">foo</code> en <code class="literal">bar</code> :
</p><pre class="programlisting">
ALTER VIEW foo RENAME TO bar;
  </pre><p>
 </p><p>
  Pour attacher une valeur par défaut à une colonne dans une vue
  modifiable :
  </p><pre class="programlisting">
CREATE TABLE table_base (id int, ts timestamptz);
CREATE VIEW une_view AS SELECT * FROM table_base;
ALTER VIEW une_view ALTER COLUMN ts SET DEFAULT now();
INSERT INTO table_base(id) VALUES(1);  -- ts recevra une valeur NULL
INSERT INTO une_view(id) VALUES(2);  -- ts recevra l'heure courante
  </pre><p>
 </p></div><div class="refsect1" id="id-1.9.3.45.9"><h2>Compatibilité</h2><p>
  <code class="command">ALTER VIEW</code> est une extensions
  <span class="productname">PostgreSQL</span> du standard SQL.
 </p></div><div class="refsect1" id="id-1.9.3.45.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createview.html" title="CREATE VIEW"><span class="refentrytitle">CREATE VIEW</span></a>, <a class="xref" href="sql-dropview.html" title="DROP VIEW"><span class="refentrytitle">DROP VIEW</span></a></span></div></div></div></body></html>