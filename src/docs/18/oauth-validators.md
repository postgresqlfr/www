---
title: "Chapitre 50. Modules de validation OAuth"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-node">Modules de validation OAuth</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="archive-module-callbacks.html" title="49.2. Fonctions de support d'un module d'archivage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="server-programming.html" title="Partie V. Programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="oauth-validator-design.html" title="50.1. Concevoir un module de validation de manière sécurisée">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">49.2. Fonctions de support d'un module d'archivage </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 50.1. Concevoir un module de validation de manière sécurisée</td></tr></table></div></div>

## Chapitre 50\. Modules de validation OAuth { id="OAUTH-VALIDATORS" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="oauth-validator-design.html">50.1. Concevoir un module de validation de manière sécurisée</a></span></dt><dd><dl><dt><span class="sect2"><a href="oauth-validator-design.html#OAUTH-VALIDATOR-DESIGN-RESPONSIBILITIES">50.1.1. Responsabilités du validateur</a></span></dt><dt><span class="sect2"><a href="oauth-validator-design.html#OAUTH-VALIDATOR-DESIGN-GUIDELINES">50.1.2. Recommandations générales de développement</a></span></dt><dt><span class="sect2"><a href="oauth-validator-design.html#OAUTH-VALIDATOR-DESIGN-USERMAP-DELEGATION">50.1.3. Autorisation des utilisateurs (Délégation via usermap)</a></span></dt></dl></dd><dt><span class="sect1"><a href="oauth-validator-init.html">50.2. Fonctions d'initialisation</a></span></dt><dt><span class="sect1"><a href="oauth-validator-callbacks.html">50.3. Fonctions callbacks du validateur OAuth</a></span></dt><dd><dl><dt><span class="sect2"><a href="oauth-validator-callbacks.html#OAUTH-VALIDATOR-CALLBACK-STARTUP">50.3.1. Callback d'initialisation (Startup)</a></span></dt><dt><span class="sect2"><a href="oauth-validator-callbacks.html#OAUTH-VALIDATOR-CALLBACK-VALIDATE">50.3.2. Callback de validation</a></span></dt><dt><span class="sect2"><a href="oauth-validator-callbacks.html#OAUTH-VALIDATOR-CALLBACK-SHUTDOWN">50.3.3. Callback d'arrêt (Shutdown)</a></span></dt></dl></dd></dl></div><a id="id-1.8.17.2" class="indexterm"></a><p>
  <span class="productname">PostgreSQL</span> fournit une infrastructure permettant de créer
  des modules personnalisés pour effectuer la validation côté serveur des jetons
  de porteur OAuth. Les implémentations d'OAuth étant extrêmement variées, et la
  validation des jetons fortement dépendante de l'émetteur, le serveur ne peut pas
  vérifier lui-même le jeton ; les modules de validation assurent l'intégration entre
  le serveur et le fournisseur OAuth utilisé.
 </p><p>
  Les modules de validation OAuth doivent au minimum contenir une fonction
  d'initialisation (voir <a class="xref" href="oauth-validator-init.html" title="50.2. Fonctions d'initialisation">Section 50.2</a>) ainsi que le callback
  requis pour effectuer la validation (voir <a class="xref" href="oauth-validator-callbacks.html#OAUTH-VALIDATOR-CALLBACK-VALIDATE" title="50.3.2. Callback de validation">Section 50.3.2</a>).
 </p><div class="warning"><h3 class="title">Avertissement</h3><p>
   Un validateur mal implémenté pourrait autoriser l'accès à des utilisateurs non
   autorisés, compromettant ainsi la sécurité du serveur. La mise en œuvre correcte
   est donc cruciale. Voir <a class="xref" href="oauth-validator-design.html" title="50.1. Concevoir un module de validation de manière sécurisée">Section 50.1</a> pour les
   considérations de conception.
  </p></div></div>
