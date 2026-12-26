<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>clusterdb</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="reference-client.html" title="Applications client de PostgreSQL" /><link rel="next" href="app-createdb.html" title="createdb" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">clusterdb</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="reference-client.html" title="Applications client de PostgreSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-client.html" title="Applications client de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-createdb.html" title="createdb">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Applications client de PostgreSQL </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">createdb</span></td></tr></table></div><div class="refentry" id="APP-CLUSTERDB"><div class="titlepage"></div><a id="id-1.9.4.3.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle"><span class="application">clusterdb</span></span></h2><p>clusterdb — Grouper une base de données
   <span class="productname">PostgreSQL</span></p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><div class="cmdsynopsis"><p id="id-1.9.4.3.4.1"><code class="command">clusterdb</code> [<em class="replaceable"><code>connection-option</code></em>...] [ <code class="option">--verbose</code>  |   <code class="option">-v</code> ]  
    [
       <code class="option">--table</code>  |   <code class="option">-t</code>  
     <em class="replaceable"><code>table</code></em>
    ]
   ...  [<em class="replaceable"><code>nom_base</code></em>]</p></div><div class="cmdsynopsis"><p id="id-1.9.4.3.4.2"><code class="command">clusterdb</code> [<em class="replaceable"><code>connection-option</code></em>...] [ <code class="option">--verbose</code>  |   <code class="option">-v</code> ]   <code class="option">--all</code>  |   <code class="option">-a</code>  </p></div></div><div class="refsect1" id="id-1.9.4.3.5"><h2>Description</h2><p>
   <span class="application">clusterdb</span> est un outil de tri de tables au sein
   d'une base de données <span class="productname">PostgreSQL</span>. Il trouve les
   tables précédemment triées et les trie à nouveau sur l'index utilisé lors du
   tri initial. Les tables qui n'ont jamais été triées ne sont pas affectées.
  </p><p>
   <span class="application">clusterdb</span> est un enrobage de la commande SQL <a class="xref" href="sql-cluster.html" title="CLUSTER"><span class="refentrytitle">CLUSTER</span></a>. Il n'y a pas de différence réelle entre le tri d'une
   base par cet outil ou par d'autres méthodes d'accès au serveur.
  </p></div><div class="refsect1" id="id-1.9.4.3.6"><h2>Options</h2><p>
   <span class="application">clusterdb</span> accepte les arguments suivants en ligne
   de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-a</code><br /></span><span class="term"><code class="option">--all</code></span></dt><dd><p>
       Grouper toutes les bases de données.
      </p></dd><dt><span class="term"><code class="option">[<span class="optional">-d</span>] <em class="replaceable"><code>nom_base</code></em></code><br /></span><span class="term"><code class="option">[<span class="optional">--dbname=</span>]<em class="replaceable"><code>nom_base</code></em></code></span></dt><dd><p>
       Le nom de la base de données à trier quand
       <code class="option">-a</code>/<code class="option">--all</code> n'est pas utilisé. Si cette
       option n'est pas indiquée, le nom de la base de données est lu à partir
       de la variable d'environnement <code class="envar">PGDATABASE</code>. Si cette
       dernière n'est pas initialisée, le nom de l'utilisateur spécifié pour la
       connexion est utilisé. Le paramètre <em class="replaceable"><code>nom_base</code></em>
       peut être une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="34.1.1. Chaînes de connexion">chaîne de
       connexion</a>.  Dans ce cas, les paramètres de la chaîne de connexion
       surchargent toutes les options en ligne de commande conflictuelles.
      </p></dd><dt><span class="term"><code class="option">-e</code><br /></span><span class="term"><code class="option">--echo</code></span></dt><dd><p>
       Les commandes engendrées par <span class="application">clusterdb</span> et
       envoyées au serveur sont affichées.
      </p></dd><dt><span class="term"><code class="option">-q</code><br /></span><span class="term"><code class="option">--quiet</code></span></dt><dd><p>
       Aucun message de progression n'est affiché.
      </p></dd><dt><span class="term"><code class="option">-t <em class="replaceable"><code>table</code></em></code><br /></span><span class="term"><code class="option">--table=<em class="replaceable"><code>table</code></em></code></span></dt><dd><p>

       Seule la table <em class="replaceable"><code>table</code></em> est
       triée. Plusieurs tables peuvent être traitées en même temps en
       utilisant plusieurs fois l'option <code class="option">-t</code>.

      </p></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>
       Affiche des informations détaillées lors du traitement.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">clusterdb</span> puis
       quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">clusterdb</span>, puis quitte
      </p></dd></dl></div><p>
  </p><p>
   <span class="application">clusterdb</span> accepte aussi les arguments suivants en
   ligne de commande pour les paramètres de connexion :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host <em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
       Le nom de la machine hôte sur laquelle le serveur fonctionne. Si la
       valeur commence par une barre oblique (slash), elle est utilisée comme
       répertoire du socket de domaine Unix.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Le port TCP ou l'extension du fichier du socket local de domaine Unix sur
       lequel le serveur attend les connexions.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nomutilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nomutilisateur</code></em></code></span></dt><dd><p>
       Le nom de l'utilisateur utilisé pour la connexion.
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne demande jamais un mot de passe. Si le serveur en réclame un pour
       l'authentification et qu'un mot de passe n'est pas disponible d'une autre
       façon (par exemple avec le fichier <code class="filename">.pgpass</code>), la
       tentative de connexion échouera. Cette option peut être utile pour les
       scripts où aucun utilisateur n'est présent pour saisir un mot de passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">clusterdb</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais obligatoire car
       <span class="application">clusterdb</span> demandera automatiquement un mot de
       passe si le serveur exige une authentification par mot de passe.
       Néanmoins, <span class="application">clusterdb</span> perdra une tentative de
       connexion pour trouver que le serveur veut un mot de passe. Dans certains
       cas, il est préférable d'ajouter l'option <code class="option">-W</code> pour éviter
       la tentative de connexion.
      </p></dd><dt><span class="term"><code class="option">--maintenance-db=<em class="replaceable"><code>nom_base_maintenance</code></em></code></span></dt><dd><p>
       Quand l'option <code class="option">-a</code>/<code class="option">--all</code> est utilisée,
       il se connecte à cette base pour récupérer la liste des bases à traiter.
       Si cette option n'est pas ajoutée, la base
       <code class="literal">postgres</code> sera utilisée. Si cette base n'existe pas, la
       base <code class="literal">template1</code> sera utilisée. Le nom de la base peut
       être remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="34.1.1. Chaînes de connexion">chaîne de
       connexion</a>. Dans ce cas, les paramètres de la chaîne de connexion
       surchargeront les options en ligne de commande conflictuelles. De plus,
       les paramètres de la chaîne de connexion autres que le nom de la base
       lui-même seront réutilisés lors de la connexion aux autres bases.
      </p></dd></dl></div><p>
  </p></div><div class="refsect1" id="id-1.9.4.3.7"><h2>Environnement</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGDATABASE</code><br /></span><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres de connexion par défaut.
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Spécifie s'il faut utiliser de la couleur dans les messages de
      diagnostic.  Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div><p>
   Cet outil, comme la plupart des autres outils
   <span class="productname">PostgreSQL</span>, utilise aussi les variables
   d'environnement supportées par la bibliothèque
   <span class="application">libpq</span> (voir <a class="xref" href="libpq-envars.html" title="34.15. Variables d'environnement">Section 34.15</a>).
  </p></div><div class="refsect1" id="id-1.9.4.3.8"><h2>Diagnostics</h2><p>
   En cas de difficulté, voir <a class="xref" href="sql-cluster.html" title="CLUSTER"><span class="refentrytitle">CLUSTER</span></a> et <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a> qui présentent les problèmes et messages d'erreur
   éventuels. Le serveur de bases de données doit fonctionner sur l'hôte cible.
   De plus, toutes les configurations de connexion par défaut et variables
   d'environnement utilisées par la bibliothèque client
   <span class="application">libpq</span> s'appliquent.
  </p></div><div class="refsect1" id="id-1.9.4.3.9"><h2>Exemples</h2><p>
   Trier toutes les tables de la base de données <code class="literal">test</code> :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>clusterdb test</code></strong>
   </pre><p>
  </p><p>
   Trier la seule table <code class="literal">foo</code> de la base de données
   nommée <code class="literal">xyzzy</code> :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>clusterdb --table=foo xyzzy</code></strong>
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.4.3.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-cluster.html" title="CLUSTER"><span class="refentrytitle">CLUSTER</span></a></span></div></div></div></body></html>