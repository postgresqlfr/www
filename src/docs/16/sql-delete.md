<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DELETE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-declare.html" title="DECLARE" /><link rel="next" href="sql-discard.html" title="DISCARD" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DELETE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-declare.html" title="DECLARE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-discard.html" title="DISCARD">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DECLARE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DISCARD</td></tr></table></div><div class="refentry" id="SQL-DELETE"><div class="titlepage"></div><a id="id-1.9.3.100.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DELETE</span></h2><p>DELETE — Supprimer des lignes d'une table</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">[ WITH [ RECURSIVE ] <em class="replaceable"><code>requête_with</code></em> [, ...] ]
DELETE FROM [ ONLY ] <em class="replaceable"><code>nom_table</code></em> [ * ] [ [ AS ] <em class="replaceable"><code>alias</code></em> ]
    [ USING <em class="replaceable"><code>element_from</code></em> ]
    [ WHERE <em class="replaceable"><code>condition</code></em> | WHERE CURRENT OF <em class="replaceable"><code>nom_curseur</code></em> ]
    [ RETURNING { * | <em class="replaceable"><code>expression_sortie</code></em> [ [ AS ] <em class="replaceable"><code>nom_sortie</code></em> ] } [, ...] ]
  </pre></div><div class="refsect1" id="id-1.9.3.100.5"><h2>Description</h2><p>
   <code class="command">DELETE</code> supprime de la table spécifiée les lignes qui satisfont la clause
   <code class="literal">WHERE</code>. Si la clause
   <code class="literal">WHERE</code> est absente, toutes les lignes de la table sont
   supprimées. Le résultat est une table valide, mais vide.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    <a class="link" href="sql-truncate.html" title="TRUNCATE"><code class="command">TRUNCATE</code></a> fournit un
    mécanisme plus rapide de suppression de l'ensemble des lignes d'une table.
   </p></div><p>
   Il existe deux façons de supprimer des lignes d'une table en utilisant
   les informations d'autres tables de la base de données :
   les sous-sélections ou la spécification de tables supplémentaires dans la
   clause <code class="literal">USING</code>. La technique la plus appropriée dépend des
   circonstances.
  </p><p>
   La clause <code class="literal">RETURNING</code> optionnelle fait que
   <code class="command">DELETE</code> calcule et renvoie le(s) valeur(s) basée(s) sur
   chaque ligne en cours de suppression. Toute expression utilisant les
   colonnes de la table et/ou les colonnes de toutes les tables mentionnées
   dans <code class="literal">USING</code> peut être calculée. La syntaxe de la liste
   <code class="literal">RETURNING</code> est identique à celle de la commande
   <code class="command">SELECT</code>.
  </p><p>
   Il est nécessaire de posséder le droit <code class="literal">DELETE</code> sur la table
   pour en supprimer des lignes, et le droit <code class="literal">SELECT</code> sur toute
   table de la clause <code class="literal">USING</code> et sur toute table dont les valeurs sont lues
   dans la <em class="replaceable"><code>condition</code></em>.
  </p></div><div class="refsect1" id="id-1.9.3.100.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>requête_with</code></em></span></dt><dd><p>
      La clause <code class="literal">WITH</code> vous permet de spécifier une ou
      plusieurs sous-requêtes qui peuvent être référencées par nom dans la
      requête<code class="command">DELETE</code>. Voir <a class="xref" href="queries-with.html" title="7.8. Requêtes WITH (Common Table Expressions)">Section 7.8</a> et
      <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a> pour les détails.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la table dans
      laquelle il faut supprimer des lignes. Si <code class="literal">ONLY</code> est
      indiqué avant le nom de la table, les lignes supprimées ne concernent
      que la table nommée. Si <code class="literal">ONLY</code> n'est pas indiquée,
      les lignes supprimées font partie de la table nommée et de ses tables
      filles. En option, <code class="literal">*</code> peut être ajouté après le nom
      de la table pour indiquer explicitement que les tables filles
      doivent être inclues.
     </p></dd><dt><span class="term"><em class="replaceable"><code>alias</code></em></span></dt><dd><p>
      Un nom de substitution pour la table cible. Quand un alias est fourni,
      il cache complètement le nom réel de la table. Par exemple, avec
      <code class="literal">DELETE FROM foo AS f</code>, le reste de l'instruction
      <code class="command">DELETE</code> doit référencer la table avec
      <code class="literal">f</code> et non plus <code class="literal">foo</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>element_from</code></em></span></dt><dd><p>
      Une expression de table, qui permet de faire apparaître des colonnes
      d'autres tables dans la condition <code class="literal">WHERE</code>. Cela utilise
      la même syntaxe que la clause <a class="xref" href="sql-select.html#SQL-FROM" title="Clause FROM">Clause FROM</a> d'une instruction
      <code class="command">SELECT</code> ; par exemple, un alias peut être
      spécifié pour un nom de table. Ne pas répéter la table cible comme un
      <em class="replaceable"><code>element_from</code></em> sauf si vous
      souhaitez configurer une jointure avec elle-même (auquel cas elle doit
      apparaître avec un alias dans <em class="replaceable"><code>element_from</code></em>).
     </p></dd><dt><span class="term"><em class="replaceable"><code>condition</code></em></span></dt><dd><p>
      Une expression retournant une valeur de type
      <code class="type">boolean</code>.
      Seules les lignes pour lesquelles cette expression renvoie
      <code class="literal">true</code> seront supprimées.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_curseur</code></em></span></dt><dd><p>
      Le nom du curseur à utiliser dans une condition <code class="literal">WHERE CURRENT
       OF</code>. La ligne à supprimer est la dernière ligne récupérée avec
      ce curseur. Le curseur doit être une requête sans regroupement
      sur la table cible du <code class="command">DELETE</code>.
      Notez que <code class="literal">WHERE CURRENT OF</code> ne peut pas se voir ajouter
      de condition booléenne. Voir <a class="xref" href="sql-declare.html" title="DECLARE"><span class="refentrytitle">DECLARE</span></a> pour plus d'informations sur l'utilisation
      des curseurs avec <code class="literal">WHERE CURRENT OF</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>expression_sortie</code></em></span></dt><dd><p>
      Une expression à calculer et renvoyée par la commande <code class="command">DELETE</code>
      après chaque suppression de ligne. L'expression peut utiliser tout nom de
      colonne de la table nommée <em class="replaceable"><code>nom_table</code></em> ou des
      tables listées dans la clause <code class="literal">USING</code>.
      Indiquez <code class="literal">*</code> pour que toutes les colonnes soient renvoyées.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_sortie</code></em></span></dt><dd><p>
      Un nom à utiliser pour une colonne renvoyée.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.100.7"><h2>Sorties</h2><p>
   En cas de succès, une commande <code class="command">DELETE</code> renvoie une information de
   la forme
   </p><pre class="screen">DELETE <em class="replaceable"><code>nombre</code></em>
   </pre><p>
   Le <em class="replaceable"><code>nombre</code></em> correspond au nombre
   de lignes supprimées. Notez que ce nombre peut être inférieur au nombre de
   lignes qui satisfont la <em class="replaceable"><code>condition</code></em>
   lorsque les lignes ont été supprimées via un trigger <code class="literal">BEFORE DELETE</code>.
   Si <em class="replaceable"><code>nombre</code></em>
   vaut 0, aucune ligne n'a été supprimée par cette requête (ce qui n'est pas considéré comme
   une erreur).
  </p><p>
   Si la commande <code class="command">DELETE</code> contient une clause
   <code class="literal">RETURNING</code>, le résultat sera similaire à celui d'une
   instruction <code class="command">SELECT</code> contenant les colonnes et les valeurs
   définies dans la liste <code class="literal">RETURNING</code>, à partir de la liste
   des lignes supprimées par la commande.
  </p></div><div class="refsect1" id="id-1.9.3.100.8"><h2>Notes</h2><p>
   <span class="productname">PostgreSQL</span> autorise les références à des colonnes
   d'autres tables dans la condition <code class="literal">WHERE</code> par la spécification des autres
   tables dans la clause <code class="literal">USING</code>. Par exemple, pour
   supprimer tous les films produits par un producteur donné :
   </p><pre class="programlisting">DELETE FROM films USING producteurs
  WHERE id_producteur = producteurs.id AND producteurs.nom = 'foo';
   </pre><p>

   Pour l'essentiel, une jointure est établie entre <code class="structname">films</code>
   et <code class="structname">producteurs</code> avec toutes les lignes jointes marquées pour
   suppression. Cette syntaxe n'est pas standard. Une façon plus standard de procéder
   consiste à utiliser une sous-selection :
   </p><pre class="programlisting">DELETE FROM films
  WHERE id_producteur IN (SELECT id FROM producteur WHERE nom = 'foo');
   </pre><p>
   Dans certains cas, la jointure est plus facile à écrire ou plus rapide à
   exécuter que la sous-sélection.
  </p></div><div class="refsect1" id="id-1.9.3.100.9"><h2>Exemples</h2><p>
   Supprimer tous les films qui ne sont pas des films musicaux :
   </p><pre class="programlisting">DELETE FROM films WHERE genre &lt;&gt; 'Comédie musicale';
   </pre><p>
  </p><p>
   Effacer toutes les lignes de la table <code class="literal">films</code> :
   </p><pre class="programlisting">DELETE FROM films;
   </pre><p>
  </p><p>
   Supprimer les tâches terminées tout en renvoyant le détail complet
   des lignes supprimées :
   </p><pre class="programlisting">DELETE FROM taches WHERE statut = 'DONE' RETURNING *;
   </pre><p>
  </p><p>
   Supprimer la ligne de <code class="structname">taches</code> sur lequel est
   positionné le curseur <code class="literal">c_taches</code> :
   </p><pre class="programlisting">
DELETE FROM taches WHERE CURRENT OF c_taches;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.100.10"><h2>Compatibilité</h2><p>
   Cette commande est conforme au standard SQL, à l'exception des clauses
   <code class="literal">USING</code> et <code class="literal">RETURNING</code>, qui sont
   des extensions de <span class="productname">PostgreSQL</span>, comme la
   possibilité d'utiliser la clause <code class="literal">WITH</code> avec
   <code class="command">DELETE</code>.
  </p></div><div class="refsect1" id="id-1.9.3.100.11"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-truncate.html" title="TRUNCATE"><span class="refentrytitle">TRUNCATE</span></a></span></div></div></div></body></html>