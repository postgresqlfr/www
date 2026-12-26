<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>MOVE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-merge.html" title="MERGE" /><link rel="next" href="sql-notify.html" title="NOTIFY" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">MOVE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-merge.html" title="MERGE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-notify.html" title="NOTIFY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">MERGE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> NOTIFY</td></tr></table></div><div class="refentry" id="SQL-MOVE"><div class="titlepage"></div><a id="id-1.9.3.157.1" class="indexterm"></a><a id="id-1.9.3.157.2" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">MOVE</span></h2><p>MOVE — positionner un curseur</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">MOVE [ <em class="replaceable"><code>direction</code></em> ] [ FROM | IN ] <em class="replaceable"><code>nom_curseur</code></em>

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
  </pre></div><div class="refsect1" id="id-1.9.3.157.6"><h2>Description</h2><p>
   <code class="command">MOVE</code> repositionne un curseur sans retourner de donnée.
   <code class="command">MOVE</code> fonctionne exactement comme la commande
   <code class="command">FETCH</code> à la différence que <code class="command">MOVE</code> ne fait
   que positionner le curseur et ne retourne aucune ligne.
  </p><p>
   Les paramètres de la commande <code class="command">MOVE</code> sont identiques à ceux
   de la commande <code class="command">FETCH</code>.
   <a class="xref" href="sql-fetch.html" title="FETCH"><span class="refentrytitle">FETCH</span></a> contient les détails de
   syntaxe et d'utilisation.
  </p></div><div class="refsect1" id="id-1.9.3.157.7"><h2>Sortie</h2><p>
   En cas de réussite, une commande <code class="command">MOVE</code> retourne une
   balise de commande de la forme
   </p><pre class="screen">MOVE <em class="replaceable"><code>compteur</code></em>
   </pre><p>
   <em class="replaceable"><code>compteur</code></em> est le nombre de
   lignes qu'une commande <code class="command">FETCH</code> avec les mêmes paramètres
   aurait renvoyée (éventuellement zéro).
  </p></div><div class="refsect1" id="id-1.9.3.157.8"><h2>Exemples</h2><pre class="programlisting">BEGIN WORK;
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
  </pre></div><div class="refsect1" id="id-1.9.3.157.9"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">MOVE</code> dans le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.157.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-close.html" title="CLOSE"><span class="refentrytitle">CLOSE</span></a>, <a class="xref" href="sql-declare.html" title="DECLARE"><span class="refentrytitle">DECLARE</span></a>, <a class="xref" href="sql-fetch.html" title="FETCH"><span class="refentrytitle">FETCH</span></a></span></div></div></div></body></html>