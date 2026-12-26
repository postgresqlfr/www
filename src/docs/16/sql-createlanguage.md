<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE LANGUAGE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createindex.html" title="CREATE INDEX" /><link rel="next" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE LANGUAGE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createindex.html" title="CREATE INDEX">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE INDEX </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE MATERIALIZED VIEW</td></tr></table></div><div class="refentry" id="SQL-CREATELANGUAGE"><div class="titlepage"></div><a id="id-1.9.3.70.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE LANGUAGE</span></h2><p>CREATE LANGUAGE — Définir un nouveau langage procédural</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">CREATE [ OR REPLACE ] [ TRUSTED ] [ PROCEDURAL ] LANGUAGE <em class="replaceable"><code>nom</code></em>
    HANDLER <em class="replaceable"><code>gestionnaire_appel</code></em> [ VALIDATOR <em class="replaceable"><code>fonction_validation</code></em> ]
CREATE [ OR REPLACE ] [ TRUSTED ] [ PROCEDURAL ] LANGUAGE <em class="replaceable"><code>nom</code></em></pre></div><div class="refsect1" id="SQL-CREATELANGUAGE-DESCRIPTION"><h2>Description</h2><p>
   <code class="command">CREATE LANGUAGE</code> enregistre un nouveau langage
   procédural à une base de données <span class="productname">PostgreSQL</span>. En
   conséquence, les fonctions et procédures peuvent être
   définies dans ce nouveau langage.
  </p><p>
   <code class="command">CREATE LANGUAGE</code> associe en fait le nom du langage à
   un ou des fonctions de gestion qui sont responsable de l'exécution des fonctions
   écrites dans le langage. <a class="xref" href="xplang.html" title="Chapitre 42. Langages de procédures">Chapitre 42</a> offre de plus amples
   informations sur les gestionnaires de fonctions.
  </p><p>
   <code class="command">CREATE OR REPLACE LANGUAGE</code> va soit créer un nouveau
   langage, soit remplacer une définition existante. Si le langage existe
   déjà, ses paramètres sont mis à jour suivant la commande, mais le
   propriétaire et les droits ne changent pas, et toutes les fonctions
   existantes écrite dans ce langage sont supposées être toujours valides.
  </p><p>
   Un utilisateur doit être un superutilisateur
   <span class="productname">PostgreSQL</span> pour enregistrer un nouveau langage
   ou modifier les paramètres d'un langage existant. Néanmoins, une fois que
   le langage est créé, il est possible d'affecter un propriétaire autre qu'un
   superutilisateur, qui pourrait le supprimer, modifier ses droits, le
   renommer ou lui affecter un autre propriétaire. (Néanmoins, n'affectez pas
   un utilisateur standard comme propriétaire d'une fonction C ; cela
   créerait un moyen d'escalade de droits pour cet utilisateur.
  </p><p>
   La syntaxe de <code class="command">CREATE LANGUAGE</code> qui ne fournit pas de
   fonction de gestion est obsolète. Pour des raisons de compatibilité
   ascendante avec les anciens fichiers de sauvegarde, c'est interprété
   comme un <code class="command">CREATE EXTENSION</code>. Ceci fonctionnera
   si le langage a été préparé sous la forme d'une extension de même
   nom, ce qui est la façon conventionnelle de configurer les langages
   de procédures.
  </p></div><div class="refsect1" id="SQL-CREATELANGUAGE-PARAMETERS"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TRUSTED</code></span></dt><dd><p>
      <code class="literal">TRUSTED</code> indique que le langage ne donne pas accès
      aux données auquel l'utilisateur n'a pas normalement accès. Si ce mot
      clé est omis à l'enregistrement du langage, seuls les superutilisateurs
      peuvent utiliser ce langage pour créer de nouvelles fonctions.
     </p></dd><dt><span class="term"><code class="literal">PROCEDURAL</code></span></dt><dd><p>
      Sans objet.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du nouveau langage procédural.
      Il ne peut y avoir deux langages portant le même nom au sein
      de la base de données.
     </p></dd><dt><span class="term"><code class="literal">HANDLER</code> <em class="replaceable"><code>gestionnaire_appel</code></em></span></dt><dd><p>
      <em class="replaceable"><code>gestionnaire_appel</code></em> est le
      nom d'une fonction précédemment enregistrée. C'est elle qui est appelée pour
      exécuter les fonctions du langage procédural. Le gestionnaire d'appels
      d'un langage procédural doit être écrit dans un langage compilé,
      tel que le C, avec la convention d'appel version 1 et enregistré dans
      <span class="productname">PostgreSQL</span> comme une fonction ne prenant aucun
      argument et retournant le type <code class="type">language_handler</code>, type
      servant essentiellement à identifier la fonction comme gestionnaire
      d'appels.
     </p></dd><dt><span class="term"><code class="literal">INLINE</code> <em class="replaceable"><code>gestionnaire_en_ligne</code></em></span></dt><dd><p>
      <em class="replaceable"><code>gestionnaire_en_ligne</code></em> est
      le nom d'une fonction déjà enregistrée qui sera appelée pour exécuter
      un bloc de code anonyme (voir la commande <a class="link" href="sql-do.html" title="DO"><code class="command">DO</code></a>)
      dans ce langage. Si aucune fonction <em class="replaceable"><code>gestionnaire_en_ligne</code></em> n'est indiquée,
      le langage ne supporte pas les blocs de code anonymes. La fonction de
      gestion doit prendre un argument du type <code class="type">internal</code>, qui
      sera la représentation interne de la commande <code class="command">DO</code>, et
      il renverra le type <code class="type">void</code>. La valeur de retour du
      gestionnaire est ignorée.
     </p></dd><dt><span class="term"><code class="literal">VALIDATOR</code> <em class="replaceable"><code>fonction_validation</code></em></span></dt><dd><p>
      <em class="replaceable"><code>fonction_validation</code></em> est le
      nom d'une fonction précédemment enregistrée. C'est elle qui est appelée
      pour valider toute nouvelle fonction écrite dans ce langage.
      Si aucune fonction de validation n'est spécifiée, alors toute
      nouvelle fonction n'est pas vérifiée à sa création. La fonction de
      validation prend obligatoirement un argument de type <code class="type">oid</code>, OID de
      la fonction à créer, et renvoie par convention <code class="type">void</code>.
     </p><p>
      Une fonction de validation contrôle généralement le corps de la
      fonction pour s'assurer de sa justesse syntaxique mais peut également
      vérifier d'autres propriétés de la fonction (l'incapacité du langage
      à gérer certains types d'argument, par exemple). Le signalement d'erreur
      se fait à l'aide de la fonction <code class="function">ereport()</code>.
      La valeur de retour de la fonction est ignorée.
     </p></dd></dl></div></div><div class="refsect1" id="SQL-CREATELANGUAGE-NOTES"><h2>Notes</h2><p>
   Utiliser <a class="link" href="sql-droplanguage.html" title="DROP LANGUAGE"><code class="command">DROP LANGUAGE</code></a>
   pour supprimer un langage procédural.
  </p><p>
   Le catalogue système <code class="classname">pg_language</code> (voir
   <a class="xref" href="catalog-pg-language.html" title="53.29. pg_language">Section 53.29</a>) contient des informations sur les langages
   installés. De plus, la commande <span class="application">psql</span> 
   <code class="command">\dL</code> liste les langages installées.
  </p><p>
   Pour créer des fonctions dans un langage procédural, l'utilisateur doit
   posséder le droit <code class="literal">USAGE</code> pour ce langage. Par défaut,
   <code class="literal">USAGE</code> est donné à <code class="literal">PUBLIC</code> (c'est-à-dire tout le monde)
   pour les langages de confiance. Ce droit peut être révoqué si nécessaire.
  </p><p>
   Les langages procéduraux sont installées par base. Néanmoins, un
   langage peut être installé dans la base de données
   <code class="literal">template1</code>, ce qui le rend automatiquement disponible
   dans toutes les bases de données créées par la suite.
  </p></div><div class="refsect1" id="SQL-CREATELANGUAGE-EXAMPLES"><h2>Exemples</h2><p>
   Voici une séquence minimale pour créer un langage de procédures :
   </p><pre class="programlisting">CREATE FUNCTION plsample_call_handler() RETURNS language_handler
    AS '$libdir/plsample'
    LANGUAGE C;
CREATE LANGUAGE plsample
    HANDLER plsample_call_handler;
  </pre><p>
  Habituellement, cela devrait être écrit dans le script de création de
  l'extension, et les utilisateurs feraient ceci pour installer
  l'extension :
  </p><pre class="programlisting">
CREATE EXTENSION plsample;
  </pre><p>
 </p></div><div class="refsect1" id="SQL-CREATELANGUAGE-COMPAT"><h2>Compatibilité</h2><p>
  <code class="command">CREATE LANGUAGE</code> est une extension de
  <span class="productname">PostgreSQL</span>.
 </p></div><div class="refsect1" id="id-1.9.3.70.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-alterlanguage.html" title="ALTER LANGUAGE"><span class="refentrytitle">ALTER LANGUAGE</span></a>, <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>, <a class="xref" href="sql-droplanguage.html" title="DROP LANGUAGE"><span class="refentrytitle">DROP LANGUAGE</span></a>, <a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle" id="SQL-GRANT-TITLE">GRANT</span></a>, <a class="xref" href="sql-revoke.html" title="REVOKE"><span class="refentrytitle">REVOKE</span></a></span></div></div></div></body></html>