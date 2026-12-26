<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE OPERATOR FAMILY</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createopclass.html" title="CREATE OPERATOR CLASS" /><link rel="next" href="sql-createpolicy.html" title="CREATE POLICY" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE OPERATOR FAMILY</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createopclass.html" title="CREATE OPERATOR CLASS">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createpolicy.html" title="CREATE POLICY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE OPERATOR CLASS </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE POLICY</td></tr></table></div><div class="refentry" id="SQL-CREATEOPFAMILY"><div class="titlepage"></div><a id="id-1.9.3.74.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE OPERATOR FAMILY</span></h2><p>CREATE OPERATOR FAMILY — définir une nouvelle famille d'opérateur</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
CREATE OPERATOR FAMILY <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>methode_indexage</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.74.5"><h2>Description</h2><p>
   <code class="command">CREATE OPERATOR FAMILY</code> crée une nouvelle famille
   d'opérateurs. Une famille d'opérateurs définit une collection de classes
   d'opérateur en relation et peut-être quelques opérateurs et fonctions de
   support supplémentaires compatibles avec ces classes d'opérateurs mais
   non essentiels au bon fonctionnement des index individuels. (Les opérateurs
   et fonctions essentiels aux index doivent être groupés avec la classe
   d'opérateur adéquate, plutôt qu'être des membres <span class="quote">« <span class="quote">lâches</span> »</span> dans
   la famille d'opérateur. Typiquement, les opérateurs sur un seul type de
   données peuvent être lâches dans une famille d'opérateur contenant des
   classes d'opérateurs pour les deux types de données.)
  </p><p>
   La nouvelle famille d'opérateur est initialement vide. Elle sera remplie
   en exécutant par la suite des commandes <code class="command">CREATE OPERATOR CLASS</code>
   pour ajouter les classes d'opérateurs contenues et, en option, des commandes
   <code class="command">ALTER OPERATOR FAMILY</code> pour ajouter des opérateurs et
   leur fonctions de support correspondantes en tant que membres
   <span class="quote">« <span class="quote">lâches</span> »</span>.
  </p><p>
   Si un nom de schéma est précisée, la famille d'opérateur est créée dans le
   schéma en question. Sinon elle est créée dans le schéma en cours. Deux
   familles d'opérateurs du même schéma ne peuvent avoir le même nom que
   s'ils sont des méthodes d'indexage différentes.
  </p><p>
   L'utilisateur qui définit une famille d'opérateur devient son propriétaire.
   Actuellement, l'utilisateur qui crée doit être un superutilisateur. (Cette
   restriction est nécessaire car une définition erronée d'une famille
   d'opérateur pourrait gêner le serveur, voire même l'arrêter brutalement.)
  </p><p>
   Voir <a class="xref" href="xindex.html" title="38.16. Interfacer des extensions d'index">Section 38.16</a> pour plus d'informations.
  </p></div><div class="refsect1" id="id-1.9.3.74.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la famille d'opérateur (pouvant être qualifié
      du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>methode_indexage</code></em></span></dt><dd><p>
      Le nom de la méthode d'indexage utilisée par cette famille d'opérateur.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.74.7"><h2>Compatibilité</h2><p>
   <code class="command">CREATE OPERATOR FAMILY</code> est un extension
   <span class="productname">PostgreSQL</span>. Il n'existe pas d'instruction
   <code class="command">CREATE OPERATOR FAMILY</code> dans le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.74.8"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-alteropfamily.html" title="ALTER OPERATOR FAMILY"><span class="refentrytitle">ALTER OPERATOR FAMILY</span></a>, <a class="xref" href="sql-dropopfamily.html" title="DROP OPERATOR FAMILY"><span class="refentrytitle">DROP OPERATOR FAMILY</span></a>, <a class="xref" href="sql-createopclass.html" title="CREATE OPERATOR CLASS"><span class="refentrytitle">CREATE OPERATOR CLASS</span></a>, <a class="xref" href="sql-alteropclass.html" title="ALTER OPERATOR CLASS"><span class="refentrytitle">ALTER OPERATOR CLASS</span></a>, <a class="xref" href="sql-dropopclass.html" title="DROP OPERATOR CLASS"><span class="refentrytitle">DROP OPERATOR CLASS</span></a></span></div></div></div></body></html>