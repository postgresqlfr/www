---
title: "pg_controldata"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_controldata</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-pgcontroldata.html">18</a> / <strong>17</strong> / <a href="../16/app-pgcontroldata.html">16</a> / <a href="../15/app-pgcontroldata.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-pgchecksums.html" title="pg_checksums">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-server.html" title="Applications relatives au serveur PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-pgcreatesubscriber.html" title="pg_createsubscriber">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">pg_checksums</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">pg_createsubscriber</span></td></tr></table></div><a id="APP-PGCONTROLDATA"></a><div class="titlepage"></div><a id="id-1.9.5.6.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_controldata</span></span>

<div class="pgContent"><p>pg_controldata — afficher les informations de contrôle d'un groupe de bases de
   données <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.5.6.4.1"><code class="command">pg_controldata</code> [<em class="replaceable"><code>option</code></em>] [[ <code class="option">-D</code>  |   <code class="option">--pgdata</code> ]<em class="replaceable"><code>répertoire_données</code></em>]</p></div></div>

## Description { id="R1-APP-PGCONTROLDATA-1" }

<div class="pgContent"><p>
   <code class="command">pg_controldata</code> affiche les informations initialisées
   lors d'<code class="command">initdb</code>, telles que la version du catalogue. Il
   affiche aussi des informations sur le traitement des journaux de
   transactions et des checkpoints. Cette information, qui porte sur
   l'instance complète, n'est pas spécifique à une base de données.
  </p><p>
   Cet outil ne peut être lancé que par l'utilisateur qui a initialisé le
   groupe. En effet, il est nécessaire d'avoir le droit de lire le répertoire
   des données. Le répertoire des données peut être indiqué sur la ligne de
   commande ou à l'aide de la variable d'environnement <code class="envar">PGDATA</code>.
   Cet outil accepte les options <code class="option">-V</code> et
   <code class="option">--version</code>, qui affiche la version de
   <span class="application">pg_controldata</span> puis arrête l'application. Il
   accepte aussi les options <code class="option">-?</code> et <code class="option">--help</code>,
   qui affichent les arguments acceptés.
  </p></div>

## Environnement { id="id-1.9.5.6.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGDATA</code></span></dt><dd><p>
      Emplacement du répertoire de données par défaut
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Indique s'il faut utiliser les couleurs dans les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div></div>
