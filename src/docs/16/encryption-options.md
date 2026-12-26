<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>19.8. Options de chiffrement</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="preventing-server-spoofing.html" title="19.7. Empêcher l'usurpation de serveur (spoofing)" /><link rel="next" href="ssl-tcp.html" title="19.9. Connexions TCP/IP sécurisées avec SSL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Options de chiffrement</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="preventing-server-spoofing.html" title="19.7. Empêcher l'usurpation de serveur (spoofing)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime.html" title="Chapitre 19. Configuration du serveur et mise en place">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ssl-tcp.html" title="19.9. Connexions TCP/IP sécurisées avec SSL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">19.7. Empêcher l'usurpation de serveur (spoofing) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 19.9. Connexions TCP/IP sécurisées avec SSL</td></tr></table></div><div class="sect1" id="ENCRYPTION-OPTIONS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">19.8. Options de chiffrement <a href="#ENCRYPTION-OPTIONS" class="id_link">#</a></h2></div></div></div><a id="id-1.6.6.11.2" class="indexterm"></a><p>
<span class="productname">PostgreSQL</span> offre du chiffrement à différents niveaux
et offre une certaine flexibilité pour éviter que les données soient révélées
à cause d'un vol du serveur de la base de données, d'administrateurs peu scrupuleux
et de réseaux non sécurisés. Le chiffrement pourrait aussi être requis pour
sécuriser des données sensibles, par exemple des informations médicales ou des
transactions financières.
</p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Chiffrement du mot de passe</span></dt><dd><p>
Les mots de passe des utilisateurs de la base de données sont stockées
suivant des hachages (déterminés par la configuration du paramètre <a class="xref" href="runtime-config-connection.html#GUC-PASSWORD-ENCRYPTION">password_encryption</a>), donc l'administrateur ne peut pas
déterminer le mot de passe actuellement affecté à l'utilisateur. Si le
chiffrage MD5 ou SCRAM est utilisé pour l'authentification du client, le mot
de passe non chiffré n'est jamais, y compris temporairement, présent sur le
serveur parce que le client le chiffre avant de l'envoyer sur le réseau.
SCRAM est à préférer parce qu'il s'agit d'un standard Internet et qu'il
est bien plus sécurisé que le protocole d'authentification MD5 spécifique à
PostgreSQL.
</p></dd><dt><span class="term">chiffrement de colonnes spécifiques</span></dt><dd><p>
Le module <a class="xref" href="pgcrypto.html" title="F.28. pgcrypto -- fonctions de chiffrement">pgcrypto</a> autorise le stockage chiffré de certains
champs. Ceci est utile si seulement certaines données sont sensibles.
Le client fournit la clé, la donnée est déchiffrée sur
le serveur puis envoyée au client.
</p><p>
La donnée déchiffrée et la clé de déchiffrement sont présentes sur le serveur
pendant un bref moment où la donnée est déchiffrée, puis envoyée entre le
client et le serveur. Il y a donc un bref moment où la donnée et les
clés peuvent être interceptées par quelqu'un ayant un accès complet au
serveur de bases de données, tel que l'administrateur du système.
</p></dd><dt><span class="term">chiffrement de la partition de données</span></dt><dd><p>
Le chiffrement du stockage peut se réaliser au niveau du système de
fichiers ou au niveau du bloc. Les options de chiffrement des systèmes
de fichiers sous Linux incluent eCryptfs et EncFS, alors que FreeBSD
utilise PEFS. Les options de chiffrement au niveau bloc ou au niveau
disque incluent dm-crypt + LUKS sur Linux et les modules GEOM geli et
gbde sur FreeBSD. Beaucoup d'autres systèmes d'exploitation supportent
cette fonctionnalité, y compris Windows.
</p><p>
Ce mécanisme empêche les données non chiffrées d'être lues à partir des
lecteurs s'ils sont volés. Ceci ne protège pas contre les attaques quand
le système de fichiers est monté parce que, une fois monté, le système
d'exploitation fournit une vue non chiffrée des données. Néanmoins, pour
monter le système de fichiers, vous avez besoin d'un moyen pour fournir
la clé de chiffrement au système d'exploitation et, quelquefois, la clé
est stocké quelque part près de l'hôte qui monte le disque.
</p></dd><dt><span class="term">chiffrement des données sur le réseau</span></dt><dd><p>
Les connexions SSL chiffrent toutes les données envoyées sur le
réseau : le mot de passe, les requêtes et les données renvoyées. Le
fichier <code class="filename">pg_hba.conf</code> permet aux administrateurs de spécifier
quels hôtes peuvent utiliser des connexions non chiffrées (<code class="literal">host</code>)
et lesquels requièrent des connexions SSL (<code class="literal">hostssl</code>). De plus,
les clients peuvent spécifier qu'ils se connectent aux serveurs seulement
via SSL.
</p><p>
Les connexions chiffrées par GSSAPI chiffrent toutes les données
envoyées sur le réseau, dont les requêtes et les données renvoyées.
(Aucun mot de passe n'est envoyé sur le réseau).
Le fichier <code class="filename">pg_hba.conf</code> permet aux administrateurs
d'indiquer quels clients peuvent utiliser des connexions non chiffrées
(<code class="literal">host</code>) et lesquels nécessitent des connexions
chiffrées par GSSAPI (<code class="literal">hostgssenc</code>).
Les clients peuvent aussi préciser qu'ils ne se connecteront
qu'avec des connexions chiffrées par GSSAPI
(<code class="literal">gssencmode=require</code>).

</p><p>
<span class="application">Stunnel</span> ou
<span class="application">SSH</span> peuvent aussi
être utilisés pour chiffrer les transmissions.
</p></dd><dt><span class="term">Authentification de l'hôte SSL</span></dt><dd><p>
Il est possible que le client et le serveur fournissent des certificats
SSL à l'autre. Cela demande une configuration supplémentaire
de chaque côté mais cela fournit une vérification plus forte de l'identité
que la simple utilisation de mots de passe. Cela empêche un ordinateur de
se faire passer pour le serveur assez longtemps pour lire le mot de passe
envoyé par le client. Cela empêche aussi les attaques du type <span class="quote">« <span class="quote">man
in the middle</span> »</span> où un ordinateur, entre le client et le serveur,
prétend être le serveur, lit et envoie les données entre le client et le
serveur.
</p></dd><dt><span class="term">Chiffrement côté client</span></dt><dd><p>
Si vous n'avez pas confiance en l'administrateur système du serveur, il
est nécessaire
que le client crypte les données ; de cette façon, les données non
cryptées n'apparaissent jamais sur le serveur de la base de données. Les
données sont cryptées sur le client avant d'être envoyé au serveur, et les
résultats de la base de données doivent être décryptés sur le client avant
d'être utilisés.
</p></dd></dl></div></div></div></body></html>