<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE ACCESS METHOD</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-copy.html" title="COPY" /><link rel="next" href="sql-createaggregate.html" title="CREATE AGGREGATE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE ACCESS METHOD</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-copy.html" title="COPY">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createaggregate.html" title="CREATE AGGREGATE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">COPY </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE AGGREGATE</td></tr></table></div><div class="refentry" id="SQL-CREATE-ACCESS-METHOD"><div class="titlepage"></div><a id="id-1.9.3.56.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE ACCESS METHOD</span></h2><p>CREATE ACCESS METHOD — Définir une nouvelle méthode d'accès</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
CREATE ACCESS METHOD <em class="replaceable"><code>nom</code></em>
    TYPE <em class="replaceable"><code>type_methode_access</code></em>
    HANDLER <em class="replaceable"><code>fonction_handler</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.56.5"><h2>Description</h2><p>
   <code class="command">CREATE ACCESS METHOD</code> crée une nouvelle méthode d'accès.
  </p><p>
   Le nom de la méthode d'accès doit être unique au sein de la base de données.
  </p><p>
   Seuls les superutilisateurs peuvent définir de nouvelles méthodes d'accès.
  </p></div><div class="refsect1" id="id-1.9.3.56.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la méthode d'accès à créer.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_methode_access</code></em></span></dt><dd><p>
      Cette clause spécifie le type de méthode d'accès à définir.
      Les types <code class="literal">TABLE</code> et <code class="literal">INDEX</code> sont les
      seuls possibles pour l'instant.
     </p></dd><dt><span class="term"><em class="replaceable"><code>fonction_handler</code></em></span></dt><dd><p>
      <em class="replaceable"><code>fonction_handler</code></em> est le nom
      d'une fonction existante (potentiellement qualité par le nom du schéma)
      représentant la méthode d'accès. La fonction gestionnaire doit être
      déclarée comme prenant un seul argument de type <code class="type">internal</code>,
      et son type de données en retour dépend du type de la méthode
      d'accès ; pour les méthodes d'accès <code class="literal">TABLE</code>, cela
      doit être <code class="type">table_am_handler</code> et pour les méthodes d'accès
      <code class="literal">INDEX</code>, cela doit être <code class="type">index_am_handler</code>.
      L'API niveau C que la fonction gestionnaire doit implémenter varie
      suivant le type de méthode d'accès. L'API de la méthode d'accès pour les
      tables est décrite dans <a class="xref" href="tableam.html" title="Chapitre 63. Définition de l'interface des méthodes d'accès aux tables">Chapitre 63</a> et l'API de la méthode
      d'accès pour les index est décrite dans <a class="xref" href="indexam.html" title="Chapitre 64. Définition de l'interface des méthodes d'accès aux index">Chapitre 64</a>.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.56.7"><h2>Exemples</h2><p>
   Créer une méthode d'accès d'index <code class="literal">heptree</code> avec
   une fonction handler <code class="literal">heptree_handler</code> :
   </p><pre class="programlisting">
CREATE ACCESS METHOD heptree TYPE INDEX HANDLER heptree_handler;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.56.8"><h2>Compatibilité</h2><p>
   <code class="command">CREATE ACCESS METHOD</code> est une
   extension <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.56.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-drop-access-method.html" title="DROP ACCESS METHOD"><span class="refentrytitle">DROP ACCESS METHOD</span></a>, <a class="xref" href="sql-createopclass.html" title="CREATE OPERATOR CLASS"><span class="refentrytitle">CREATE OPERATOR CLASS</span></a>, <a class="xref" href="sql-createopfamily.html" title="CREATE OPERATOR FAMILY"><span class="refentrytitle">CREATE OPERATOR FAMILY</span></a></span></div></div></div></body></html>