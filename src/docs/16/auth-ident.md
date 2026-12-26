<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>21.8. Authentification fondée sur ident</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sspi-auth.html" title="21.7. Authentification SSPI" /><link rel="next" href="auth-peer.html" title="21.9. Authentification Peer" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification fondée sur ident</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sspi-auth.html" title="21.7. Authentification SSPI">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 21. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="auth-peer.html" title="21.9. Authentification Peer">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.7. Authentification SSPI </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 21.9. Authentification Peer</td></tr></table></div><div class="sect1" id="AUTH-IDENT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">21.8. Authentification fondée sur ident <a href="#AUTH-IDENT" class="id_link">#</a></h2></div></div></div><a id="id-1.6.8.15.2" class="indexterm"></a><p>
   La méthode d'authentification ident fonctionne en obtenant le nom
   de l'opérateur du système depuis le serveur ident distant et en l'appliquant comme
   nom de l'utilisateur de la base de données (et après une éventuelle mise en
   correspondance). Cette méthode n'est supportée que pour les connexions TCP/IP.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Lorsqu'ident est spécifié pour une connexion locale (c'est-à-dire
    non TCP/IP), l'authentification peer (voir <a class="xref" href="auth-peer.html" title="21.9. Authentification Peer">Section 21.9</a>)
    lui est automatiquement substituée.
   </p></div><p>
   Les options de configuration suivantes sont supportées pour
   <code class="literal">ident</code> :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">map</code></span></dt><dd><p>
       Permet la mise en correspondance entre les noms système et base de données.
       Voir <a class="xref" href="auth-username-maps.html" title="21.2. Correspondances d'utilisateurs">Section 21.2</a> pour plus de détails.
      </p></dd></dl></div><p>
  </p><p>
   Le <span class="quote">« <span class="quote">protocole d'identification</span> »</span> est décrit dans la
   <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc1413" target="_top">RFC 1413</a>.
   Théoriquement, chaque système
   d'exploitation de type Unix contient un serveur ident
   qui écoute par défaut sur le port TCP 113. La fonctionnalité basique
   d'un serveur ident est de répondre aux questions telles que :
   <span class="quote">« <span class="quote">Quel utilisateur a initié la connexion qui sort du port
    <em class="replaceable"><code>X</code></em> et se connecte à mon port
    <em class="replaceable"><code>Y</code></em>?</span> »</span>.
   Puisque <span class="productname">PostgreSQL</span> connaît
   <em class="replaceable"><code>X</code></em> et <em class="replaceable"><code>Y</code></em> dès lors
   qu'une connexion physique est établie, il peut interroger le serveur
   ident de l'hôte du client qui se connecte et peut ainsi théoriquement
   déterminer l'utilisateur du système d'exploitation pour n'importe quelle
   connexion.
  </p><p>
   Le revers de cette procédure est qu'elle dépend de l'intégrité du
   client : si la machine cliente est douteuse ou compromise, un attaquant
   peut lancer n'importe quel programme sur le port 113 et retourner un nom
   d'utilisateur de son choix. Cette méthode d'authentification n'est, par
   conséquent, appropriée que dans le cas de réseaux fermés dans lesquels
   chaque machine cliente est soumise à un contrôle strict et dans lesquels
   les administrateurs système et de bases de données opèrent en étroite
   collaboration. En d'autres mots, il faut pouvoir faire confiance à la
   machine hébergeant le serveur d'identification. Cet avertissement doit
   être gardé à l'esprit :
   </p><div class="blockquote"><table border="0" class="blockquote" style="width: 100%; cellspacing: 0; cellpadding: 0;" summary="Block quote"><tr><td width="10%" valign="top"> </td><td width="80%" valign="top"><p>
     Le protocole d'identification n'a pas vocation à être un protocole
     d'autorisation ou de contrôle d'accès.
    </p></td><td width="10%" valign="top"> </td></tr><tr><td width="10%" valign="top"> </td><td colspan="2" align="right" valign="top">--<span class="attribution">RFC 1413</span></td></tr></table></div><p>
  </p><p>
   Certains serveurs ident ont une option non standard qui chiffre le nom de
   l'utilisateur retourné à l'aide d'une clé connue du seul administrateur
   de la machine dont émane la connexion. Cette option <span class="emphasis"><em>ne
    doit pas</em></span> être employée lorsque le serveur ident est utilisé avec
   <span class="productname">PostgreSQL</span> car <span class="productname">PostgreSQL</span>
   n'a aucun moyen de déchiffrer la chaîne renvoyée pour déterminer le nom réel
   de l'utilisateur.
  </p></div></div></body></html>