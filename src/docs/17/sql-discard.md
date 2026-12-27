---
title: "DISCARD"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DISCARD</span><div class="supported-versions">Supported Versions: <a href="../18/sql-discard.html">18</a> / <strong>17</strong> / <a href="../16/sql-discard.html">16</a> / <a href="../15/sql-discard.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-delete.html" title="DELETE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-do.html" title="DO">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DELETE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DO</td></tr></table></div><a id="SQL-DISCARD"></a><div class="titlepage"></div><a id="id-1.9.3.101.1" class="indexterm"></a></div>

## <span class="refentrytitle">DISCARD</span>

<div class="pgContent"><p>DISCARD — Annuler l'état de la session</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DISCARD { ALL | PLANS | SEQUENCES | TEMPORARY | TEMP }
  </pre></div>

## Description { id="id-1.9.3.101.5" }

<div class="pgContent"><p>
   <code class="command">DISCARD</code> libère les ressources internes associées avec une
   session de la base de données. Ces ressources sont normalement libérées à la
   fin de la session. Cette commande est intéressante pour réinitialiser l'état
   de la session partiellement ou complètement. Il existe plusieurs sous-commandes
   pour relâcher différents types de ressources. La variante <code class="command">DISCARD
    ALL</code> comprend toutes les autres, et réinitialise aussi un état
   supplémentaire.
  </p></div>

## Paramètres { id="id-1.9.3.101.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">PLANS</code></span></dt><dd><p>
      Supprime tous les plans de requête en cache, forçant une nouvelle planification
      la prochaine fois que la requête préparée est utilisée.
     </p></dd><dt><span class="term"><code class="literal">SEQUENCES</code></span></dt><dd><p>
      Supprime du cache l'état des séquences, ceci incluant les informations
      <code class="function">currval()</code>/<code class="function">lastval()</code> ainsi que
      toutes les valeurs préallouées des séquences, qui n'ont pas encore été
      renvoyées par <code class="function">nextval()</code>.
      (Voir <a class="xref" href="sql-createsequence.html" title="CREATE SEQUENCE"><span class="refentrytitle">CREATE SEQUENCE</span></a> pour une description des
      valeurs préallouées des séquences.)
     </p></dd><dt><span class="term"><code class="literal">TEMPORARY</code> or <code class="literal">TEMP</code></span></dt><dd><p>
      Supprime toutes les tables temporaires créées dans la session actuelle.
     </p></dd><dt><span class="term"><code class="literal">ALL</code></span></dt><dd><p>
      Libère les ressources temporaires associées à cette session et
      réinitialise une session à son état d'origine. Actuellement, ceci a
      le même effet que la séquence d'instructions suivantes :
      </p><pre class="programlisting">
CLOSE ALL;
SET SESSION AUTHORIZATION DEFAULT;
RESET ALL;
DEALLOCATE ALL;
UNLISTEN *;
SELECT pg_advisory_unlock_all();
DISCARD PLANS;
DISCARD TEMP;
DISCARD SEQUENCES;
      </pre><p>
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.101.7" }

<div class="pgContent"><p>
   <code class="command">DISCARD ALL</code> ne peut pas être utilisé dans un bloc de
   transaction.
  </p></div>

## Compatibilité { id="id-1.9.3.101.8" }

<div class="pgContent"><p>
   <code class="command">DISCARD</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>
