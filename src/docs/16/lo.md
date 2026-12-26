<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.22. lo -- gérer les Large Objects</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="isn.html" title="F.21. isn -- types de données pour les nombres du standard international (ISBN, EAN, UPC, etc.)" /><link rel="next" href="ltree.html" title="F.23. ltree -- type de données hiérarchique style arbre" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">lo  --  gérer les Large Objects</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="isn.html" title="F.21. isn  --  types de données pour les nombres du standard international&#10;  (ISBN, EAN, UPC, etc.)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ltree.html" title="F.23. ltree  --  type de données hiérarchique style arbre">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.21. isn  --  types de données pour les nombres du standard international
  (ISBN, EAN, UPC, etc.) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.23. ltree  --  type de données hiérarchique style arbre</td></tr></table></div><div class="sect1" id="LO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.22. lo  --  gérer les Large Objects <a href="#LO" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="lo.html#LO-RATIONALE">F.22.1. Aperçu</a></span></dt><dt><span class="sect2"><a href="lo.html#LO-HOW-TO-USE">F.22.2. Comment l'utiliser</a></span></dt><dt><span class="sect2"><a href="lo.html#LO-LIMITATIONS">F.22.3. Limites</a></span></dt><dt><span class="sect2"><a href="lo.html#LO-AUTHOR">F.22.4. Auteur</a></span></dt></dl></div><a id="id-1.11.7.33.2" class="indexterm"></a><p>
  Le module <code class="filename">lo</code> ajoute un support des « Large
  Objects » (aussi appelé LO ou BLOB). Il inclut le type de données
  <code class="type">lo</code> et un trigger <code class="function">lo_manage</code>.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p><div class="sect2" id="LO-RATIONALE"><div class="titlepage"><div><div><h3 class="title">F.22.1. Aperçu <a href="#LO-RATIONALE" class="id_link">#</a></h3></div></div></div><p>
   Un des problèmes avec le pilote JDBC (mais cela affecte aussi le pilote
   ODBC) est que la spécification suppose que les références aux BLOB (Binary
   Large OBject) sont stockées dans une table et que, si une entrée est
   modifiée, le BLOB associé est supprimé de cette base.
  </p><p>
   En l'état actuel de <span class="productname">PostgreSQL</span>, ceci n'arrive
   pas. Les <span class="quote">« <span class="quote">Large Objects</span> »</span> sont traités comme des objets
   propres ; une entrée de table peut référencer un <span class="quote">« <span class="quote">Large
    Object</span> »</span> par son OID, mais plusieurs tables peuvent référencer le
   même OID. Donc, le système ne supprime pas un <span class="quote">« <span class="quote">Large Object</span> »</span>
   simplement parce que vous modifiez ou supprimez une entrée contenant un tel
   OID.
  </p><p>
   Ceci n'est pas un problème pour les applications spécifiques à
   <span class="productname">PostgreSQL</span> mais un code standard utilisant JDBC
   ou ODBC ne supprimera pas ces objets, ceci aboutissant à des <span class="quote">« <span class="quote">Large
    Objects</span> »</span> orphelins  --  des objets qui ne sont référencés par
   personne et occupant de la place.
  </p><p>
   Le module <code class="filename">lo</code> permet de corriger ceci en attachant un
   trigger aux tables contenant des colonnes de référence des LO. Le trigger
   fait essentiellement un <code class="function">lo_unlink</code> quand vous supprimez
   ou modifiez une valeur référencée un <span class="quote">« <span class="quote">Large Object</span> »</span>. Quand vous
   utilisez ce trigger, vous supposez que, dans toute la base de données, il
   n'existe qu'une seule référence d'un <span class="quote">« <span class="quote">Large Object</span> »</span> référencé
   dans une colonne contrôlée par un trigger !
  </p><p>
   Le module fournit aussi un type de données <code class="type">lo</code>, qui n'est qu'un
   <a class="glossterm" href="glossary.html#GLOSSARY-DOMAIN"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-DOMAIN" title="Domain">domaine</a></em></a>
   sur le type <code class="type">oid</code>. Il est utile pour différencier les
   colonnes de la base qui contiennent des références d'objet de ceux qui
   contiennent des OID sur d'autres choses. Vous n'avez pas besoin d'utiliser
   le type <code class="type">lo</code> pour utiliser le trigger mais cela facilite le
   travail pour garder la trace des colonnes de votre base qui représentent
   des <span class="quote">« <span class="quote">Large Objects</span> »</span> que vous gérez avec le trigger. Une rumeur
   dit aussi que le pilote ODBC a du mal si vous n'utilisez pas le type
   <code class="type">lo</code> pour les colonnes BLOB.
  </p></div><div class="sect2" id="LO-HOW-TO-USE"><div class="titlepage"><div><div><h3 class="title">F.22.2. Comment l'utiliser <a href="#LO-HOW-TO-USE" class="id_link">#</a></h3></div></div></div><p>
   Voici un exemple d'utilisation :
  </p><pre class="programlisting">
   CREATE TABLE image (title TEXT, raster lo);

   CREATE TRIGGER t_raster BEFORE UPDATE OR DELETE ON image
     FOR EACH ROW EXECUTE FUNCTION lo_manage(raster);
  </pre><p>
   Pour chaque colonne qui contiendra des références uniques aux <span class="quote">« <span class="quote">Large
    Objects</span> »</span>, créez un trigger <code class="literal">BEFORE UPDATE OR
    DELETE</code> trigger, et donnez le nom de la colonne comme argument du
   trigger. Vous pouvez aussi restreindre le trigger pour ne s'exécuter que
   sur les mises à jour de la colonne en utilisant <code class="literal">BEFORE UPDATE
    OF</code> <em class="replaceable"><code>nom_colonne</code></em>. Si
   vous avez plusieurs colonnes <code class="type">lo</code> dans la même table, créez un
   trigger séparé pour chacune en vous souvenant de donner un nom différent à
   chaque trigger sur la même table.
  </p></div><div class="sect2" id="LO-LIMITATIONS"><div class="titlepage"><div><div><h3 class="title">F.22.3. Limites <a href="#LO-LIMITATIONS" class="id_link">#</a></h3></div></div></div><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Supprimer une table résultera quand même en des objets orphelins pour
     tous les objets qu'elle contient, car le trigger n'est pas exécuté. Vous
     pouvez éviter ceci en faisant précéder le <code class="command">DROP TABLE</code>
     avec <code class="command">DELETE FROM <em class="replaceable"><code>table</code></em></code>.
    </p><p>
     <code class="command">TRUNCATE</code> présente le même danger.
    </p><p>
     Si vous avez déjà, ou suspectez avoir, des <span class="quote">« <span class="quote">Large Objects</span> »</span>
     orphelins, voir le module <a class="xref" href="vacuumlo.html" title="vacuumlo"><span class="refentrytitle"><span class="application">vacuumlo</span></span></a> (<a class="xref" href="vacuumlo.html" title="vacuumlo"><span class="refentrytitle"><span class="application">vacuumlo</span></span></a>) pour vous aider à les nettoyer. Une bonne idée est
     d'exécuter <span class="application">vacuumlo</span> occasionnellement pour
     s'assurer du ménage réalisé par le trigger
     <code class="function">lo_manage</code>.
    </p></li><li class="listitem"><p>
     Quelques interfaces peuvent créer leurs propres tables et n'ajouteront pas
     les triggers associés. De plus, les utilisateurs peuvent oublier de créer
     les triggers, ou ne pas savoir le faire.
    </p></li></ul></div></div><div class="sect2" id="LO-AUTHOR"><div class="titlepage"><div><div><h3 class="title">F.22.4. Auteur <a href="#LO-AUTHOR" class="id_link">#</a></h3></div></div></div><p>
   Peter Mount <code class="email">&lt;<a class="email" href="mailto:peter@retep.org.uk">peter@retep.org.uk</a>&gt;</code>
  </p></div></div></div></body></html>