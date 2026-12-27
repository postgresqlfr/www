---
title: "DROP EVENT TRIGGER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP EVENT TRIGGER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropeventtrigger.html">18</a> / <strong>17</strong> / <a href="../16/sql-dropeventtrigger.html">16</a> / <a href="../15/sql-dropeventtrigger.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropdomain.html" title="DROP DOMAIN">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropextension.html" title="DROP EXTENSION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP DOMAIN </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP EXTENSION</td></tr></table></div><a id="SQL-DROPEVENTTRIGGER"></a><div class="titlepage"></div><a id="id-1.9.3.110.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP EVENT TRIGGER</span>

<div class="pgContent"><p>DROP EVENT TRIGGER — supprimer un trigger sur événement</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP EVENT TRIGGER [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.110.5" }

<div class="pgContent"><p>
   <code class="command">DROP EVENT TRIGGER</code> supprime un trigger sur événement
   existant. Pour exécuter cette commande, l'utilisateur courant doit être le
   propriétaire du trigger sur événement.
  </p></div>

## Paramètres { id="id-1.9.3.110.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne renvoie pas d'erreur si le trigger sur événement n'existe pas. Un
      message d'avertissement est renvoyé dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>name</code></em></span></dt><dd><p>
      Le nom d'un trigger sur événement à supprimer.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets qui dépendent de ce trigger, ainsi
      que tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse de supprimer le trigger si des objets dependent de lui. C'est le
      comportement par défaut.
     </p></dd></dl></div></div>

## Exemples { id="SQL-DROPEVENTTRIGGER-EXAMPLES" }

<div class="pgContent"><p>
   Supprimer le trigger <code class="literal">balance</code> :

   </p><pre class="programlisting">
DROP EVENT TRIGGER balance;
   </pre></div>

## Compatibilité { id="SQL-DROPEVENTTRIGGER-COMPATIBILITY" }

<div class="pgContent"><p>
   Il n'existe pas de commande <code class="command">DROP EVENT TRIGGER</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.110.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createeventtrigger.html" title="CREATE EVENT TRIGGER"><span class="refentrytitle">CREATE EVENT TRIGGER</span></a>, <a class="xref" href="sql-altereventtrigger.html" title="ALTER EVENT TRIGGER"><span class="refentrytitle">ALTER EVENT TRIGGER</span></a></span></div>
