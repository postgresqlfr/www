<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>vacuumlo</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="oid2name.html" title="oid2name" /><link rel="next" href="contrib-prog-server.html" title="G.2. Applications serveurs" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib-prog.html">Programmes supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="contrib-prog-client.html">Applications clients</a></span> » <span class="breadcrumb-node"><span class="application">vacuumlo</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="oid2name.html" title="oid2name">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib-prog-client.html" title="G.1. Applications clients">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-prog-server.html" title="G.2. Applications serveurs">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">oid2name </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> G.2. Applications serveurs</td></tr></table></div><div class="refentry" id="VACUUMLO"><div class="titlepage"></div><a id="id-1.11.8.4.4.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle"><span class="application">vacuumlo</span></span></h2><p>vacuumlo — supprimer les Large Objects orphelins à partir d'une base de
   données <span class="productname">PostgreSQL</span></p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><div class="cmdsynopsis"><p id="id-1.11.8.4.4.4.1"><code class="command">vacuumlo</code> [<em class="replaceable"><code>option</code></em>...]  <em class="replaceable"><code>nom_base</code></em>... </p></div></div><div class="refsect1" id="id-1.11.8.4.4.5"><h2>Description</h2><p>
   <span class="application">vacuumlo</span> est un outil simple qui supprimera tous
   les « Large Objects » <span class="quote">« <span class="quote">orphelins</span> »</span> d'une base de
   données <span class="productname">PostgreSQL</span>. Un « Large
   Object » orphelin est tout « Large Object » dont l'OID
   n'apparaît dans aucune colonne <code class="type">oid</code> ou <code class="type">lo</code> de la
   base de données.
  </p><p>
   Si vous l'utilisez, vous pourriez être intéressé par le trigger
   <code class="function">lo_manage</code> du module <a class="xref" href="lo.html" title="F.22. lo -- gérer les Large Objects">lo</a>.
   <code class="function">lo_manage</code> est utile pour tenter d'éviter la création
   de « Large Object » orphelins.
  </p><p>
   Toutes les bases de données indiquées sur la ligne de commande sont
   traitées.
  </p></div><div class="refsect1" id="id-1.11.8.4.4.6"><h2>Options</h2><p>
   <span class="application">vacuumlo</span> accepte les arguments suivants en ligne
   de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-l <em class="replaceable"><code>limite</code></em></code><br /></span><span class="term"><code class="option">--limit=<em class="replaceable"><code>limite</code></em></code></span></dt><dd><p>
       Ne supprime pas plus de <em class="replaceable"><code>limite</code></em> Large Objects par
       transactions (par défaut 1000). Comme le serveur acquiert un verrou par
       Large Object à supprimer, supprimer beaucoup de Large Objects en une seule
       transaction risque de dépasser la limite imposée par le paramètre
       <a class="xref" href="runtime-config-locks.html#GUC-MAX-LOCKS-PER-TRANSACTION">max_locks_per_transaction</a>. Configurez la limite à
       zéro si vous voulez tout supprimer en une seule transaction.
      </p></dd><dt><span class="term"><code class="option">-n</code><br /></span><span class="term"><code class="option">--dry-run</code></span></dt><dd><p>Ne supprime rien, affiche simplement ce qu'il aurait fait.</p></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>Écrit de nombreux messages de progression.</p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">vacuumlo</span>, puis quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">vacuumlo</span>, puis quitte.
      </p></dd></dl></div><p>
  </p><p>
   <span class="application">vacuumlo</span> accepte aussi les arguments en ligne de
   commande pour les paramètres de connexion :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-h <em class="replaceable"><code>nom_hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>nom_hôte</code></em></code></span></dt><dd><p>Hôte du serveur de la base.</p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>Port du serveur.</p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nom_utilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nom_utilisateur</code></em></code></span></dt><dd><p>Nom d'utilisateur pour la connexion.</p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne demande jamais un mot de passe. Si le serveur en réclame un pour
       l'authentification et qu'un mot de passe n'est pas disponible d'une autre
       façon (par exemple avec le fichier <code class="filename">.pgpass</code>), la
       tentative de connexion échouera. Cette option peut être utile pour les
       scripts où aucun utilisateur n'est présent pour saisir un mot de passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">vacuumlo</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais obligatoire car
       <span class="application">vacuumlo</span> demandera automatiquement un mot de
       passe si le serveur exige une authentification par mot de passe.
       Néanmoins, <span class="application">vacuumlo</span> perdra une tentative de
       connexion pour trouver que le serveur veut un mot de passe. Dans certains
       cas, il est préférable d'ajouter l'option <code class="option">-W</code> pour éviter
       la tentative de connexion.
      </p></dd></dl></div><p>
  </p></div><div class="refsect1" id="id-1.11.8.4.4.7"><h2>Environnement</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres de connexion par défaut.
     </p></dd></dl></div><p>
   Cet utilitaire, comme la plupart des autres utilitaires
   <span class="productname">PostgreSQL</span>, utilise également les
   variables d'environnement supportées par
   <span class="application">libpq</span> (voir <a class="xref" href="libpq-envars.html" title="34.15. Variables d'environnement">Section 34.15</a>).
  </p><p>
   La variable d'environnement <code class="envar">PG_COLOR</code> indique s'il faut, ou
   non, utiliser de la couleur dans les messages de diagnostic. Les valeurs
   possibles sont <code class="literal">always</code>, <code class="literal">auto</code> et
   <code class="literal">never</code>.
  </p></div><div class="refsect1" id="id-1.11.8.4.4.8"><h2>Notes</h2><p>
   <span class="application">vacuumlo</span> fonctionne avec la méthode suivante.
   Tout d'abord, <span class="application">vacuumlo</span> construit une table
   temporaire contenant tous les OID des Large Objects se trouvant dans la base
   sélectionnée. Puis, il parcourt toutes les colonnes de la base qui sont du
   type <code class="type">oid</code> ou <code class="type">lo</code>, et supprime toutes les entrées
   correspondantes de la table temporaire. (Note : seuls sont pris en compte
   les types de ces noms ; en particulier, les domaines utilisant ces
   types ne sont pas pris en compte.)  Les enregistrements restants dans la
   table temporaire sont identifiés comme les Large Objects orphelins. Ils sont
   supprimés.
  </p></div><div class="refsect1" id="id-1.11.8.4.4.9"><h2>Auteur</h2><p>
   Peter Mount <code class="email">&lt;<a class="email" href="mailto:peter@retep.org.uk">peter@retep.org.uk</a>&gt;</code>
  </p></div></div></div></body></html>