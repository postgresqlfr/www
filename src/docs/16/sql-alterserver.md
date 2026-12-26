<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER SERVER</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-altersequence.html" title="ALTER SEQUENCE" /><link rel="next" href="sql-alterstatistics.html" title="ALTER STATISTICS" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER SERVER</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altersequence.html" title="ALTER SEQUENCE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterstatistics.html" title="ALTER STATISTICS">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER SEQUENCE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER STATISTICS</td></tr></table></div><div class="refentry" id="SQL-ALTERSERVER"><div class="titlepage"></div><a id="id-1.9.3.31.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER SERVER</span></h2><p>ALTER SERVER — modifier la définition d'un serveur distant</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
ALTER SERVER <em class="replaceable"><code>nom</code></em> [ VERSION '<em class="replaceable"><code>nouvelle_version</code></em>' ]
    [ OPTIONS ( [ ADD | SET | DROP ] <em class="replaceable"><code>option</code></em> ['<em class="replaceable"><code>valeur</code></em>'] [, ... ] ) ]
ALTER SERVER <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER SERVER <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.31.5"><h2>Description</h2><p>
   <code class="command">ALTER SERVER</code> modifie la définition d'un serveur distant.
   La première forme modifie la chaîne de version du serveur ou les options
   génériques du serveur (au moins une clause est nécessaire). La seconde forme
   modifie le propriétaire du serveur.
  </p><p>
   Pour modifier le serveur, vous devez être le propriétaire du serveur.  De
   plus, pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et vous devez
   avoir le
   droit <code class="literal">USAGE</code> sur le wrapper de données distantes du
   serveur. (Notez que les superutilisateurs satisfont à tous ces critères
   automatiquement.)
  </p></div><div class="refsect1" id="id-1.9.3.31.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'un serveur existant.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouvelle_version</code></em></span></dt><dd><p>
      Nouvelle version du serveur.
     </p></dd><dt><span class="term"><code class="literal">OPTIONS ( [ ADD | SET | DROP ] <em class="replaceable"><code>option</code></em> ['<em class="replaceable"><code>valeur</code></em>'] [, ... ] )</code></span></dt><dd><p>
      Modifie des options pour le serveur. <code class="literal">ADD</code>,
      <code class="literal">SET</code> et <code class="literal">DROP</code> spécifient les actions à
      exécuter. Si aucune opération n'est spécifiée explicitement, l'action est
      <code class="literal">ADD</code>. Les noms d'options doivent être uniques ; les
      noms et valeurs sont aussi validés en utilisant la bibliothèque de wrapper
      de données distantes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nom du nouveau propriétaire du serveur distant.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom du serveur distant.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.31.7"><h2>Exemples</h2><p>
   Modifier le serveur <code class="literal">foo</code> et lui ajouter des options de
   connexion :
   </p><pre class="programlisting">
ALTER SERVER foo OPTIONS (host 'foo', dbname 'dbfoo');
   </pre><p>
  </p><p>
   Modifier le serveur <code class="literal">foo</code>, modifier sa version, modifier son
   option <code class="literal">host</code> :
   </p><pre class="programlisting">
ALTER SERVER foo VERSION '8.4' OPTIONS (SET host 'baz');
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.31.8"><h2>Compatibilité</h2><p>
   <code class="command">ALTER SERVER</code> est conforme à ISO/IEC 9075-9 (SQL/MED). Les
   clauses <code class="literal">OWNER TO</code> et <code class="literal">RENAME TO</code> sont des
   extensions PostgreSQL.
  </p></div><div class="refsect1" id="id-1.9.3.31.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createserver.html" title="CREATE SERVER"><span class="refentrytitle">CREATE SERVER</span></a>, <a class="xref" href="sql-dropserver.html" title="DROP SERVER"><span class="refentrytitle">DROP SERVER</span></a></span></div></div></div></body></html>