---
title: "18.1. Compte utilisateur PostgreSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Compte utilisateur <span class="productname">PostgreSQL</span></span><div class="supported-versions">Supported Versions: <a href="../18/postgres-user.html">18</a> / <strong>17</strong> / <a href="../16/postgres-user.html">16</a> / <a href="../15/postgres-user.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="creating-cluster.html" title="18.2. Créer un groupe de base de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 18. Configuration du serveur et mise en place </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 18.2. Créer un groupe de base de données</td></tr></table></div></div>

## 18\.1\. Compte utilisateur <span class="productname">PostgreSQL</span> { id="POSTGRES-USER" }

<div class="pgContent"><a id="id-1.6.5.4.2" class="indexterm"></a><p>
   Comme avec tout démon serveur accessible au monde externe, il est conseillé
   de lancer <span class="productname">PostgreSQL</span> sous un compte utilisateur
   séparé. Ce compte devrait seulement être le propriétaire des données gérées
   par le serveur et ne devrait pas être partagé avec d'autres démons (par
   exemple, utiliser l'utilisateur <code class="literal">nobody</code> est une mauvaise
   idée). En particulier, il est conseillé que ce compte utilisateur ne soit
   pas le propriétaire des exécutables du serveur
   <span class="productname">PostgreSQL</span> pour s'assurer qu'un processus
   serveur compromis ne pourra pas modifier ces exécutables.
  </p><p>
   Les versions pré-packagées de <span class="productname">PostgreSQL</span> créera
   habituellement un compte utilisateur convenable, automatiquement, lors de
   l'installation du paquet.
  </p><p>
   Pour ajouter un compte utilisateur Unix, jetez un œil à la commande
   <code class="command">useradd</code> ou <code class="command">adduser</code> de votre système.
   Le nom de l'utilisateur <span class="systemitem">postgres</span> est souvent utilisé
   et l'est sur tout le livre, mais vous pouvez utiliser un autre nom si vous le
   souhaitez.
  </p></div>
