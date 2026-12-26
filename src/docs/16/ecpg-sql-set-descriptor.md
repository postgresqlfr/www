<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SET DESCRIPTOR</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-sql-set-connection.html" title="SET CONNECTION" /><link rel="next" href="ecpg-sql-type.html" title="TYPE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">SET DESCRIPTOR</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-set-connection.html" title="SET CONNECTION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-type.html" title="TYPE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SET CONNECTION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> TYPE</td></tr></table></div><div class="refentry" id="ECPG-SQL-SET-DESCRIPTOR"><div class="titlepage"></div><div class="refnamediv"><h2>SET DESCRIPTOR</h2><p>SET DESCRIPTOR — positionne des informations dans une zone de descripteur SQL</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
SET DESCRIPTOR <em class="replaceable"><code>nom_descripteur</code></em> <em class="replaceable"><code>objet_entete_descripteur</code></em> = <em class="replaceable"><code>valeur</code></em>
SET DESCRIPTOR <em class="replaceable"><code>nom_descripteur</code></em> VALUE <em class="replaceable"><code>numero</code></em> <em class="replaceable"><code>objet_descripteur</code></em> = <em class="replaceable"><code>valeur</code></em> [, ...]
   </pre></div><div class="refsect1" id="id-1.7.5.20.16.3"><h2>Description</h2><p>
    <code class="command">SET DESCRIPTOR</code> remplit une zone de descripteur SQL
    de valeurs. La zone de descripteur est habituellement utilisée pour
    lier les paramètres lors d'une exécution de requête préparée
   </p><p>
    Cette commande a deux formes: la première forme s'applique à l'
    <span class="quote">« <span class="quote">entête</span> »</span> du descripteur, qui est indépendant des
    données spécifiques. La seconde forme assigne des valeurs aux
    données, identifiées par un numéro.
   </p></div><div class="refsect1" id="id-1.7.5.20.16.4"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-SET-DESCRIPTOR-DESCRIPTOR-NAME"><span class="term"><em class="replaceable"><code>nom_descripteur</code></em></span> <a href="#ECPG-SQL-SET-DESCRIPTOR-DESCRIPTOR-NAME" class="id_link">#</a></dt><dd><p>
       Un nom de descripteur.
      </p></dd><dt id="ECPG-SQL-SET-DESCRIPTOR-DESCRIPTOR-HEADER-ITEM"><span class="term"><em class="replaceable"><code>objet_entete_descripteur</code></em></span> <a href="#ECPG-SQL-SET-DESCRIPTOR-DESCRIPTOR-HEADER-ITEM" class="id_link">#</a></dt><dd><p>
       Un identifiant pour spécifier quelle information de l'entête
       est concernée. Seul <code class="literal">COUNT</code>, qui sert à indiquer
       le nombre de descripteurs, est supporté pour le moment.
      </p></dd><dt id="ECPG-SQL-SET-DESCRIPTOR-NUMBER"><span class="term"><em class="replaceable"><code>number</code></em></span> <a href="#ECPG-SQL-SET-DESCRIPTOR-NUMBER" class="id_link">#</a></dt><dd><p>
       Le numéro de l'objet du descripteur à modifier. Le compte commence
       à 1.
      </p></dd><dt id="ECPG-SQL-SET-DESCRIPTOR-DESCRIPTOR-ITEM"><span class="term"><em class="replaceable"><code>objet_descripteur</code></em></span> <a href="#ECPG-SQL-SET-DESCRIPTOR-DESCRIPTOR-ITEM" class="id_link">#</a></dt><dd><p>
       Un identifiant spécifiant quelle information du descripteur est
       concernée. Voyez <a class="xref" href="ecpg-descriptors.html#ECPG-NAMED-DESCRIPTORS" title="36.7.1. Zones de Descripteur SQL nommées">Section 36.7.1</a> pour
       une liste des identifiants supportés.
      </p></dd><dt id="ECPG-SQL-SET-DESCRIPTOR-VALUE"><span class="term"><em class="replaceable"><code>valeur</code></em></span> <a href="#ECPG-SQL-SET-DESCRIPTOR-VALUE" class="id_link">#</a></dt><dd><p>
       Une valeur à stocker dans l'objet descripteur. Cela peut être
       une constante SQL ou une variable hôte.
      </p></dd></dl></div></div><div class="refsect1" id="id-1.7.5.20.16.5"><h2>Exemples</h2><pre class="programlisting">
EXEC SQL SET DESCRIPTOR indesc COUNT = 1;
EXEC SQL SET DESCRIPTOR indesc VALUE 1 DATA = 2;
EXEC SQL SET DESCRIPTOR indesc VALUE 1 DATA = :val1;
EXEC SQL SET DESCRIPTOR indesc VALUE 2 INDICATOR = :val1, DATA = 'some string';
EXEC SQL SET DESCRIPTOR indesc VALUE 2 INDICATOR = :val2null, DATA = :val2;
   </pre></div><div class="refsect1" id="id-1.7.5.20.16.6"><h2>Compatibilité</h2><p>
    <code class="command">SET DESCRIPTOR</code> est spécifié dans le standard SQL.
   </p></div><div class="refsect1" id="id-1.7.5.20.16.7"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="ecpg-sql-allocate-descriptor.html" title="ALLOCATE DESCRIPTOR">ALLOCATE DESCRIPTOR</a>, <a class="xref" href="ecpg-sql-get-descriptor.html" title="GET DESCRIPTOR">GET DESCRIPTOR</a></span></div></div></div></body></html>