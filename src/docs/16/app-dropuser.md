<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>dropuser</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="app-dropdb.html" title="dropdb" /><link rel="next" href="app-ecpg.html" title="ecpg" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">dropuser</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-dropdb.html" title="dropdb">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-client.html" title="Applications client de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-ecpg.html" title="ecpg">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">dropdb</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">ecpg</span></td></tr></table></div><div class="refentry" id="APP-DROPUSER"><div class="titlepage"></div><a id="id-1.9.4.7.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle"><span class="application">dropuser</span></span></h2><p>dropuser — Supprimer un compte utilisateur
   <span class="productname">PostgreSQL</span></p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><div class="cmdsynopsis"><p id="id-1.9.4.7.4.1"><code class="command">dropuser</code> [<em class="replaceable"><code>option_connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...] [<em class="replaceable"><code>nomutilisateur</code></em>]</p></div></div><div class="refsect1" id="id-1.9.4.7.5"><h2>Description</h2><p>
   <span class="application">dropuser</span> supprime un utilisateur.
   Les superutilisateurs peuvent utiliser cette commande pour supprimer
   tout rôle. Un utilisateur qui cherche à supprimer un rôle peut uniquement
   supprimer des rôles non superutilsiateur. L'utilisateur doit être connecté
   avec un rôle qui possède l'attribut <code class="literal">CREATEROLE</code> et doit
   avoir l'option <code class="literal">ADMIN OPTION</code> sur le rôle cible.
  </p><p>
   <span class="application">dropuser</span> est un enrobage de la commande
   <acronym class="acronym">SQL</acronym> <a class="link" href="sql-droprole.html" title="DROP ROLE"><code class="command">DROP
   ROLE</code></a>. Il n'y a pas de
   différence réelle entre la suppression des utilisateurs à l'aide de cet
   outil ou à l'aide d'autres méthodes d'accès au serveur.
  </p></div><div class="refsect1" id="id-1.9.4.7.6"><h2>Options</h2><p>
   <span class="application">dropuser</span> accepte les arguments suivants en ligne
   de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nomutilisateur</code></em></span></dt><dd><p>
       Le nom de l'utilisateur <span class="productname">PostgreSQL</span> à
       supprimer. Un nom est demandé s'il n'est pas fourni sur la ligne de
       commande et que l'option <code class="option">-i</code> /
       <code class="option">--interactive</code> est utilisé.
      </p></dd><dt><span class="term"><code class="option">-e</code><br /></span><span class="term"><code class="option">--echo</code></span></dt><dd><p>
       Les commandes engendrées et envoyées au serveur par
       <span class="application">dropuser</span> sont affichées.
      </p></dd><dt><span class="term"><code class="option">-i</code><br /></span><span class="term"><code class="option">--interactive</code></span></dt><dd><p>
       Une confirmation est demandée avant la suppression effective de
       l'utilisateur. La commande demande aussi le nom de l'utilisateur si
       aucun nom n'a été fourni sur la ligne de commande.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">dropuser</span> puis quitte.
      </p></dd><dt><span class="term"><code class="option">--if-exists</code></span></dt><dd><p>
       Ne renvoie pas d'erreur si l'utilisateur n'existe pas. Un message
       d'avertissement est envoyé dans ce cas.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">dropuser</span>, puis quitte

      </p></dd></dl></div><p>
  </p><p>
   <span class="application">dropuser</span> accepte aussi les arguments suivants en
   ligne de commande pour les paramètres de connexion :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
       Le nom d'hôte de la machine sur lequel le serveur fonctionne. Si la
       valeur commence par une barre oblique (/ ou slash), elle est utilisée
       comme répertoire du socket de domaine Unix.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Le port TCP ou l'extension du fichier du socket local de domaine Unix
       sur lequel le serveur attend les connexions.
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
       Force <span class="application">dropuser</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais obligatoire car
       <span class="application">dropuser</span> demandera automatiquement un mot de
       passe si le serveur exige une authentification par mot de passe.
       Néanmoins, <span class="application">dropuser</span> perdra une tentative de
       connexion pour trouver que le serveur veut un mot de passe. Dans
       certains cas, il est préférable d'ajouter l'option <code class="option">-W</code>
       pour éviter la tentative de connexion.
      </p></dd></dl></div><p>
  </p></div><div class="refsect1" id="id-1.9.4.7.7"><h2>Environnement</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGDATABASE</code><br /></span><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres de connexion par défaut.
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Indique s'il faut utiliser la couleur dans les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div><p>
   Cet outil, comme la plupart des autres outils
   <span class="productname">PostgreSQL</span>, utilise aussi les variables
   d'environnement supportées par la bibliothèque
   <span class="application">libpq</span> (voir <a class="xref" href="libpq-envars.html" title="34.15. Variables d'environnement">Section 34.15</a>).
  </p></div><div class="refsect1" id="id-1.9.4.7.8"><h2>Diagnostics</h2><p>
   En cas de difficultés, il peut être utile de consulter <a class="xref" href="sql-droprole.html" title="DROP ROLE"><span class="refentrytitle">DROP ROLE</span></a> et <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a>, sections présentant
   les problèmes éventuels et les messages d'erreur.
  </p><p>
   Le serveur de base de données doit fonctionner sur le serveur cible. Les
   paramètres de connexion éventuels et les variables d'environnement utilisés
   par la bibliothèque cliente <span class="application">libpq</span> s'appliquent.
  </p></div><div class="refsect1" id="id-1.9.4.7.9"><h2>Exemples</h2><p>
   Supprimer l'utilisateur <code class="literal">joe</code> de la base de données par
   défaut :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>dropuser joe</code></strong>
   </pre><p>
  </p><p>
   Supprimer l'utilisateur <code class="literal">joe</code> sur le serveur hébergé sur
   l'hôte <code class="literal">eden</code>, qui écoute sur le port 5000, avec demande
   de confirmation et affichage de la commande sous-jacente :
   </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>dropuser -p 5000 -h eden -i -e joe</code></strong>
<code class="computeroutput">Role "joe" will be permanently removed.
Are you sure? (y/n) </code><strong class="userinput"><code>y</code></strong>
<code class="computeroutput">DROP ROLE joe;</code>
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.4.7.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="app-createuser.html" title="createuser"><span class="refentrytitle"><span class="application">createuser</span></span></a>, <a class="xref" href="sql-droprole.html" title="DROP ROLE"><span class="refentrytitle">DROP ROLE</span></a></span></div></div></div></body></html>