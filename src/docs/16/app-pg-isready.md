---
title: "pg_isready"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_isready</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-pg-isready.html">18</a> / <a href="../17/app-pg-isready.html">17</a> / <strong>16</strong> / <a href="../15/app-pg-isready.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-pg-dumpall.html" title="pg_dumpall">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-client.html" title="Applications client de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-pgreceivewal.html" title="pg_receivewal">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">pg_dumpall</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">pg_receivewal</span></td></tr></table></div><a id="APP-PG-ISREADY"></a><div class="titlepage"></div><a id="id-1.9.4.15.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_isready</span></span>

<div class="pgContent"><p>pg_isready — vérifier le statut de connexion d'un serveur
   <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.15.4.1"><code class="command">pg_isready</code> [<em class="replaceable"><code>option-connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...]</p></div></div>

## Description { id="APP-PG-ISREADY-DESCRIPTION" }

<div class="pgContent"><p>
   <span class="application">pg_isready</span> est un outil qui vérifie le statut de
   connexion d'un serveur <span class="productname">PostgreSQL</span>. Le code de
   sortie indique le résultat de la vérification.
  </p></div>

## Options { id="APP-PG-ISREADY-OPTIONS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-d <em class="replaceable"><code>nom_base</code></em></code><br /></span><span class="term"><code class="option">--dbname=<em class="replaceable"><code>nom_base</code></em></code></span></dt><dd><p>
      Indique le nom de la base de données de connexion. Ce nom de base peut
      être remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="34.1.1. Chaînes de connexion">chaîne de
       connexion</a>. Dans ce cas, les paramètres de la chaîne de connexion
      surchargeront toutes les options en ligne de commande conflictuelles.
     </p></dd><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
      Spécifie le nom d'hôte de la machine sur laquelle le serveur de bases de
      données est exécuté. Si la valeur commence par une barre oblique (/),
      elle est utilisée comme répertoire pour le socket de domaine Unix.
     </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
      Spécifie le port TCP ou l'extension du fichier local de socket de
      domaine Unix sur lequel le serveur écoute les connexions. La valeur par
      défaut est fournie par la variable d'environnement
      <code class="envar">PGPORT</code>, si elle est initialisée. Dans le cas contraire,
      il s'agit de la valeur fournie à la compilation, habituellement 5432.
     </p></dd><dt><span class="term"><code class="option">-q</code><br /></span><span class="term"><code class="option">--quiet</code></span></dt><dd><p>
      N'affiche pas de message de statut. Ceci est utile pour son utilisation
      dans un script.
     </p></dd><dt><span class="term"><code class="option">-t <em class="replaceable"><code>secondes</code></em></code><br /></span><span class="term"><code class="option">--timeout=<em class="replaceable"><code>secondes</code></em></code></span></dt><dd><p>
      Le nombre maximum de secondes à attendre lors d'une tentative de
      connexion et que le serveur ne répond pas. Le configurer à 0 désactive
      l'attente. Par défaut, la valeur est de trois secondes.
     </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nom_utilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nom_utilisateur</code></em></code></span></dt><dd><p>
      Se connecter à la base en tant que l'utilisateur <em class="replaceable"><code>nom_utilisateur</code></em> à la place du défaut.
     </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
      Affiche la version de <span class="application">pg_isready</span>, puis
      quitte.
     </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
      Affiche l'aide sur les arguments en ligne de commande de
      <span class="application">pg_isready</span>, puis quitte.
     </p></dd></dl></div></div>

## Code de sortie { id="id-1.9.4.15.7" }

<div class="pgContent"><p>
   <span class="application">pg_isready</span> renvoie <code class="literal">0</code> au shell
   si le serveur accepte normalement les connexions, <code class="literal">1</code> si
   le serveur rejette les connexions (par exemple lors du démarrage),
   <code class="literal">2</code> s'il n'y a pas de réponse une fois passé le délai
   d'attente et <code class="literal">3</code> si aucune tentative n'a eu lieu (par
   exemple à cause de paramètres invalides).
  </p></div>

## Environnement { id="id-1.9.4.15.8" }

<div class="pgContent"><p>
   <code class="command">pg_isready</code>, comme la majorité des outils
   <span class="productname">PostgreSQL</span>, utilise les variables
   d'environnement supportées par <span class="application">libpq</span> (voir <a class="xref" href="libpq-envars.html" title="34.15. Variables d'environnement">Section 34.15</a>).
  </p><p>
   La variable d'environnement <code class="envar">PG_COLOR</code> indique s'il faut
   utiliser les couleurs dans les messages de diagnostic. Les valeurs
   possibles sont <code class="literal">always</code>, <code class="literal">auto</code>,
   <code class="literal">never</code>.
  </p></div>

## Notes { id="APP-PG-ISREADY-NOTES" }

<div class="pgContent"><p>
   Il n'est pas nécessaire de fournir un nom d'utilisateur, un mot de passe ou
   une base de données valides pour obtenir le statut du serveur. Néanmoins,
   si des valeurs incorrectes sont fournies, le serveur tracera une tentative
   échouée de connexion.
  </p></div>

## Exemples { id="APP-PG-ISREADY-EXAMPLES" }

<div class="pgContent"><p>
   Usage standard :
   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_isready</code></strong>
<code class="computeroutput">/tmp:5432 - accepting connections</code>
<code class="prompt">$</code> <strong class="userinput"><code>echo $?</code></strong>
<code class="computeroutput">0</code>
   </pre><p>
  </p><p>
   Exécuter avec les paramètres de connexion vers une instance
   <span class="productname">PostgreSQL</span> en cours de démarrage :
   </p><pre class="screen">
<code class="prompt">$ </code><strong class="userinput"><code>pg_isready -h localhost -p 5433</code></strong>
<code class="computeroutput">localhost:5433 - rejecting connections</code>
<code class="prompt">$</code> <strong class="userinput"><code>echo $?</code></strong>
<code class="computeroutput">1</code>
   </pre><p>
  </p><p>
   Exécuter avec les paramètres de connexion vers une instance
   <span class="productname">PostgreSQL</span> qui ne répond pas :
   </p><pre class="screen">
<code class="prompt">$ </code><strong class="userinput"><code>pg_isready -h someremotehost</code></strong>
<code class="computeroutput">someremotehost:5432 - no response</code>
<code class="prompt">$</code> <strong class="userinput"><code>echo $?</code></strong>
<code class="computeroutput">2</code>
   </pre><p>
  </p></div>
