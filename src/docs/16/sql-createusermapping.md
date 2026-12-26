<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE USER MAPPING</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createuser.html" title="CREATE USER" /><link rel="next" href="sql-createview.html" title="CREATE VIEW" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE USER MAPPING</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createuser.html" title="CREATE USER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createview.html" title="CREATE VIEW">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE USER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE VIEW</td></tr></table></div><div class="refentry" id="SQL-CREATEUSERMAPPING"><div class="titlepage"></div><a id="id-1.9.3.96.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE USER MAPPING</span></h2><p>CREATE USER MAPPING — Définir une nouvelle correspondance d'utilisateur
   (<span class="foreignphrase"><em class="foreignphrase">user mapping</em></span>) pour un serveur
   distant</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
CREATE USER MAPPING [ IF NOT EXISTS ] FOR { <em class="replaceable"><code>nom_utilisateur</code></em> | USER | CURRENT_ROLE | CURRENT_USER | PUBLIC }
    SERVER <em class="replaceable"><code>nom_serveur</code></em>
    [ OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [ , ... ] ) ]
  </pre></div><div class="refsect1" id="id-1.9.3.96.5"><h2>Description</h2><p>
   <code class="command">CREATE USER MAPPING</code> définit une nouvelle correspondance
   d'utilisateur (<span class="foreignphrase"><em class="foreignphrase">user mapping</em></span>) pour un serveur
   distant. Une correspondance d'utilisateur englobe typiquement les informations
   de connexion qu'un wrapper de données distantes utilise avec l'information
   d'un serveur distant pour accéder à des ressources externes de données.
  </p><p>
   Le propriétaire d'un serveur distant peut créer des correspondances
   d'utilisateur pour ce serveur pour n'importe quel utilisateur.
   Par ailleurs, un utilisateur peut créer une correspondance d'utilisateur
   pour son propre nom d'utilisateur si le droit <code class="literal">USAGE</code>
   a été donné sur le serveur à son utilisateur.
  </p></div><div class="refsect1" id="id-1.9.3.96.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Ne remonte pas d'erreur si une correspondance pour l'utilisateur donné
      pour le serveur distant donné existe déjà.  Une note est affichée dans ce
      cas.  Veuillez noter qu'il n'y a aucune garantie que la correspondante
      d'utilisateur existante ait quoi que ce soit à voir avec celle qui aurait
      été créée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_utilisateur</code></em></span></dt><dd><p>
      Le nom d'un utilisateur existant qui est mis en correspondance sur un
      serveur distant.
      <code class="literal">CURRENT_ROLE</code>, <code class="literal">CURRENT_USER</code> et
      <code class="literal">USER</code> correspondent au nom de l'utilisateur courant.
      Quand <code class="literal">PUBLIC</code> est ajoutée, une correspondance appelée
      publique est créée pour être utilisée quand aucune correspondance
      d'utilisateur spécifique n'est applicable.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_serveur</code></em></span></dt><dd><p>
      Le nom d'un serveur existant pour lequel la correspondance d'utilisateur
      sera créée.
     </p></dd><dt><span class="term"><code class="literal">OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ... ] )</code></span></dt><dd><p>
      Cette clause définit les options pour la correspondance d'utilisateurs.
      Les options définissent typiquement le nom et le mot de passe réels de
      la correspondance. Les nom d'options doivent être uniques. Les noms et
      valeurs d'options autorisés sont propres au wrapper de données étrangère
      du serveur.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.96.7"><h2>Exemples</h2><p>
   Créer une correspondance d'utilisateur pour l'utilisateur
   <code class="literal">bob</code>, sur le serveur <code class="literal">truc</code> :
   </p><pre class="programlisting">
CREATE USER MAPPING FOR bob SERVER truc OPTIONS (user 'bob', password 'secret');
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.96.8"><h2>Compatibilité</h2><p>
   <code class="command">CREATE USER MAPPING</code> est conforme à la norme ISO/IEC
   9075-9 (SQL/MED).
  </p></div><div class="refsect1" id="id-1.9.3.96.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-alterusermapping.html" title="ALTER USER MAPPING"><span class="refentrytitle">ALTER USER MAPPING</span></a>, <a class="xref" href="sql-dropusermapping.html" title="DROP USER MAPPING"><span class="refentrytitle">DROP USER MAPPING</span></a>, <a class="xref" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER"><span class="refentrytitle">CREATE FOREIGN DATA WRAPPER</span></a>, <a class="xref" href="sql-createserver.html" title="CREATE SERVER"><span class="refentrytitle">CREATE SERVER</span></a></span></div></div></div></body></html>