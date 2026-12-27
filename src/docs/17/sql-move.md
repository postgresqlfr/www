---
title: "MOVE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">MOVE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-move.html">18</a> / <strong>17</strong> / <a href="../16/sql-move.html">16</a> / <a href="../15/sql-move.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-merge.html" title="MERGE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-notify.html" title="NOTIFY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">MERGE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> NOTIFY</td></tr></table></div><a id="SQL-MOVE"></a><div class="titlepage"></div><a id="id-1.9.3.157.1" class="indexterm"></a><a id="id-1.9.3.157.2" class="indexterm"></a></div>

## <span class="refentrytitle">MOVE</span>

<div class="pgContent"><p>MOVE — positionner un curseur</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">MOVE [ <em class="replaceable"><code>direction</code></em> ] [ FROM | IN ] <em class="replaceable"><code>nom_curseur</code></em>

<span class="phrase">où <em class="replaceable"><code>direction</code></em> fait partie
de :</span>

    NEXT
    PRIOR
    FIRST
    LAST
    ABSOLUTE <em class="replaceable"><code>nombre</code></em>
    RELATIVE <em class="replaceable"><code>nombre</code></em>
    <em class="replaceable"><code>nombre</code></em>
    ALL
    FORWARD
    FORWARD <em class="replaceable"><code>nombre</code></em>
    FORWARD ALL
    BACKWARD
    BACKWARD <em class="replaceable"><code>nombre</code></em>
    BACKWARD ALL
  </pre></div>

## Description { id="id-1.9.3.157.6" }

<div class="pgContent"><p>
   <code class="command">MOVE</code> repositionne un curseur sans retourner de donnée.
   <code class="command">MOVE</code> fonctionne exactement comme la commande
   <code class="command">FETCH</code> à la différence que <code class="command">MOVE</code> ne fait
   que positionner le curseur et ne retourne aucune ligne.
  </p><p>
   Les paramètres de la commande <code class="command">MOVE</code> sont identiques à ceux
   de la commande <code class="command">FETCH</code>.
   <a class="xref" href="sql-fetch.html" title="FETCH"><span class="refentrytitle">FETCH</span></a> contient les détails de
   syntaxe et d'utilisation.
  </p></div>

## Sortie { id="id-1.9.3.157.7" }

<div class="pgContent"><p>
   En cas de réussite, une commande <code class="command">MOVE</code> retourne une
   balise de commande de la forme
   </p><pre class="screen">MOVE <em class="replaceable"><code>compteur</code></em>
   </pre><p>
   <em class="replaceable"><code>compteur</code></em> est le nombre de
   lignes qu'une commande <code class="command">FETCH</code> avec les mêmes paramètres
   aurait renvoyée (éventuellement zéro).
  </p></div>

## Exemples { id="id-1.9.3.157.8" }

<div class="pgContent"><pre class="programlisting">BEGIN WORK;
DECLARE liahona CURSOR FOR SELECT * FROM films;

-- Saute les 5 premières lignes :
MOVE FORWARD 5 IN liahona;
MOVE 5

-- Récupère la 6ème ligne à partir du curseur liahona :
FETCH 1 FROM liahona;
 code  | titre  | did | date_prod  | genre  |  longueur
-------+--------+-----+------------+--------+-----------
 P_303 | 48 Hrs | 103 | 1982-10-22 | Action | 01:37
(1 row)

-- Ferme le curseur liahona et termine la transaction :
CLOSE liahona;
COMMIT WORK;
  </pre></div>

## Compatibilité { id="id-1.9.3.157.9" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">MOVE</code> dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.157.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-close.html" title="CLOSE"><span class="refentrytitle">CLOSE</span></a>, <a class="xref" href="sql-declare.html" title="DECLARE"><span class="refentrytitle">DECLARE</span></a>, <a class="xref" href="sql-fetch.html" title="FETCH"><span class="refentrytitle">FETCH</span></a></span></div>
