<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>createdb</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="app-clusterdb.html" title="clusterdb" /><link rel="next" href="app-createuser.html" title="createuser" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">createdb</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-clusterdb.html" title="clusterdb">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-client.html" title="Applications client de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-createuser.html" title="createuser">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">clusterdb</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">createuser</span></td></tr></table></div><div class="refentry" id="APP-CREATEDB"><div class="titlepage"></div><a id="id-1.9.4.4.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle"><span class="application">createdb</span></span></h2><p>createdb — Créer une nouvelle base de données <span class="productname">PostgreSQL</span></p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><div class="cmdsynopsis"><p id="id-1.9.4.4.4.1"><code class="command">createdb</code> [<em class="replaceable"><code>option_connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...] [<em class="replaceable"><code>nom_base</code></em>] [<em class="replaceable"><code>description</code></em>]</p></div></div><div class="refsect1" id="R1-APP-CREATEDB-1"><h2>Description</h2><p>
   <span class="application">createdb</span> crée une nouvelle base de données.
  </p><p>
   Normalement, l'utilisateur de la base de données qui exécute cette commande
   devient le propriétaire de la nouvelle base de données. Néanmoins, un
   propriétaire différent peut être spécifié via l'option <code class="option">-O</code>,
   sous réserve que l'utilisateur qui lance la commande ait les droits
   appropriés.
  </p><p>
   <span class="application">createdb</span> est un enrobage de la commande
   <acronym class="acronym">SQL</acronym> <a class="link" href="sql-createdatabase.html" title="CREATE DATABASE"><code class="command">CREATE
   DATABASE</code></a>. Il n'y a pas
   de réelle différence entre la création de bases de données par cet outil ou
   à l'aide d'autres méthodes d'accès au serveur.
  </p></div><div class="refsect1" id="id-1.9.4.4.6"><h2>Options</h2><p>
   <span class="application">createdb</span> accepte les arguments suivants en ligne
   de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_base</code></em></span></dt><dd><p>
       Le nom de la base de données à créer. Le nom doit être unique parmi
       toutes les bases de données <span class="productname">PostgreSQL</span> de ce
       groupe. La valeur par défaut est le nom de l'utilisateur courant.
      </p></dd><dt><span class="term"><em class="replaceable"><code>description</code></em></span></dt><dd><p>
       Le commentaire à associer à la base de données créée.
      </p></dd><dt><span class="term"><code class="option">-D <em class="replaceable"><code>tablespace</code></em></code><br /></span><span class="term"><code class="option">--tablespace=<em class="replaceable"><code>tablespace</code></em></code></span></dt><dd><p>
       Le tablespace par défaut de la base de données (la syntaxe prise en
       compte est la même que celle d'un identifiant qui accepte les
       guillemets doubles).
      </p></dd><dt><span class="term"><code class="option">-e</code><br /></span><span class="term"><code class="option">--echo</code></span></dt><dd><p>
       Les commandes engendrées par <span class="application">createdb</span> et
       envoyées au serveur sont affichées.
      </p></dd><dt><span class="term"><code class="option">-E <em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--encoding=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       L'encodage des caractères à utiliser dans la base de données. Les jeux
       de caractères supportés par le serveur
       <span class="productname">PostgreSQL</span> sont décrits dans <a class="xref" href="multibyte.html#MULTIBYTE-CHARSET-SUPPORTED" title="24.3.1. Jeux de caractères supportés">Section 24.3.1</a>.
      </p></dd><dt><span class="term"><code class="option">-l <em class="replaceable"><code>locale</code></em></code><br /></span><span class="term"><code class="option">--locale=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       Indique la locale à utiliser dans cette base de données. C'est
       équivalent à préciser à la fois <code class="option">--lc-collate</code>,
       <code class="option">--lc-ctype</code> et <code class="option">--icu-locale</code> avec la
       même valeur. Certaines locales sont seulment valides pour ICU et doivent
       être configurées avec <code class="option">--icu-locale</code>.
      </p></dd><dt><span class="term"><code class="option">--lc-collate=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       Indique le paramètre LC_COLLATE utilisé pour cette base de données.
      </p></dd><dt><span class="term"><code class="option">--lc-ctype=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       Indique le paramètre LC_CTYPE utilisé pour cette base de données.
      </p></dd><dt><span class="term"><code class="option">--icu-locale=<em class="replaceable"><code>locale</code></em></code></span></dt><dd><p>
       Indique l'identifiant de la locale ICU à utiliser pour cette base de
       données si le fournisseur de locale ICU est sélectionnée.
      </p></dd><dt><span class="term"><code class="option">--icu-rules=<em class="replaceable"><code>rules</code></em></code></span></dt><dd><p>
       Indique des règles de collation supplémentaires pour personnaliser
       le comportement de la collation par défaut de cette base de données.
       Ceci est uniquement supporté par ICU.
      </p></dd><dt><span class="term"><code class="option">--locale-provider={<code class="literal">libc</code>|<code class="literal">icu</code>}</code></span></dt><dd><p>
       Indique le fournisseur de locale pour la collation par défaut de la
       base de données.
      </p></dd><dt><span class="term"><code class="option">-O <em class="replaceable"><code>propriétaire</code></em></code><br /></span><span class="term"><code class="option">--owner=<em class="replaceable"><code>propriétaire</code></em></code></span></dt><dd><p>
       Le propriétaire de la base de données. (la syntaxe prise en compte est
       la même que celle d'un identifiant qui accepte les guillemets doubles).
      </p></dd><dt><span class="term"><code class="option">-S <em class="replaceable"><code>strategy</code></em></code><br /></span><span class="term"><code class="option">--strategy=<em class="replaceable"><code>strategy</code></em></code></span></dt><dd><p>
       Indique la stratégie de création de la base. Voir <a class="xref" href="sql-createdatabase.html#CREATE-DATABASE-STRATEGY">CREATE DATABASE STRATEGY</a> pour plus de détails.
      </p></dd><dt><span class="term"><code class="option">-T <em class="replaceable"><code>modèle</code></em></code><br /></span><span class="term"><code class="option">--template=<em class="replaceable"><code>modèle</code></em></code></span></dt><dd><p>
       La base de données modèle. (la syntaxe prise en compte est la même que
       celle d'un identifiant qui accepte les guillemets doubles)
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">createdb</span> puis quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">createdb</span>, puis quitte.
      </p></dd></dl></div><p>
  </p><p>
   Les options <code class="option">-D</code>, <code class="option">-l</code>, <code class="option">-E</code>,
   <code class="option">-O</code> et <code class="option">-T</code> correspondent aux options de la
   commande SQL sous-jacente <a class="link" href="sql-createdatabase.html" title="CREATE DATABASE"><code class="command">CREATE
   DATABASE</code></a>, à consulter pour plus d'informations sur ces options.
  </p><p>
   <span class="application">createdb</span> accepte aussi les arguments suivants en
   ligne de commande, pour les paramètres de connexion :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
       Le nom de l'hôte sur lequel le serveur est en cours d'exécution. Si la
       valeur commence avec un slash (NDT : barre oblique, /), elle est
       utilisée comme répertoire du socket de domaine Unix.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Le port TCP ou l'extension du fichier socket de domaine Unix local sur
       lequel le serveur attend les connexions.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nomutilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nomutilisateur</code></em></code></span></dt><dd><p>
       Le nom de l'utilisateur utilisé pour la connexion.
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne demande jamais un mot de passe. Si le serveur en réclame un pour
       l'authentification et qu'un mot de passe n'est pas disponible d'une
       autre façon (par exemple avec le fichier <code class="filename">.pgpass</code>),
       la tentative de connexion échouera. Cette option peut être utile pour
       les scripts où aucun utilisateur n'est présent pour saisir un mot de
       passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">createdb</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais obligatoire car
       <span class="application">createdb</span> demandera automatiquement un mot de
       passe si le serveur exige une authentification par mot de passe.
       Néanmoins, <span class="application">createdb</span> perdra une tentative de
       connexion pour trouver que le serveur veut un mot de passe. Dans
       certains cas, il est préférable d'ajouter l'option <code class="option">-W</code>
       pour éviter la tentative de connexion.
      </p></dd><dt><span class="term"><code class="option">--maintenance-db=<em class="replaceable"><code>nom_base_maintenance</code></em></code></span></dt><dd><p>
       Spécifie le nom de la base de donnée à laquelle se connecter pour créer
       la nouvelle base de donnée. Si elle n'est pas spécifiée, la base de
       données <code class="literal">postgres</code> est utilisée ; si elle
       n'existe pas (ou si il s'agit du nom de la nouvelle base à créer), la
       base <code class="literal">template1</code> sera utilisée.
       Ce nom de base peut être remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="34.1.1. Chaînes de connexion">chaîne de connexion</a>. Dans ce cas, les
       paramètres de la chaîne de connexion surchargeront toutes les options
       en ligne de commande conflictuelles.
      </p></dd></dl></div><p>
  </p></div><div class="refsect1" id="id-1.9.4.4.7"><h2>Environnement</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGDATABASE</code></span></dt><dd><p>
      S'il est configuré, précise le nom de la base de données à créer.
      Peut-être surchargé sur la ligne de commande.
     </p></dd><dt><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres de connexion par défaut. <code class="envar">PGUSER</code> détermine
      aussi le nom de la base de données à créer si ce dernier n'est pas
      spécifié sur la ligne de commande ou par <code class="envar">PGDATABASE</code>.
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Indique s'il faut utiliser la couleur dans les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div><p>
   Cet outil, comme la plupart des autres outils
   <span class="productname">PostgreSQL</span>, utilise aussi les variables
   d'environnement supportées par la bibliothèque
   <span class="application">libpq</span> (voir <a class="xref" href="libpq-envars.html" title="34.15. Variables d'environnement">Section 34.15</a>).
  </p></div><div class="refsect1" id="id-1.9.4.4.8"><h2>Diagnostics</h2><p>
   En cas de difficulté, on peut se référer à <a class="xref" href="sql-createdatabase.html" title="CREATE DATABASE"><span class="refentrytitle">CREATE DATABASE</span></a> et <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a> qui
   présentent les problèmes éventuels et les messages d'erreurs. Le serveur de
   bases de données doit être en cours d'exécution sur l'hôte cible. De plus,
   tous les paramètres de connexion et variables d'environnement par défaut
   utilisés par la bibliothèque d'interface <span class="application">libpq</span>
   s'appliquent.
  </p></div><div class="refsect1" id="id-1.9.4.4.9"><h2>Exemples</h2><p>
   Créer la base de données <code class="literal">demo</code> sur le serveur de bases de
   données par défaut :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>createdb demo</code></strong>
   </pre><p>
  </p><p>
   Créer la base de données <code class="literal">demo</code> sur le serveur hébergé sur
   l'hôte <code class="literal">eden</code>, port 5000, en utilisant la base de données
   modèle <code class="literal">template0</code>,  voici la commande en ligne de
   commande ainsi que la commande SQL sous-jacente :
   </p><pre class="screen">
   <code class="prompt">$ </code><strong class="userinput"><code>createdb -p 5000 -h eden -T template0 -e demo</code></strong>
<code class="computeroutput">CREATE DATABASE demo TEMPLATE template0;</code>
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.4.4.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="app-dropdb.html" title="dropdb"><span class="refentrytitle"><span class="application">dropdb</span></span></a>, <a class="xref" href="sql-createdatabase.html" title="CREATE DATABASE"><span class="refentrytitle">CREATE DATABASE</span></a></span></div></div></div></body></html>