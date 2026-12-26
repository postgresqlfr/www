<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE SCHEMA</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createrule.html" title="CREATE RULE" /><link rel="next" href="sql-createsequence.html" title="CREATE SEQUENCE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE SCHEMA</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createrule.html" title="CREATE RULE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createsequence.html" title="CREATE SEQUENCE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE RULE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE SEQUENCE</td></tr></table></div><div class="refentry" id="SQL-CREATESCHEMA"><div class="titlepage"></div><a id="id-1.9.3.80.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE SCHEMA</span></h2><p>CREATE SCHEMA — Définir un nouveau schéma</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">CREATE SCHEMA <em class="replaceable"><code>nom_schéma</code></em> [ AUTHORIZATION <em class="replaceable"><code>spécification_rôle</code></em> ] [ <em class="replaceable"><code>élément_schéma</code></em> [ ... ] ]
CREATE SCHEMA AUTHORIZATION <em class="replaceable"><code>spécification_rôle</code></em> [ <em class="replaceable"><code>élément_schéma</code></em> [ ... ] ]
CREATE SCHEMA IF NOT EXISTS <em class="replaceable"><code>nom_schéma</code></em> [ AUTHORIZATION <em class="replaceable"><code>spécification_rôle</code></em> ]
CREATE SCHEMA IF NOT EXISTS AUTHORIZATION <em class="replaceable"><code>spécification_rôle</code></em>

<span class="phrase">où <em class="replaceable"><code>spécification_rôle</code></em> peut valoir :</span>

    <em class="replaceable"><code>user_name</code></em>
  | CURRENT_ROLE
  | CURRENT_USER
  | SESSION_USER</pre></div><div class="refsect1" id="id-1.9.3.80.5"><h2>Description</h2><p>
   <code class="command">CREATE SCHEMA</code> crée un nouveau schéma dans la base de
   données. Le nom du schéma doit être unique au sein de la base de données.
  </p><p>
   Un schéma est essentiellement un espace de noms : il contient des
   objets nommés (tables, types de données, fonctions et opérateurs) dont les
   noms peuvent être identiques à ceux d'objets d'autres schémas.
   Les objets nommés sont accessibles en préfixant leur nom de celui du
   schéma (on dit alors que le nom est <span class="quote">« <span class="quote">qualifié</span> »</span> du nom du schéma),
   ou par la configuration d'un chemin de recherche incluant
   le(s) schéma(s) désiré(s). Une commande <code class="command">CREATE</code>
   qui spécifie un objet non qualifié crée l'objet dans le schéma courant
   (le premier dans le chemin de recherche, obtenu par
   la fonction <code class="function">current_schema</code>).
  </p><p>
   <code class="command">CREATE SCHEMA</code> peut éventuellement inclure des
   sous-commandes de création d'objets dans le nouveau schéma.
   Les sous-commandes sont traitées à la façon de commandes
   séparées lancées après la création du schéma. La différence réside dans l'utilisation
   de la clause <code class="literal">AUTHORIZATION</code>. Dans ce cas, l'utilisateur est
   propriétaire de tous les objets créés.
  </p></div><div class="refsect1" id="id-1.9.3.80.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_schéma</code></em></span></dt><dd><p>
      Le nom du schéma à créer. S'il est oublié, le paramètre <em class="replaceable"><code>nomutilisateur</code></em> est utilisé comme nom
      de schéma. Le nom ne peut pas débuter par <code class="literal">pg_</code>, ces
      noms étant réservés aux schémas du système.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_utilisateur</code></em></span></dt><dd><p>
      Le nom de l'utilisateur à qui appartient le schéma. Par défaut, il
      s'agit de l'utilisateur qui exécute la commande. Pour créer un schéma
      dont le propriétaire est un autre rôle, vous devez être capable d'utiliser
      <code class="literal">SET ROLE</code> vers ce rôle.
     </p></dd><dt><span class="term"><em class="replaceable"><code>élément_schéma</code></em></span></dt><dd><p>
      Une instruction SQL qui définit un objet à créer dans le schéma.
      À ce jour, seules <code class="command">CREATE TABLE</code>,
      <code class="command">CREATE VIEW</code>, <code class="command">CREATE SEQUENCE</code>,
      <code class="command">CREATE TRIGGER</code> et <code class="command">GRANT</code>
      peuvent être utilisées dans la commande <code class="command">CREATE SCHEMA</code>.
      Les autres types d'objets sont créés dans des commandes séparées
      après la création du schéma.
     </p></dd><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Ne rien faire (en dehors de l'envoi d'un message d'avertissement) si un
      schéma de même nom existe déjà. Les sous-commandes <em class="replaceable"><code>élément_schéma</code></em> ne peuvent pas être
      utilisées quand cette option est indiquée.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.80.7"><h2>Notes</h2><p>
   Pour créer un schéma, l'utilisateur doit avoir le droit
   <code class="literal">CREATE</code> sur la base de données. (Les
   superutilisateurs contournent cette vérification.)
  </p></div><div class="refsect1" id="id-1.9.3.80.8"><h2>Exemples</h2><p>
   Créer un schéma :
   </p><pre class="programlisting">CREATE SCHEMA mon_schema;
  </pre><p>
 </p><p>
  Créer un schéma pour l'utilisateur <code class="literal">joe</code>, schéma
  nommé <code class="literal">joe</code> :
  </p><pre class="programlisting">CREATE SCHEMA AUTHORIZATION joe;
  </pre><p>
 </p><p>
  Créer un schéma nommé <code class="literal">test</code> dont le propriétaire sera
  l'utilisateur <code class="literal">joe</code>, sauf s'il existe déjà un schéma
  <code class="literal">test</code> (peu importe si <code class="literal">joe</code> est le
  propriétaire du schéma existant).
  </p><pre class="programlisting">
CREATE SCHEMA IF NOT EXISTS test AUTHORIZATION joe;
  </pre><p>
 </p><p>
  Créer un schéma et lui ajouter une table et une vue :
  </p><pre class="programlisting">CREATE SCHEMA hollywood
    CREATE TABLE films (titre text, sortie date, recompenses text[])
    CREATE VIEW gagnants AS
        SELECT titre, sortie FROM films WHERE recompenses IS NOT NULL;
  </pre><p>
  Les sous-commandes ne sont pas terminées par un point-virgule.
 </p><p>
  La même chose, autre écriture :
  </p><pre class="programlisting">CREATE SCHEMA hollywood;
CREATE TABLE hollywood.films (titre text, sortie date, recompenses text[]);
CREATE VIEW hollywood.gagnants AS
    SELECT titre, sortie FROM hollywood.films WHERE recompenses IS NOT NULL;
  </pre><p>
 </p></div><div class="refsect1" id="id-1.9.3.80.9"><h2>Compatibilité</h2><p>
  Le standard SQL autorise une clause <code class="literal">DEFAULT CHARACTER SET</code> dans
  <code class="command">CREATE SCHEMA</code>, et des types de sous-commandes
  en plus grand nombre que ceux supportés actuellement par <span class="productname">PostgreSQL</span>.
 </p><p>
  Le standard SQL n'impose pas d'ordre d'apparition des sous-commandes dans
  <code class="command">CREATE SCHEMA</code>.
  L'implantation actuelle de <span class="productname">PostgreSQL</span> ne gère
  pas tous les cas de références futures dans les sous-commandes. Il peut
  s'avérer nécessaire de réordonner les sous-commandes pour éviter ces
  références.
 </p><p>
  Dans le standard SQL, le propriétaire d'un schéma est également propriétaire
  de tous les objets qui s'y trouvent.
  <span class="productname">PostgreSQL</span> permet à un schéma de contenir
  des objets qui n'appartiennent pas à son propriétaire.
  Cela n'est possible que si le propriétaire du schéma transmet le privilège
  <code class="literal">CREATE</code> sur son schéma ou si un superutilisateur choisir
  d'y créer des objets.
 </p><p>
  La clause <code class="literal">IF NOT EXISTS</code> est une extension
  <span class="productname">PostgreSQL</span>.
 </p></div><div class="refsect1" id="id-1.9.3.80.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-alterschema.html" title="ALTER SCHEMA"><span class="refentrytitle">ALTER SCHEMA</span></a>, <a class="xref" href="sql-dropschema.html" title="DROP SCHEMA"><span class="refentrytitle">DROP SCHEMA</span></a></span></div></div></div></body></html>