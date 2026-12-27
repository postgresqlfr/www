---
title: "ALTER EVENT TRIGGER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER EVENT TRIGGER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altereventtrigger.html">18</a> / <strong>17</strong> / <a href="../16/sql-altereventtrigger.html">16</a> / <a href="../15/sql-altereventtrigger.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterdomain.html" title="ALTER DOMAIN">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterextension.html" title="ALTER EXTENSION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER DOMAIN </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER EXTENSION</td></tr></table></div><a id="SQL-ALTEREVENTTRIGGER"></a><div class="titlepage"></div><a id="id-1.9.3.10.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER EVENT TRIGGER</span>

<div class="pgContent"><p>ALTER EVENT TRIGGER — modifier la définition d'un trigger sur un événement</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER EVENT TRIGGER <em class="replaceable"><code>nom</code></em> DISABLE
ALTER EVENT TRIGGER <em class="replaceable"><code>nom</code></em> ENABLE [ REPLICA | ALWAYS ]
ALTER EVENT TRIGGER <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER EVENT TRIGGER <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
  </pre></div>

## Description { id="id-1.9.3.10.5" }

<div class="pgContent"><p>
   <code class="command">ALTER EVENT TRIGGER</code> modifie les propriétés d'un trigger
   sur événement existant.
  </p><p>
   Vous devez être superutilisateur pour modifier un trigger sur événement.
  </p></div>

## Paramètres { id="id-1.9.3.10.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'un trigger existant à modifier.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nom d'utilisateur du nouveau propriétaire du trigger sur événement.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom du trigger sur événement.
     </p></dd><dt><span class="term"><code class="literal">DISABLE</code>/<code class="literal">ENABLE [ REPLICA | ALWAYS ]</code></span></dt><dd><p>
      Ces formes configurent le déclenchement des triggers sur événement. Un
      trigger désactivé est toujours connu du système mais il n'est pas exécuté
      si un événement intervient. Voir aussi <a class="xref" href="runtime-config-client.html#GUC-SESSION-REPLICATION-ROLE">session_replication_role</a>.
     </p></dd></dl></div></div>

## Compatibilité { id="SQL-ALTERVENTTRIGGER-COMPATIBILITY" }

<div class="pgContent"><p>
   Il n'existe pas de commande <code class="command">ALTER EVENT TRIGGER</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.10.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createeventtrigger.html" title="CREATE EVENT TRIGGER"><span class="refentrytitle">CREATE EVENT TRIGGER</span></a>, <a class="xref" href="sql-dropeventtrigger.html" title="DROP EVENT TRIGGER"><span class="refentrytitle">DROP EVENT TRIGGER</span></a></span></div>
