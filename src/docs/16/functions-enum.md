<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>9.10. Fonctions de support d'enum</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="functions-datetime.html" title="9.9. Fonctions et opérateurs pour date/heure" /><link rel="next" href="functions-geometry.html" title="9.11. Fonctions et opérateurs de géométrie" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions de support d'enum</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-datetime.html" title="9.9. Fonctions et opérateurs pour date/heure">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-geometry.html" title="9.11. Fonctions et opérateurs de géométrie">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.9. Fonctions et opérateurs pour date/heure </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.11. Fonctions et opérateurs de géométrie</td></tr></table></div><div class="sect1" id="FUNCTIONS-ENUM"><div class="titlepage"><div><div><h2 class="title" style="clear: both">9.10. Fonctions de support d'enum <a href="#FUNCTIONS-ENUM" class="id_link">#</a></h2></div></div></div><p>
  Pour les types enum (décrites dans <a class="xref" href="datatype-enum.html" title="8.7. Types énumération">Section 8.7</a>), il
  existe différentes fonctions permettant une programmation propre sans
  codage en dur de valeurs particulières d'un type enum. Elles sont listées
  dans <a class="xref" href="functions-enum.html#FUNCTIONS-ENUM-TABLE" title="Tableau 9.35. Fonctions de support des enum">Tableau 9.35</a>. Les exemples supposent un type
  enum créé ainsi :

  </p><pre class="programlisting">
CREATE TYPE rainbow AS ENUM ('red', 'orange', 'yellow', 'green', 'blue', 'purple');
  </pre><p>

 </p><div class="table" id="FUNCTIONS-ENUM-TABLE"><p class="title"><strong>Tableau 9.35. Fonctions de support des enum</strong></p><div class="table-contents"><table class="table" summary="Fonctions de support des enum" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction
      </p>
      <p>
       Description
      </p>
      <p>
       Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.16.3.2.2.1.1.1.1" class="indexterm"></a>
       <code class="function">enum_first</code> ( <code class="type">anyenum</code> )
       → <code class="returnvalue">anyenum</code>
      </p>
      <p>
       Renvoie la première valeur d'un type enum en entrée.
      </p>
      <p>
       <code class="literal">enum_first(null::rainbow)</code>
       → <code class="returnvalue">red</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.16.3.2.2.2.1.1.1" class="indexterm"></a>
       <code class="function">enum_last</code> ( <code class="type">anyenum</code> )
       → <code class="returnvalue">anyenum</code>
      </p>
      <p>
       Renvoie la dernière valeur d'un type enum en entrée.
      </p>
      <p>
       <code class="literal">enum_last(null::rainbow)</code>
       → <code class="returnvalue">purple</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.16.3.2.2.3.1.1.1" class="indexterm"></a>
       <code class="function">enum_range</code> ( <code class="type">anyenum</code> )
       → <code class="returnvalue">anyarray</code>
      </p>
      <p>
       Renvoie toutes les valeurs du type enum en entrée dans un tableau trié.
      </p>
      <p>
       <code class="literal">enum_range(null::rainbow)</code>
       → <code class="returnvalue">{red,orange,yellow,​green,blue,purple}</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <code class="function">enum_range</code> ( <code class="type">anyenum</code>, <code class="type">anyenum</code> )
       → <code class="returnvalue">anyarray</code>
      </p>
      <p>
       Renvoie l'intervalle entre deux valeurs enum données, comme un tableau
       trié. Les valeurs doivent être dans le même type enum. Si le premier
       paramètre est NULL, le résultat commencera avec la première valeur du
       type enum. Si le second paramètre est NULL, le résultat se terminera
       avec la dernière valeur du type enum.
      </p>
      <p>
       <code class="literal">enum_range('orange'::rainbow, 'green'::rainbow)</code>
       → <code class="returnvalue">{orange,yellow,green}</code>
      </p>
      <p>
       <code class="literal">enum_range(NULL, 'green'::rainbow)</code>
       → <code class="returnvalue">{red,orange,​yellow,green}</code>
      </p>
      <p>
       <code class="literal">enum_range('orange'::rainbow, NULL)</code>
       → <code class="returnvalue">{orange,yellow,green,​blue,purple}</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
  Notez que, sauf pour la forme de <code class="function">enum_range</code> à deux
  arguments, ces fonctions ignorent la valeur spécifique fournie. Seul
  importe le type de donnée déclaré. Peut être fourni soit NULL soit une
  valeur spécifique du type de données déclaré, avec le même résultat. Il
  est plus fréquent d'appliquer ces fonctions à une colonne d'une table ou à
  un argument d'une fonction qu'un nom de type codé en dur, comme utilisé
  dans les exemples.
 </p></div></div></body></html>