---
title: "DEALLOCATE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DEALLOCATE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-deallocate.html">18</a> / <a href="../17/sql-deallocate.html">17</a> / <strong>16</strong> / <a href="../15/sql-deallocate.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createview.html" title="CREATE VIEW">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-declare.html" title="DECLARE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE VIEW </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DECLARE</td></tr></table></div><a id="SQL-DEALLOCATE"></a><div class="titlepage"></div><a id="id-1.9.3.98.1" class="indexterm"></a><a id="id-1.9.3.98.2" class="indexterm"></a></div>

## <span class="refentrytitle">DEALLOCATE</span>

<div class="pgContent"><p>DEALLOCATE — Désaffecter (libérer) une instruction préparée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DEALLOCATE [ PREPARE ] { <em class="replaceable"><code>nom</code></em> | ALL }
  </pre></div>

## Description { id="id-1.9.3.98.6" }

<div class="pgContent"><p>
   <code class="command">DEALLOCATE</code> est utilisé pour désaffecter une instruction SQL
   préparée précédemment. Une instruction préparée qui n'est pas explicitement
   libérée l'est automatiquement en fin de session.
  </p><p>
   Pour plus d'informations sur les instructions préparées,
   voir <a class="xref" href="sql-prepare.html" title="PREPARE"><span class="refentrytitle">PREPARE</span></a>.
  </p></div>

## Paramètres { id="id-1.9.3.98.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">PREPARE</code></span></dt><dd><p>
      Mot clé ignoré.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de l'instruction préparée à désaffecter.
     </p></dd><dt><span class="term"><code class="literal">ALL</code></span></dt><dd><p>
      Désaffecte toutes les instructions préparées.
     </p></dd></dl></div></div>

## Compatibilité { id="id-1.9.3.98.8" }

<div class="pgContent"><p>
   Le standard SQL inclut une instruction <code class="command">DEALLOCATE</code> qui
   n'est utilisée que pour le SQL imbriqué.
  </p></div>

## Voir aussi { id="id-1.9.3.98.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-execute.html" title="EXECUTE"><span class="refentrytitle">EXECUTE</span></a>, <a class="xref" href="sql-prepare.html" title="PREPARE"><span class="refentrytitle">PREPARE</span></a></span></div>
