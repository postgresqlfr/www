<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER USER MAPPING</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-alteruser.html" title="ALTER USER" /><link rel="next" href="sql-alterview.html" title="ALTER VIEW" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER USER MAPPING</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alteruser.html" title="ALTER USER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterview.html" title="ALTER VIEW">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER USER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER VIEW</td></tr></table></div><div class="refentry" id="SQL-ALTERUSERMAPPING"><div class="titlepage"></div><a id="id-1.9.3.44.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER USER MAPPING</span></h2><p>ALTER USER MAPPING — change la définition d'une correspondance d'utilisateurs (user mapping)</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
ALTER USER MAPPING FOR { <em class="replaceable"><code>nom_utilisateur</code></em> | USER | CURRENT_ROLE | CURRENT_USER | SESSION_USER | PUBLIC }
    SERVER <em class="replaceable"><code>nom_serveur</code></em>
    OPTIONS ( [ ADD | SET | DROP ] <em class="replaceable"><code>option</code></em> ['<em class="replaceable"><code>valeur</code></em>'] [, ... ] )
  </pre></div><div class="refsect1" id="id-1.9.3.44.5"><h2>Description</h2><p>
   <code class="command">ALTER USER MAPPING</code> change la définition d'une
   correspondance d'utilisateur (user mapping).
  </p><p>
   Le propriétaire d'un serveur distant peut aussi altérer les correspondances
   d'utilisateurs pour ce serveur pour tout utilisateur. Par ailleurs, un
   utilisateur peut modifier une correspondance d'utilisateur pour son propre
   nom d'utilisateur s'il a reçu le droit <code class="literal">USAGE</code> sur le
   serveur distant.
  </p></div><div class="refsect1" id="id-1.9.3.44.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_utilisateur</code></em></span></dt><dd><p>
      Nom d'utilisateur de la correspondance. <code class="literal">CURRENT_ROLE</code>,
      <code class="literal">CURRENT_USER</code> et <code class="literal">USER</code> correspondent
      au nom de l'utilisateur courant. <code class="literal">PUBLIC</code> est utilisé
      pour correspondre à tous les noms d'utilisateurs présents et futurs du
      système.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_serveur</code></em></span></dt><dd><p>
      Nom du serveur de la correspondance d'utilisateur.
     </p></dd><dt><span class="term"><code class="literal">OPTIONS ( [ ADD | SET | DROP ] <em class="replaceable"><code>option</code></em> ['<em class="replaceable"><code>valeur</code></em>'] [, ... ] )</code></span></dt><dd><p>
      Modifie l'option pour la correspondance d'utilisateur. La nouvelle option
      écrase toute option précédemment spécifiée. <code class="literal">ADD</code>,
      <code class="literal">SET</code> et <code class="literal">DROP</code> spécifient l'action à
      exécuter. Si aucune action n'est spécifiée, l'action est
      <code class="literal">ADD</code>. Les noms d'options doivent être uniques ; les
      options sont aussi validées par le wrapper de données distantes du
      serveur.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.44.7"><h2>Exemples</h2><p>
   Modifier le mot de passe pour la correspondance d'utilisateur
   <code class="literal">bob</code>, et le serveur <code class="literal"> foo</code> :
   </p><pre class="programlisting">
ALTER USER MAPPING FOR bob SERVER foo OPTIONS (SET password 'public');
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.44.8"><h2>Compatibilité</h2><p>
   <code class="command">ALTER USER MAPPING</code> est conforme à la norme ISO/IEC 9075-9
   (SQL/MED). Il y a un problème de syntaxe subtil : le standard omet le
   mot clé <code class="literal">FOR</code>. Puisque <code class="literal">CREATE USER
   MAPPING</code> et <code class="literal">DROP USER MAPPING</code> utilisent tous les
   deux <code class="literal">FOR</code> à un endroit analogue et que DB2 d'IBM (l'autre
   implémentation majeure de SQL/MED) l'impose aussi pour <code class="literal">ALTER USER
   MAPPING</code>, PostgreSQL diverge du standard pour des raisons de
   cohérence et de compatibilité.
  </p></div><div class="refsect1" id="id-1.9.3.44.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createusermapping.html" title="CREATE USER MAPPING"><span class="refentrytitle">CREATE USER MAPPING</span></a>, <a class="xref" href="sql-dropusermapping.html" title="DROP USER MAPPING"><span class="refentrytitle">DROP USER MAPPING</span></a></span></div></div></div></body></html>