<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>43.4. Expressions</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plpgsql-declarations.html" title="43.3. Déclarations" /><link rel="next" href="plpgsql-statements.html" title="43.5. Instructions de base" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Expressions</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpgsql-declarations.html" title="43.3. Déclarations">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpgsql.html" title="Chapitre 43. PL/pgSQL  --  Langage de procédures SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpgsql-statements.html" title="43.5. Instructions de base">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">43.3. Déclarations </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 43.5. Instructions de base</td></tr></table></div><div class="sect1" id="PLPGSQL-EXPRESSIONS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">43.4. Expressions <a href="#PLPGSQL-EXPRESSIONS" class="id_link">#</a></h2></div></div></div><p>
   Toutes les expressions utilisées dans les instructions
   <span class="application">PL/pgSQL</span> sont traitées par l'exécuteur
   <acronym class="acronym">SQL</acronym> classique du serveur. En effet, une requête
   comme
   </p><pre class="synopsis">SELECT <em class="replaceable"><code>expression</code></em>
   </pre><p>
   est traité par le moteur SQL principal. Bien qu'utilisant la commande
   <code class="command">SELECT</code>, tout nom de variable
   <span class="application">PL/pgSQL</span> est remplacé par les paramètres
   de la requête
   (ceci est expliqué en détail dans la <a class="xref" href="plpgsql-implementation.html#PLPGSQL-VAR-SUBST" title="43.11.1. Substitution de variables">Section 43.11.1</a>).
   Cela permet au plan de requête du <code class="command">SELECT</code> d'être
   préparé une seule fois, puis d'être réutilisé pour les évaluations
   suivantes avec différentes valeurs des variables. Du coup, ce qui arrive
   réellement à la première utilisation d'une expression est simplement
   une commande <code class="command">PREPARE</code>. Par exemple, si nous déclarons
   deux variables de type integer, <code class="literal">x</code> et
   <code class="literal">y</code>, et que nous écrivons :
   </p><pre class="programlisting">
IF x &lt; y THEN ...
   </pre><p>
   ce qui se passe en arrière plan est équivalent à :
   </p><pre class="programlisting">
PREPARE <em class="replaceable"><code>nom_instruction</code></em>(integer, integer) AS SELECT $1 &lt; $2;
   </pre><p>
   puis cette instruction préparée est exécutée (via <code class="command">EXECUTE</code>)
   pour chaque exécution de l'instruction <code class="command">IF</code>, avec les
   valeurs actuelles des variables <span class="application">PL/pgSQL</span> fournies
   en tant que valeurs des paramètres. Généralement, ces détails
   ne sont pas importants pour un utilisateur de
   <span class="application">PL/pgSQL</span>, mais ils sont utiles à connaître
   pour diagnostiquer un problème.
   Vous trouverez plus d'informations dans <a class="xref" href="plpgsql-implementation.html#PLPGSQL-PLAN-CACHING" title="43.11.2. Mise en cache du plan">Section 43.11.2</a>.
  </p><p>
   Comme une <em class="replaceable"><code>expression</code></em> est convertie en une
   commande <code class="literal">SELECT</code>, elle peut contenir les mêmes clauses
   qu'un <code class="literal">SELECT</code> ordinaire, sauf qu'elle ne peut pas
   inclure une clause <code class="literal">UNION</code>, <code class="literal">INTERSECT</code>
   ou <code class="literal">EXCEPT</code> dans la requête principale. Donc, par
   exemple, vous pourriez tester si une table est remplie avec 

   </p><pre class="programlisting">IF count(*) &gt; 0 FROM my_table THEN ...</pre><p>

   parce que l'<em class="replaceable"><code>expression</code></em> entre
   <code class="literal">IF</code> et <code class="literal">THEN</code> est analysé comme si
   c'était <code class="literal">SELECT count(*) &gt; 0 FROM my_table</code>. Le
   <code class="literal">SELECT</code> doit produire une seule colonne, et pas plus
   d'une.(S'il ne produit aucune ligne, le résultat est considéré comme
   NULL.)
  </p></div></div></body></html>