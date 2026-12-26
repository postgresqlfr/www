<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>19.12. Enregistrer le journal des événements sous Windows</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ssh-tunnels.html" title="19.11. Connexions TCP/IP sécurisées avec des tunnels ssh tunnels" /><link rel="next" href="runtime-config.html" title="Chapitre 20. Configuration du serveur" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Enregistrer le <span class="application">journal des événements</span> sous <span class="systemitem">Windows</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ssh-tunnels.html" title="19.11. Connexions TCP/IP sécurisées avec des tunnels&#10;ssh tunnels">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">19.11. Connexions TCP/IP sécurisées avec des tunnels
<span class="application">ssh</span> tunnels </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 20. Configuration du serveur</td></tr></table></div><div class="sect1" id="EVENT-LOG-REGISTRATION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">19.12. Enregistrer le <span class="application">journal des événements</span> sous <span class="systemitem">Windows</span> <a href="#EVENT-LOG-REGISTRATION" class="id_link">#</a></h2></div></div></div><a id="id-1.6.6.15.2" class="indexterm"></a><p>
Pour enregistrer une bibliothèque pour le <span class="application">journal des
événements</span> de <span class="systemitem">Windows</span>,
lancez la commande :
</p><pre class="screen">
<strong class="userinput"><code>regsvr32 <em class="replaceable"><code>répertoire_bibliothèques_postgres</code></em>/pgevent.dll</code></strong>
</pre><p>
Ceci crée les clés de registre utilisé par le visualisateur des événements,
sous la source d'événement par défaut, nommée <code class="literal">PostgreSQL</code>.
</p><p>
Pour indiquer un nom de source différent (voir
<a class="xref" href="runtime-config-logging.html#GUC-EVENT-SOURCE">event_source</a>), utilisez les options <code class="literal">/n</code>
et <code class="literal">/i</code> :
</p><pre class="screen">
<strong class="userinput"><code>regsvr32 /n /i:<em class="replaceable"><code>nom_source_evenement</code></em> <em class="replaceable"><code>répertoire_bibliothèques_postgres</code></em>/pgevent.dll</code></strong>
</pre><p>
</p><p>
Pour désenregistrer la bibliothèque du <span class="application">journal des
événements</span> de <span class="systemitem">Windows</span>,
lancez la commande :
</p><pre class="screen">
<strong class="userinput"><code>regsvr32 /u [/i:<em class="replaceable"><code>nom_source_evenement</code></em>] <em class="replaceable"><code>répertoire_bibliothèques_postgres</code></em>/pgevent.dll</code></strong>
</pre><p>
</p><div class="note"><h3 class="title">Note</h3><p>
Pour activer la journalisation des événements dans le serveur de base de
données, modifiez <a class="xref" href="runtime-config-logging.html#GUC-LOG-DESTINATION">log_destination</a> pour include
<code class="literal">eventlog</code> dans <code class="filename">postgresql.conf</code>.
</p></div></div></div></body></html>