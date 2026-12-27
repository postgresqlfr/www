---
title: "CALL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CALL</span><div class="supported-versions">Supported Versions: <a href="../18/sql-call.html">18</a> / <strong>17</strong> / <a href="../16/sql-call.html">16</a> / <a href="../15/sql-call.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-begin.html" title="BEGIN">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-checkpoint.html" title="CHECKPOINT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">BEGIN </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> CHECKPOINT</td></tr></table></div><a id="SQL-CALL"></a><div class="titlepage"></div><a id="id-1.9.3.48.1" class="indexterm"></a></div>

## <span class="refentrytitle">CALL</span>

<div class="pgContent"><p>CALL — Exécuter une procédure</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CALL <em class="replaceable"><code>nom</code></em> ( [ <em class="replaceable"><code>argument</code></em> ] [, ...] )
  </pre></div>

## Description { id="id-1.9.3.48.5" }

<div class="pgContent"><p>
   <code class="command">CALL</code> exécute une procédure.
  </p><p>
   Si la procédure a des arguments en sortie, alors une ligne de résultat sera
   retournée, contenant les valeurs de ces paramètres.
  </p></div>

## Paramètres { id="id-1.9.3.48.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom (potentiellement qualifié du schéma) de la procédure.
     </p></dd><dt><span class="term"><em class="replaceable"><code>argument</code></em></span></dt><dd><p>
      Un argument en entrée pour l'appel de la procédure.
     </p><p>
      Les arguments peuvent inclure des noms de paramètres, en utilisant la
      syntaxe <code class="literal"><em class="replaceable"><code>nom</code></em> =&gt;
      <em class="replaceable"><code>valeur</code></em></code>. Ceci
      fonctionne de la même façon que des appels de fonctions ordinaires ;
      voir <a class="xref" href="sql-syntax-calling-funcs.html" title="4.3. Fonctions appelantes">Section 4.3</a> pour les détails.
     </p><p>
      Les arguments doivent être fournis pour tous les paramètres de la
      procédure qui n'ont pas de valeurs par défaut, y compris pour les
      paramètres <code class="literal">OUT</code>. Néanmoins, les arguments correspondant
      aux paramètres <code class="literal">OUT</code> ne sont pas évalués, donc il est
      habituel de simplement écrire <code class="literal">NULL</code> pour eux. (Écrire
      autre chose pour un paramètre <code class="literal">OUT</code> pourrait causer des
      problèmes de compatibilité avec les prochaines versions de
      <span class="productname">PostgreSQL</span>.)
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.48.7" }

<div class="pgContent"><p>
   L'utilisateur doit avoir le droit <code class="literal">EXECUTE</code> sur la procédure
   pour être autorisé à l'exécuter.
  </p><p>
   Pour appeler une fonction (pas une procédure), utilisez
   <code class="command">SELECT</code> à la place.
  </p><p>
   Si <code class="command">CALL</code> est exécuté dans un bloc de transaction, alors la
   procédure appelée ne peut pas exécuter d'ordre de contrôle de transaction.
   Les ordres de contrôle de transaction ne sont autorisés que si
   <code class="command">CALL</code> est exécuté dans sa propre transaction.
  </p><p>
   <span class="application">PL/pgSQL</span> gère différemment des paramètres en
   sortie dans les commandes <code class="command">CALL</code> ; voir <a class="xref" href="plpgsql-control-structures.html#PLPGSQL-STATEMENTS-CALLING-PROCEDURE" title="41.6.3. Appeler une procédure">Section 41.6.3</a>.
  </p></div>

## Exemples { id="id-1.9.3.48.8" }

<div class="pgContent"><pre class="programlisting">
CALL faire_maintenance_bd();
  </pre></div>

## Compatibilité { id="id-1.9.3.48.9" }

<div class="pgContent"><p>
   <code class="command">CALL</code> est conforme au standard SQL, sauf pour la gestion
   des paramètres en sortie. Le standard dit que les utilisateurs devraient
   écrire des variables pour recevoir les valeurs des paramètres en sortie.
  </p></div>

## Voir aussi { id="id-1.9.3.48.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createprocedure.html" title="CREATE PROCEDURE"><span class="refentrytitle">CREATE PROCEDURE</span></a></span></div>
