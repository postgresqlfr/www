<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP DATABASE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-dropconversion.html" title="DROP CONVERSION" /><link rel="next" href="sql-dropdomain.html" title="DROP DOMAIN" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP DATABASE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropconversion.html" title="DROP CONVERSION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropdomain.html" title="DROP DOMAIN">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP CONVERSION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP DOMAIN</td></tr></table></div><div class="refentry" id="SQL-DROPDATABASE"><div class="titlepage"></div><a id="id-1.9.3.108.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP DATABASE</span></h2><p>DROP DATABASE — Supprimer une base de données</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">DROP DATABASE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ [ WITH ] ( <em class="replaceable"><code>option</code></em> [, ...] ) ]

<span class="phrase">où <em class="replaceable"><code>option</code></em> fait partie
de :</span>

    FORCE
  </pre></div><div class="refsect1" id="id-1.9.3.108.5"><h2>Description</h2><p>
   La commande <code class="command">DROP DATABASE</code> détruit une base de données.
   Elle supprime les entrées du catalogue pour la base et le répertoire
   contenant les données. Elle ne peut être exécutée que par le propriétaire
   de la base de données ou le superutilisateur. De plus, elle ne peut être
   exécutée si vous êtes connecté sur la base de données cible, y compris
   l'utilisateur effectuant la demande de suppression. (On peut se connecter à
   <code class="literal">postgres</code> ou à toute autre base de données pour lancer
   cette commande.) De plus, si quelqu'un d'autre est connecté à la base de
   données cible, cette commande échouera sauf si l'option
   <code class="literal">FORCE</code>, décrite ci-dessous, est utilisée.
  </p><p>
   <code class="command">DROP DATABASE</code> ne peut pas être annulée. Il convient donc
   de l'utiliser avec précaution !
  </p></div><div class="refsect1" id="id-1.9.3.108.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>name</code></em></span></dt><dd><p>
      Le nom de la base de données à supprimer.
     </p></dd><dt><span class="term"><code class="literal">FORCE</code></span></dt><dd><p>
      Tente d'arrêter toutes les connexions existantes à la base de données
      cible. Il ne le fait pas si des transactions préparées, des slots actifs
      de réplication logique ou des souscriptions sont présentes dans la base
      de données cible.
     </p><p>
      Ceci arrête les connexions des <span class="foreignphrase"><em class="foreignphrase">background worker</em></span>
      et les connexions que l'utilisateur courant a le droit d'arrêter avec la
      fonction <code class="function">pg_terminate_backend</code>, décrite dans
      <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-SIGNAL" title="9.27.2. Fonctions d'envoi de signaux">Section 9.27.2</a>. Si des connexions sont toujours
      présentes, cette commande échouera.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.108.7"><h2>Notes</h2><p>
   <code class="command">DROP DATABASE</code> ne peut pas être exécutée à l'intérieur
   d'un bloc de transactions.
  </p><p>
   Cette commande ne peut pas être exécutée en cas de connexion à la base de
   données cible. Il peut paraître plus facile d'utiliser le programme <a class="xref" href="app-dropdb.html" title="dropdb"><span class="refentrytitle"><span class="application">dropdb</span></span></a> à la place, qui est un enrobage de cette commande.
  </p></div><div class="refsect1" id="id-1.9.3.108.8"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">DROP DATABASE</code> dans le
   standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.108.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createdatabase.html" title="CREATE DATABASE"><span class="refentrytitle">CREATE DATABASE</span></a>, Variables d'environnement (<a class="xref" href="libpq-envars.html" title="34.15. Variables d'environnement">Section 34.15</a>)</span></div></div></div></body></html>