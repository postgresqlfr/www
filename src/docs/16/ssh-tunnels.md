<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>19.11. Connexions TCP/IP sécurisées avec des tunnels ssh tunnels</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="gssapi-enc.html" title="19.10. Connexions TCP/IP sécurisées avec le chiffrage GSSAPI" /><link rel="next" href="event-log-registration.html" title="19.12. Enregistrer le journal des événements sous Windows" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Connexions TCP/IP sécurisées avec des tunnels
<span class="application">ssh</span> tunnels</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="gssapi-enc.html" title="19.10. Connexions TCP/IP sécurisées avec le chiffrage GSSAPI">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="event-log-registration.html" title="19.12. Enregistrer le journal des événements sous Windows">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">19.10. Connexions TCP/IP sécurisées avec le chiffrage GSSAPI </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 19.12. Enregistrer le <span class="application">journal des événements</span> sous <span class="systemitem">Windows</span></td></tr></table></div><div class="sect1" id="SSH-TUNNELS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">19.11. Connexions TCP/IP sécurisées avec des tunnels
<span class="application">ssh</span> tunnels <a href="#SSH-TUNNELS" class="id_link">#</a></h2></div></div></div><a id="id-1.6.6.14.2" class="indexterm"></a><p>
Il est possible d'utiliser <span class="application">ssh</span> pour chiffrer la
connexion réseau entre les clients et un serveur
<span class="productname">PostgreSQL</span>. Réalisé correctement, ceci fournit une
connexion réseau sécurisée, y compris pour les clients non SSL.
</p><p>
Tout d'abord, assurez-vous qu'un serveur <span class="application">ssh</span> est
en cours d'exécution sur la même machine que le serveur
<span class="productname">PostgreSQL</span> et que vous pouvez vous connecter via
<code class="command">ssh</code> en tant qu'un utilisateur quelconque. Ensuite, vous
pouvez établir un tunnel sécurisé vers le serveur distant. Un tunnel
sécurisé écoute sur un port local et envoie tout le trafic vers un port de
la machine distante. Le trafic envoyé vers le port distant peut arriver sur
son adresse <code class="literal">localhost</code> ou vers une autre adresse liée si
désirée , il n'apparaît pas comme venant de votre machine locale.
Cette commande crée un tunnel sécurisé de la machine cliente vers la
machine distante
<code class="literal">foo.com</code> :
</p><pre class="programlisting">ssh -L 63333:localhost:5432 joe@foo.com</pre><p>
   Le premier numéro de l'argument <code class="option">-l</code>, 63333, est le numéro
   de port local du tunnel ; cela peut être tout port inutilisé. (IANA
   réserve les ports 49152 à 65535 pour une utilisation privée.) Le nom ou
   l'adresse IP après ça est l'adresse distante liée à laquelle vous vous
   connectez, par exemple <code class="literal">localhost</code>, ce qui est la valeur
   par défaut. Le deuxième nombre, 5432, est la fin distante du tunnel,
   autrement dit le numéro de port du serveur de bases de données. Pour vous
   connecter au serveur en utilisant ce tunnel, vous vous connectez au port
   63333 de la machine locale :
</p><pre class="programlisting">psql -h localhost -p 63333 postgres</pre><p>
   Sur le serveur de bases de données, il semblera que vous êtes l'utilisateur
   <code class="literal">joe</code> sur l'hôte <code class="literal">foo.com</code> en vous
   connectant à l'adresse liée <code class="literal">localhost</code> dans ce contexte,
   et il utilisera la procédure d'authentification configurée pour les
   connexions de cet utilisateur et de cet hôte. Notez que le serveur ne
   pensera pas que la connexion est chiffrée avec SSL car, en effet, elle
   n'est pas chiffrée entre le serveur <span class="application">SSH</span> et le
   serveur <span class="productname">PostgreSQL</span>. Cela ne devrait pas poser un
   risque de sécurité supplémentaire parce que les deux serveurs sont sur la
   même machine.
  </p><p>
   Pour réussir la configuration du tunnel, vous devez être autorisé pour vous
   connecter via <code class="command">ssh</code> sur <code class="literal">joe@foo.com</code>,
   comme si vous aviez tenté d'utiliser <code class="command">ssh</code> pour créer
   une session de terminal.
  </p><p>
   Vous pouvez aussi configurer la translation de port de cette façon :
</p><pre class="programlisting">
ssh -L 63333:foo.com:5432 joe@foo.com
</pre><p>
mais alors le serveur de la base de données verra la connexion venir de
son adresse liée <code class="literal">foo.com</code> qui n'est pas ouverte par son
paramétrage par défaut <code class="literal">listen_addresses =
'localhost'</code>. Ceci n'est pas habituellement ce que vous êtes.
</p><p>
Si vous devez vous connecter au serveur de bases de données via un hôte de
connexion, une configuration possible serait :
</p><pre class="programlisting">
ssh -L 63333:db.foo.com:5432 joe@shell.foo.com
</pre><p>
Notez que de cette façon la connexion de <code class="literal">shell.foo.com</code>
à <code class="literal">db.foo.com</code> ne sera pas chiffrée par le tunnel SSH.
SSH offre un certain nombre de possibilités de configuration quand le
réseau est restreint. Merci de vous référer à la documentation de SSH pour
les détails.
</p><div class="tip"><h3 class="title">Astuce</h3><p>
Plusieurs autres applications existantes peuvent fournir des tunnels
sécurisés en utilisant une procédure similaire dans le concept à celle que
nous venons de décrire.
</p></div></div></div></body></html>