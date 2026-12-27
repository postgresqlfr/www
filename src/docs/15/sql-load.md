---
title: "LOAD"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">LOAD</span><div class="supported-versions">Supported Versions: <a href="../18/sql-load.html">18</a> / <a href="../17/sql-load.html">17</a> / <a href="../16/sql-load.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-listen.html" title="LISTEN">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-lock.html" title="LOCK">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">LISTEN </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> LOCK</td></tr></table></div><a id="SQL-LOAD"></a><div class="titlepage"></div><a id="id-1.9.3.154.1" class="indexterm"></a></div>

## <span class="refentrytitle">LOAD</span>

<div class="pgContent"><p>LOAD — Charger une bibliothèque partagée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">LOAD '<em class="replaceable"><code>fichier</code></em>'
  </pre></div>

## Description { id="SQL-LOAD-DESCRIPTION" }

<div class="pgContent"><p>
   Cette commande charge une bibliothèque partagée dans l'espace d'adressage de
   <span class="productname">PostgreSQL</span>. Si le fichier a déjà été chargé, la
   commande ne fait rien. Les fichiers des bibliothèques partagées contenant
   des fonctions C sont automatiquement chargés à chaque fois qu'une de leur
   fonctions est appelée. Du coup, un appel explicite à <code class="command">LOAD</code>
   est habituellement seulement nécessaire pour charger une bibliothèque qui
   modifie le comportement du serveur via des <span class="quote">« <span class="quote">points d'accroche</span> »</span>
   plutôt qu'en fournissant un ensemble de fonctions.
  </p><p>
   Le nom du fichier de la bibliothèque est typiquement donné sous la forme
   d'un simple nom de fichier, qui est cherché dans le chemin de recherches
   des bibliothèques du serveur (configuré avec <a class="xref" href="runtime-config-client.html#GUC-DYNAMIC-LIBRARY-PATH">dynamic_library_path</a>). Il peut aussi être donné sous la
   forme d'un nom complet. Quelque soit le cas, l'extension du nom de fichier
   pour les bibliothèques partagées de la plateforme peut être omise. Voir
   <a class="xref" href="xfunc-c.html#XFUNC-C-DYNLOAD" title="38.10.1. Chargement dynamique">Section 38.10.1</a> pour plus d'informations sur ce sujet.
  </p><a id="id-1.9.3.154.5.4" class="indexterm"></a><p>
   Les utilisateurs normaux peuvent seulement utiliser <code class="command">LOAD</code>
   avec des bibliothèques situées dans <code class="filename">$libdir/plugins/</code>
    --  le <em class="replaceable"><code>nom_fichier</code></em> indiqué
   doit commencer avec cette chaîne exacte. (Il est de la responsabilité de
   l'administrateur de bases de données de s'assurer que seules des bibliothèques
   <span class="quote">« <span class="quote">sûres</span> »</span> y sont installées.)
  </p></div>

## Compatibilité { id="SQL-LOAD-COMPAT" }

<div class="pgContent"><p>
   <code class="command">LOAD</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.154.7" }

<div class="pgContent"><p>
   <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>
  </p></div>
