<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>19.10. Connexions TCP/IP sécurisées avec le chiffrage GSSAPI</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ssl-tcp.html" title="19.9. Connexions TCP/IP sécurisées avec SSL" /><link rel="next" href="ssh-tunnels.html" title="19.11. Connexions TCP/IP sécurisées avec des tunnels ssh tunnels" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Connexions TCP/IP sécurisées avec le chiffrage GSSAPI</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ssl-tcp.html" title="19.9. Connexions TCP/IP sécurisées avec SSL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ssh-tunnels.html" title="19.11. Connexions TCP/IP sécurisées avec des tunnels&#10;ssh tunnels">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">19.9. Connexions TCP/IP sécurisées avec SSL </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 19.11. Connexions TCP/IP sécurisées avec des tunnels
<span class="application">ssh</span> tunnels</td></tr></table></div><div class="sect1" id="GSSAPI-ENC"><div class="titlepage"><div><div><h2 class="title" style="clear: both">19.10. Connexions TCP/IP sécurisées avec le chiffrage GSSAPI <a href="#GSSAPI-ENC" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="gssapi-enc.html#GSSAPI-SETUP">19.10.1. Mise en place de base</a></span></dt></dl></div><a id="id-1.6.6.13.2" class="indexterm"></a><p>
<span class="productname">PostgreSQL</span> a aussi un support natif de
<acronym class="acronym">GSSAPI</acronym> pour améliorer la sécurité en chiffrant
les communications client/serveur.
Cela requiert que soit installée une implémentation de
<acronym class="acronym">GSSAPI</acronym> (comme MIT Kerberos) à la fois sur le client et
le serveur, et que le support dans <span class="productname">PostgreSQL</span>
soit activé à la compilation (voir <a class="xref" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Chapitre 17</a>).
</p><div class="sect2" id="GSSAPI-SETUP"><div class="titlepage"><div><div><h3 class="title">19.10.1. Mise en place de base <a href="#GSSAPI-SETUP" class="id_link">#</a></h3></div></div></div><p>
Le serveur <span class="productname">PostgreSQL</span> écoutera
sur le même port TCP à la fois les connexions normales
et celles chiffrées par <acronym class="acronym">GSSAPI</acronym>, et négociera
avec chaque client désirant se connecter s'il faut utiliser
<acronym class="acronym">GSSAPI</acronym> pour le chiffrage (et l'authentification).
Par défaut, cette décision est celle du client (ce qui signifie
qu'un attaquant peut en dégrader le niveau) ; voir
<a class="xref" href="auth-pg-hba-conf.html" title="21.1. Le fichier pg_hba.conf">Section 21.1</a> sur comment configurer le serveur
pour exiger l'utilisation de <acronym class="acronym">GSSAPI</acronym> pour tout ou
partie des connexions.
</p><p>
    Lors de l'utilisation de <acronym class="acronym">GSSAPI</acronym> pour le chiffrement, il
    est commun d'utiliser <acronym class="acronym">GSSAPI</acronym> aussi pour
    l'authentification car les mécanismes sous-jacents détermineront les
    identités du client et du serveur (d'après l'implémentation
    <acronym class="acronym">GSSAPI</acronym>) dans tous les cas. Ceci n'est pas requis. Une
    autre méthode d'authentification <span class="productname">PostgreSQL</span>
    peut être utilisée pour réaliser les vérifications supplémentaires.
   </p><p>
À part la configuration de cette négociation, <acronym class="acronym">GSSAPI</acronym>
ne requiert aucune configuration au-delà de ce qui est nécessaire pour
l'authentification GSSAPI. (Pour plus d'informations sur sa mise
en place, voir <a class="xref" href="gssapi-auth.html" title="21.6. Authentification GSSAPI">Section 21.6</a>.)
</p></div></div></div></body></html>