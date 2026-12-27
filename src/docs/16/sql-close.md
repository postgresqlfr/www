---
title: "CLOSE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CLOSE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-close.html">18</a> / <a href="../17/sql-close.html">17</a> / <strong>16</strong> / <a href="../15/sql-close.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-checkpoint.html" title="CHECKPOINT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-cluster.html" title="CLUSTER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CHECKPOINT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CLUSTER</td></tr></table></div><a id="SQL-CLOSE"></a><div class="titlepage"></div><a id="id-1.9.3.50.1" class="indexterm"></a><a id="id-1.9.3.50.2" class="indexterm"></a></div>

## <span class="refentrytitle">CLOSE</span>

<div class="pgContent"><p>CLOSE — Fermer un curseur</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CLOSE { <em class="replaceable"><code>nom</code></em> | ALL }
  </pre></div>

## Description { id="id-1.9.3.50.6" }

<div class="pgContent"><p>
   <code class="command">CLOSE</code> libère les ressources associées à un curseur ouvert.
   Une fois le curseur fermé, aucune opération n'est autorisée sur celui-ci. Un
   curseur doit être fermé lorsqu'il n'est plus nécessaire.
  </p><p>
   Tout curseur volatil ouvert (en anglais <code class="literal">non-holdable
   cursor</code>, soit un curseur qui ne perdure pas au-delà de la
   transaction qui l'a créé) est fermé implicitement lorsqu'une transaction est
   terminée avec <code class="command">COMMIT</code> ou <code class="command">ROLLBACK</code>. Un
   curseur persistant (en anglais <code class="literal">holdable cursor</code>, soit un
   curseur qui perdure au-delà de la transaction initiale) est implicitement
   fermé si la transaction qui l'a créé est annulée via
   <code class="command">ROLLBACK</code>. Si cette transaction est validée (avec succès),
   ce curseur reste ouvert jusqu'à ce qu'une commande <code class="command">CLOSE</code>
   explicite soit lancée ou jusqu'à la déconnexion du client.
  </p></div>

## Paramètres { id="id-1.9.3.50.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>name</code></em></span></dt><dd><p>
      Le nom du curseur ouvert à fermer.
     </p></dd><dt><span class="term"><code class="literal">ALL</code></span></dt><dd><p>
      Ferme tous les curseurs ouverts.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.50.8" }

<div class="pgContent"><p>
   <span class="productname">PostgreSQL</span> ne possède pas d'instruction explicite
   d'ouverture (<code class="command">OPEN</code>) de curseur ; un curseur est
   considéré ouvert à sa déclaration. Un curseur est déclaré à l'aide de
   l'instruction <a class="link" href="sql-declare.html" title="DECLARE"><code class="command">DECLARE</code></a>.
  </p><p>
   Vous pouvez voir tous les curseurs disponibles en exécutant une requête sur
   la vue système <a class="link" href="view-pg-cursors.html" title="54.6. pg_cursors"><code class="structname">pg_cursors</code></a>.
  </p><p>
   Si un curseur est fermé après un point de sauvegarde qui est annulé par la
   suite, la commande <code class="command">CLOSE</code> n'est pas annulée ;
   autrement dit, le curseur reste fermé.
  </p></div>

## Exemples { id="id-1.9.3.50.9" }

<div class="pgContent"><p>
   Fermer le curseur <code class="literal">liahona</code> :
   </p><pre class="programlisting">CLOSE liahona;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.50.10" }

<div class="pgContent"><p>
   <code class="command">CLOSE</code> est totalement conforme au standard SQL.
   <code class="command">CLOSE ALL</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.50.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-declare.html" title="DECLARE"><span class="refentrytitle">DECLARE</span></a>, <a class="xref" href="sql-fetch.html" title="FETCH"><span class="refentrytitle">FETCH</span></a>, <a class="xref" href="sql-move.html" title="MOVE"><span class="refentrytitle">MOVE</span></a></span></div>
