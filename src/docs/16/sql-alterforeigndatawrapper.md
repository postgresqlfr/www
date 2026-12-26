<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER FOREIGN DATA WRAPPER</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-alterextension.html" title="ALTER EXTENSION" /><link rel="next" href="sql-alterforeigntable.html" title="ALTER FOREIGN TABLE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER FOREIGN DATA WRAPPER</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterextension.html" title="ALTER EXTENSION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterforeigntable.html" title="ALTER FOREIGN TABLE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER EXTENSION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER FOREIGN TABLE</td></tr></table></div><div class="refentry" id="SQL-ALTERFOREIGNDATAWRAPPER"><div class="titlepage"></div><a id="id-1.9.3.12.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER FOREIGN DATA WRAPPER</span></h2><p>ALTER FOREIGN DATA WRAPPER — modifier la définition d'un wrapper de données distantes</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
ALTER FOREIGN DATA WRAPPER <em class="replaceable"><code>nom</code></em>
    [ HANDLER <em class="replaceable"><code>fonction_handler</code></em> | NO HANDLER ]
    [ VALIDATOR <em class="replaceable"><code>fonction_validation</code></em> | NO VALIDATOR ]
    [ OPTIONS ( [ ADD | SET | DROP ] <em class="replaceable"><code>option</code></em> ['<em class="replaceable"><code>valeur</code></em>'] [, ... ]) ]
ALTER FOREIGN DATA WRAPPER <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER FOREIGN DATA WRAPPER <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.12.5"><h2>Description</h2><p>
   <code class="command">ALTER FOREIGN DATA WRAPPER</code> modifie la définition d'un
   wrapper de données distantes. La première forme de la commande modifie les
   fonctions de support ou les options génériques du wrapper de données
   distantes (au moins une clause est nécessaire). La seconde forme modifie le
   propriétaire du wrapper de données distantes.
  </p><p>
   Seuls les superutilisateurs peuvent modifier les wrappers de données
   distantes. De plus, seuls les superutilisateurs peuvent être propriétaires
   de wrappers de données distantes.
  </p></div><div class="refsect1" id="id-1.9.3.12.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'un wrapper de données distantes existant.
     </p></dd><dt><span class="term"><code class="literal">HANDLER <em class="replaceable"><code>fonction_handler</code></em></code></span></dt><dd><p>
      Spécifie une nouvelle fonction de gestion pour le wrapper de données
      distantes.
     </p></dd><dt><span class="term"><code class="literal">NO HANDLER</code></span></dt><dd><p>
      Cette clause est utilisée pour spécifier que le wrapper de données
      distantes ne doit plus avoir de fonction de gestion.
     </p><p>
      Notez que les tables distantes qui utilisent un wrapper de données
      distantes, sans fonction de gestion, ne peuvent pas être utilisées.
     </p></dd><dt><span class="term"><code class="literal">VALIDATOR <em class="replaceable"><code>fonction_validation</code></em></code></span></dt><dd><p>
      Indique une fonction de validation pour le wrapper de données distantes.
     </p><p>
      Notez qu'il est possible que des options pré-existantes du wrapper de
      données distantes, ou de ses serveurs, correspondances d'utilisateurs ou
      tables distantes, soient invalides d'après le nouveau validateur.
      <span class="productname">PostgreSQL</span> ne vérifie pas ça. C'est à
      l'utilisateur de s'assurer que ces options sont correctes avant d'utiliser
      le wrapper de données distantes modifié. Néanmoins, toute option précisée
      dans cette commande <code class="command">ALTER FOREIGN DATA WRAPPER</code> sera
      vérifiée en utilisant le nouveau validateur.
     </p></dd><dt><span class="term"><code class="literal">NO VALIDATOR</code></span></dt><dd><p>
      Cette option est utilisée pour spécifier que le wrapper de données
      distantes n'aura plus de fonction de validation.
     </p></dd><dt><span class="term"><code class="literal">OPTIONS ( [ ADD | SET | DROP ] <em class="replaceable"><code>option</code></em> ['<em class="replaceable"><code>valeur</code></em>'] [, ... ] )</code></span></dt><dd><p>
      Modifie les options du wrapper de données distantes.
      <code class="literal">ADD</code>, <code class="literal">SET</code> et <code class="literal">DROP</code>
      spécifient l'action à réaliser. <code class="literal">ADD</code> est pris par défaut
      si aucune opération n'est explicitement spécifiée. Les noms des options
      doivent être uniques ; les noms et valeurs sont validés en utilisant
      la fonction de validation du wrapper de données distantes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nom du nouveau propriétaire du wrapper de données distantes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom du wrapper de données distantes.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.12.7"><h2>Exemples</h2><p>
   Modifier le wrapper de données distantes <code class="literal">dbi</code>, ajouter
   l'option <code class="literal">foo</code>, supprimer <code class="literal">bar</code> :
   </p><pre class="programlisting">
ALTER FOREIGN DATA WRAPPER dbi OPTIONS (ADD foo '1', DROP bar);
   </pre><p>
  </p><p>
   Modifier la fonction de validation du wrapper de données distantes
   <code class="literal">dbi</code> en <code class="literal">bob.myvalidator</code> :
   </p><pre class="programlisting">
ALTER FOREIGN DATA WRAPPER dbi VALIDATOR bob.myvalidator;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.12.8"><h2>Compatibilité</h2><p>
   <code class="command">ALTER FOREIGN DATA WRAPPER</code> se conforme à ISO/IEC 9075-9
   (SQL/MED). Néanmoins, les clauses <code class="literal">HANDLER</code>,
   <code class="literal">VALIDATOR</code>, <code class="literal">OWNER TO</code> et
   <code class="literal">RENAME</code> sont des extensions.
  </p></div><div class="refsect1" id="id-1.9.3.12.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER"><span class="refentrytitle">CREATE FOREIGN DATA WRAPPER</span></a>, <a class="xref" href="sql-dropforeigndatawrapper.html" title="DROP FOREIGN DATA WRAPPER"><span class="refentrytitle">DROP FOREIGN DATA WRAPPER</span></a></span></div></div></div></body></html>