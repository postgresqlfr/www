---
title: "EXECUTE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">EXECUTE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-execute.html">18</a> / <a href="../17/sql-execute.html">17</a> / <a href="../16/sql-execute.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-end.html" title="END">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-explain.html" title="EXPLAIN">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">END </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> EXPLAIN</td></tr></table></div><a id="SQL-EXECUTE"></a><div class="titlepage"></div><a id="id-1.9.3.147.1" class="indexterm"></a><a id="id-1.9.3.147.2" class="indexterm"></a></div>

## <span class="refentrytitle">EXECUTE</span>

<div class="pgContent"><p>EXECUTE — Exécuter une instruction préparée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">EXECUTE <em class="replaceable"><code>nom</code></em> [ (<em class="replaceable"><code>paramètre</code></em> [, ...] ) ]
  </pre></div>

## Description { id="id-1.9.3.147.6" }

<div class="pgContent"><p>
   <code class="command">EXECUTE</code> est utilisé pour exécuter une instruction préparée
   au préalable. Comme les instructions préparées existent seulement pour la
   durée d'une session, l'instruction préparée doit avoir été créée par une
   instruction <code class="command">PREPARE</code> exécutée plus tôt dans la session
   en cours.
  </p><p>
   Si l'instruction <code class="command">PREPARE</code> qui crée l'instruction est
   appelée avec des paramètres, un ensemble compatible de paramètres doit être
   passé à l'instruction <code class="command">EXECUTE</code>, sinon une erreur est
   levée. Contrairement aux fonctions, les instructions préparées ne
   sont pas surchargées en fonction de leur type ou du nombre de leurs
   paramètres ; le nom d'une instruction préparée doit être unique au sein
   d'une session.
  </p><p>
   Pour plus d'informations sur la création et sur l'utilisation des
   instructions préparées, voir
   <a class="xref" href="sql-prepare.html" title="PREPARE"><span class="refentrytitle">PREPARE</span></a>.
  </p></div>

## Paramètres { id="id-1.9.3.147.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de l'instruction préparée à exécuter.
     </p></dd><dt><span class="term"><em class="replaceable"><code>paramètre</code></em></span></dt><dd><p>
      La valeur réelle du paramètre d'une instruction préparée. Ce paramètre doit
      être une expression ramenant une valeur dont le type est compatible avec
      celui spécifié pour ce paramètre positionnel dans la
      commande <code class="command">PREPARE</code> qui a créé l'instruction préparée.
     </p></dd></dl></div></div>

## Sorties { id="id-1.9.3.147.8" }

<div class="pgContent"><p>
   La sortie renvoyée par la commande <code class="command">EXECUTE</code> est celle de
   l'instruction préparée, et non celle de la commande <code class="literal">EXECUTE</code>.
  </p></div>

## Exemples { id="id-1.9.3.147.9" }

<div class="pgContent"><p>
   Des exemples sont donnés dans la section
   <a class="xref" href="sql-prepare.html#SQL-PREPARE-EXAMPLES" title="Exemples">Exemples</a> de la
   documentation de <a class="xref" href="sql-prepare.html" title="PREPARE"><span class="refentrytitle">PREPARE</span></a>.
  </p></div>

## Compatibilité { id="id-1.9.3.147.10" }

<div class="pgContent"><p>
   Le standard SQL inclut une instruction <code class="command">EXECUTE</code> qui n'est
   utilisée que dans le SQL embarqué. La syntaxe utilisée par cette version de l'instruction
   <code class="command">EXECUTE</code> diffère quelque peu.
  </p></div>

## Voir aussi { id="id-1.9.3.147.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-deallocate.html" title="DEALLOCATE"><span class="refentrytitle">DEALLOCATE</span></a>, <a class="xref" href="sql-prepare.html" title="PREPARE"><span class="refentrytitle">PREPARE</span></a></span></div>
