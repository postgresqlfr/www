<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>reindexdb</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="app-psql.html" title="psql" /><link rel="next" href="app-vacuumdb.html" title="vacuumdb" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">reindexdb</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-psql.html" title="psql">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-client.html" title="Applications client de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-vacuumdb.html" title="vacuumdb">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">psql</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">vacuumdb</span></td></tr></table></div><div class="refentry" id="APP-REINDEXDB"><div class="titlepage"></div><a id="id-1.9.4.21.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle" id="APP-REINDEXDB-TITLE"><span class="application">reindexdb</span></span></h2><p>reindexdb — réindexe une base de données
   <span class="productname">PostgreSQL</span></p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><div class="cmdsynopsis"><p id="id-1.9.4.21.4.1"><code class="command">reindexdb</code> [<em class="replaceable"><code>option-connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...]  
    [
       <code class="option">-S</code>  |   <code class="option">--schema</code>  
     <em class="replaceable"><code>schéma</code></em>
    ]
   ...   
    [
       <code class="option">-t</code>  |   <code class="option">--table</code>  
     <em class="replaceable"><code>table</code></em>
    ]
   ...   
    [
       <code class="option">-i</code>  |   <code class="option">--index</code>  
     <em class="replaceable"><code>index</code></em>
    ]
   ...  [<em class="replaceable"><code>nombase</code></em>]</p></div><div class="cmdsynopsis"><p id="id-1.9.4.21.4.2"><code class="command">reindexdb</code> [<em class="replaceable"><code>option-connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...]   <code class="option">-a</code>  |   <code class="option">--all</code>  </p></div><div class="cmdsynopsis"><p id="id-1.9.4.21.4.3"><code class="command">reindexdb</code> [<em class="replaceable"><code>option-connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...]   <code class="option">-s</code>  |   <code class="option">--system</code>   [<em class="replaceable"><code>nombase</code></em>]</p></div></div><div class="refsect1" id="id-1.9.4.21.5"><h2>Description</h2><p>
   <span class="application">reindexdb</span> permet de reconstruire les index
   d'une base de données <span class="productname">PostgreSQL</span>.
  </p><p>
   <span class="application">reindexdb</span> est un enrobage de la commande
   <a class="link" href="sql-reindex.html" title="REINDEX"><code class="command">REINDEX</code></a>. Il n'y a pas
   de différence entre la réindexation des bases de données par cette méthode
   et par celles utilisant d'autres méthodes d'accès au serveur.
  </p></div><div class="refsect1" id="id-1.9.4.21.6"><h2>Options</h2><p>
   <span class="application">reindexdb</span> accepte les arguments suivants en ligne
   de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-a</code><br /></span><span class="term"><code class="option">--all</code></span></dt><dd><p>
       Réindexe toutes les bases de données.
      </p></dd><dt><span class="term"><code class="option">--concurrently</code></span></dt><dd><p>
       Utilise l'option <code class="literal">CONCURRENTLY</code>. Voir <a class="xref" href="sql-reindex.html" title="REINDEX"><span class="refentrytitle">REINDEX</span></a>, où tous les détails de cette option
       sont expliqués en détail
      </p></dd><dt><span class="term"><code class="option">[<span class="optional">-d</span>] <em class="replaceable"><code>base</code></em></code><br /></span><span class="term"><code class="option">[<span class="optional">--dbname=</span>]<em class="replaceable"><code>base</code></em></code></span></dt><dd><p>
       Spécifie le nom de la base à réindexer quand l'option
       <code class="option">-a</code>/<code class="option">--all</code> n'est pas utilisée. Si le
       nom de la base n'est pas fourni, il est lu à partir de la variable
       d'environnement <code class="envar">PGDATABASE</code>. Si elle n'est pas
       configurée, le nom de l'utilisateur pour la connexion est utilisé. Ce
       nom de base peut être remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="34.1.1. Chaînes de connexion">chaîne de connexion</a>. Dans ce cas, les
       paramètres de la chaîne de connexion surchargeront toutes les options
       en ligne de commande conflictuelles.
      </p></dd><dt><span class="term"><code class="option">-e</code><br /></span><span class="term"><code class="option">--echo</code></span></dt><dd><p>
       Affiche les commandes que <span class="application">reindexdb</span> génère
       et envoie au serveur.
      </p></dd><dt><span class="term"><code class="option">-i <em class="replaceable"><code>index</code></em></code><br /></span><span class="term"><code class="option">--index=<em class="replaceable"><code>index</code></em></code></span></dt><dd><p>
       Ne recrée que l'index <em class="replaceable"><code>index</code></em>.
       Plusieurs indexes peuvent être récréés en même temps en utilisant
       plusieurs fois l'option <code class="option">-i</code>.
      </p></dd><dt><span class="term"><code class="option">-j <em class="replaceable"><code>njobs</code></em></code><br /></span><span class="term"><code class="option">--jobs=<em class="replaceable"><code>njobs</code></em></code></span></dt><dd><p>
       Exécute les commandes de réindexation en parallèle en exécutant
       <em class="replaceable"><code>njobs</code></em> commandes
       simultanément. Cette option réduit le temps de traitement mais augmente
       aussi la charge sur le serveur de bases de données.
      </p><p>
       <span class="application">reindexdb</span> ouvrira <em class="replaceable"><code>njobs</code></em> connexions à la base de données,
       donc assurez-vous que le paramétrage de <a class="xref" href="runtime-config-connection.html#GUC-MAX-CONNECTIONS">max_connections</a> est suffisamment haut pour permettre
       toutes les connexions.
      </p><p>
       Notez que cette option est incompatible avec les options
       <code class="option">--index</code> et <code class="option">--system</code>.
      </p></dd><dt><span class="term"><code class="option">-q</code><br /></span><span class="term"><code class="option">--quiet</code></span></dt><dd><p>
       N'affiche pas la progression.
      </p></dd><dt><span class="term"><code class="option">-s</code><br /></span><span class="term"><code class="option">--system</code></span></dt><dd><p>
       Réindexe seulement les catalogues système de la base de données.
      </p></dd><dt><span class="term"><code class="option">-S <em class="replaceable"><code>schema</code></em></code><br /></span><span class="term"><code class="option">--schema=<em class="replaceable"><code>schema</code></em></code></span></dt><dd><p>
       Ne réindexe que le schéma <em class="replaceable"><code>schéma</code></em>.
       Plusieurs schémas peuvent être réindexés en même temps en utilisant
       plusieurs fois l'option <code class="option">-S</code>.
      </p></dd><dt><span class="term"><code class="option">-t <em class="replaceable"><code>table</code></em></code><br /></span><span class="term"><code class="option">--table=<em class="replaceable"><code>table</code></em></code></span></dt><dd><p>
       Ne réindexe que la table <em class="replaceable"><code>table</code></em>.
       Plusieurs tables peuvent être réindexées en même temps en utilisant
       plusieurs fois l'option <code class="option">-t</code>.
      </p></dd><dt><span class="term"><code class="option">--tablespace=<em class="replaceable"><code>tablespace</code></em></code></span></dt><dd><p>
       Spécifie le tablespace dans lequel les index sont reconstruits.
       (Ce nom est traité comme un identifiant entre guillemets doubles.)
      </p></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>
       Affiche des informations détaillées sur le traitement.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">reindexdb</span>, puis
       quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">reindexdb</span>, puis quitte.
      </p></dd></dl></div><p>
  </p><p>
   <span class="application">reindexdb</span> accepte aussi les arguments suivants en
   ligne de commande pour les paramètres de connexion :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
       Précise le nom d'hôte de la machine hébergeant le serveur.
       Si cette valeur débute par une barre oblique ('/' ou slash),
       elle est utilisée comme répertoire de socket UNIX.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Précise le port TCP ou le fichier de socket UNIX d'écoute.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nom_utilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nom_utilisateur</code></em></code></span></dt><dd><p>
       Nom de l'utilisateur à utiliser pour la connexion.
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne demande jamais un mot de passe. Si le serveur en réclame un pour
       l'authentification et qu'un mot de passe n'est pas disponible d'une autre
       façon (par exemple avec le fichier <code class="filename">.pgpass</code>), la
       tentative de connexion échouera. Cette option peut être utile pour les
       scripts où aucun utilisateur n'est présent pour saisir un mot de passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">reindexdb</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais obligatoire car
       <span class="application">reindexdb</span> demandera automatiquement un
       mot de passe si le serveur exige une authentification par mot de
       passe. Néanmoins, <span class="application">reindexdb</span> perdra une
       tentative de connexion pour trouver que le serveur veut un mot de
       passe. Dans certains cas, il est préférable d'ajouter l'option
       <code class="option">-W</code> pour éviter la tentative de connexion.
      </p></dd><dt><span class="term"><code class="option">--maintenance-db=<em class="replaceable"><code>nom-base-maintenance</code></em></code></span></dt><dd><p>
       Quand l'option <code class="option">-a</code>/<code class="option">--all</code> est utilisée,
       il se connecte à cette base pour récupérer la liste des bases à traiter.
       Si cette option n'est pas ajoutée, la base <code class="literal">postgres</code>
       sera utilisée. Si cette base n'existe pas, la base
       <code class="literal">template1</code> sera utilisée. Le nom de la base peut être
       remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="34.1.1. Chaînes de connexion">chaîne de
        connexion</a>. Dans ce cas, les paramètres de la chaîne de connexion
       surchargeront les options en ligne de commande conflictuelles. De plus,
       les paramètres de la chaîne de connexion autres que le nom de la base
       lui-même seront réutilisés lors de la connexion aux autres bases.
      </p></dd></dl></div><p>
  </p></div><div class="refsect1" id="id-1.9.4.21.7"><h2>Environnement</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGDATABASE</code><br /></span><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres par défaut pour la connexion
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Indique s'il faut utiliser des couleurs dans les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div><p>
   Cet outil, comme la plupart des autres outils <span class="productname">PostgreSQL</span>,
   utilise aussi les variables d'environnement supportées par la bibliothèque
   <span class="application">libpq</span> (voir la <a class="xref" href="libpq-envars.html" title="34.15. Variables d'environnement">Section 34.15</a>).
  </p></div><div class="refsect1" id="id-1.9.4.21.8"><h2>Diagnostics</h2><p>
   En cas de difficultés, il peut être utile de consulter <a class="xref" href="sql-reindex.html" title="REINDEX"><span class="refentrytitle">REINDEX</span></a> et <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a>, pour les sections présentant
   les problèmes éventuels et les messages d'erreur.
  </p><p>
   Le serveur de base de données doit fonctionner sur le serveur
   cible. Les paramètres de connexion éventuels et les variables
   d'environnement utilisés par la bibliothèque cliente
   <span class="application">libpq</span> s'appliquent.
  </p></div><div class="refsect1" id="id-1.9.4.21.9"><h2>Notes</h2><p>
   <span class="application">reindexdb</span> peut avoir besoin de se connecter
   plusieurs fois au serveur <span class="productname">PostgreSQL</span>. Afin d'éviter
   de saisir le mot de passe à chaque fois, on peut utiliser
   un fichier <code class="filename">~/.pgpass</code>. Voir la <a class="xref" href="libpq-pgpass.html" title="34.16. Fichier de mots de passe">Section 34.16</a> pour plus d'informations.
  </p></div><div class="refsect1" id="id-1.9.4.21.10"><h2>Exemples</h2><p>
   Pour réindexer la base de données <code class="literal">test</code> :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>reindexdb test</code></strong>
   </pre><p>
  </p><p>
   Pour réindexer la table <code class="literal">foo</code> et l'index
   <code class="literal">bar</code> dans une base de données nommée
   <code class="literal">abcd</code> :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>reindexdb --table=foo --index=bar abcd</code></strong>
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.4.21.11"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-reindex.html" title="REINDEX"><span class="refentrytitle">REINDEX</span></a></span></div></div></div></body></html>