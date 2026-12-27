---
title: "Chapitre 55. Protocole Frontend/Backend"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Protocole Frontend/Backend</span><div class="supported-versions">Supported Versions: <a href="../18/protocol.html">18</a> / <a href="../17/protocol.html">17</a> / <strong>16</strong> / <a href="../15/protocol.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-views.html" title="54.35. pg_views">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="internals.html" title="Partie VII. Internes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="protocol-overview.html" title="55.1. Aperçu">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.35. <code class="structname">pg_views</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 55.1. Aperçu</td></tr></table></div></div>

## Chapitre 55\. Protocole Frontend/Backend { id="PROTOCOL" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="protocol-overview.html">55.1. Aperçu</a></span></dt><dd><dl><dt><span class="sect2"><a href="protocol-overview.html#PROTOCOL-MESSAGE-CONCEPTS">55.1.1. Aperçu des messages</a></span></dt><dt><span class="sect2"><a href="protocol-overview.html#PROTOCOL-QUERY-CONCEPTS">55.1.2. Aperçu des requêtes étendues</a></span></dt><dt><span class="sect2"><a href="protocol-overview.html#PROTOCOL-FORMAT-CODES">55.1.3. Formats et codes de format</a></span></dt></dl></dd><dt><span class="sect1"><a href="protocol-flow.html">55.2. Flot de messages</a></span></dt><dd><dl><dt><span class="sect2"><a href="protocol-flow.html#PROTOCOL-FLOW-START-UP">55.2.1. Démarrage (Start-up)</a></span></dt><dt><span class="sect2"><a href="protocol-flow.html#PROTOCOL-FLOW-SIMPLE-QUERY">55.2.2. Requête simple</a></span></dt><dt><span class="sect2"><a href="protocol-flow.html#PROTOCOL-FLOW-EXT-QUERY">55.2.3. Requête étendue</a></span></dt><dt><span class="sect2"><a href="protocol-flow.html#PROTOCOL-FLOW-PIPELINING">55.2.4. Pipelines</a></span></dt><dt><span class="sect2"><a href="protocol-flow.html#PROTOCOL-FLOW-FUNCTION-CALL">55.2.5. Appel de fonction (<span class="foreignphrase"><em class="foreignphrase">Function Call</em></span>)</a></span></dt><dt><span class="sect2"><a href="protocol-flow.html#PROTOCOL-COPY">55.2.6. Opérations COPY</a></span></dt><dt><span class="sect2"><a href="protocol-flow.html#PROTOCOL-ASYNC">55.2.7. Opérations asynchrones</a></span></dt><dt><span class="sect2"><a href="protocol-flow.html#PROTOCOL-FLOW-CANCELING-REQUESTS">55.2.8. Annuler des requêtes en cours</a></span></dt><dt><span class="sect2"><a href="protocol-flow.html#PROTOCOL-FLOW-TERMINATION">55.2.9. Arrêt</a></span></dt><dt><span class="sect2"><a href="protocol-flow.html#PROTOCOL-FLOW-SSL">55.2.10. Chiffrement <acronym class="acronym">SSL</acronym> de la session</a></span></dt><dt><span class="sect2"><a href="protocol-flow.html#PROTOCOL-FLOW-GSSAPI">55.2.11. Chiffrement <acronym class="acronym">GSSAPI</acronym> des sessions</a></span></dt></dl></dd><dt><span class="sect1"><a href="sasl-authentication.html">55.3. Authentification SASL</a></span></dt><dd><dl><dt><span class="sect2"><a href="sasl-authentication.html#SASL-SCRAM-SHA-256">55.3.1. Authentification SCRAM-SHA-256</a></span></dt></dl></dd><dt><span class="sect1"><a href="protocol-replication.html">55.4. Protocole de réplication en flux</a></span></dt><dt><span class="sect1"><a href="protocol-logical-replication.html">55.5. Logical Streaming Replication Protocol</a></span></dt><dd><dl><dt><span class="sect2"><a href="protocol-logical-replication.html#PROTOCOL-LOGICAL-REPLICATION-PARAMS">55.5.1. Paramètres de la réplication logique en flux</a></span></dt><dt><span class="sect2"><a href="protocol-logical-replication.html#PROTOCOL-LOGICAL-MESSAGES">55.5.2. Messages du protocole de réplication logique</a></span></dt><dt><span class="sect2"><a href="protocol-logical-replication.html#PROTOCOL-LOGICAL-MESSAGES-FLOW">55.5.3. Flot des messages du protocole de réplication logique</a></span></dt></dl></dd><dt><span class="sect1"><a href="protocol-message-types.html">55.6. Types de données des messages</a></span></dt><dt><span class="sect1"><a href="protocol-message-formats.html">55.7. Formats de message</a></span></dt><dt><span class="sect1"><a href="protocol-error-fields.html">55.8. Champs des messages d'erreur et de notification</a></span></dt><dt><span class="sect1"><a href="protocol-logicalrep-message-formats.html">55.9. Formats des messages de la réplication logique</a></span></dt><dt><span class="sect1"><a href="protocol-changes.html">55.10. Résumé des changements depuis le protocole 2.0</a></span></dt></dl></div><a id="id-1.10.6.2" class="indexterm"></a><p>
  <span class="productname">PostgreSQL</span> utilise un protocole de messages pour la
  communication entre le <span class="foreignphrase"><em class="foreignphrase">frontend</em></span> et le
  <span class="foreignphrase"><em class="foreignphrase">backend</em></span> (clients et serveurs). Le protocole
  est supporté sur <acronym class="acronym">TCP/IP</acronym> et aussi sur les sockets de domaine
  Unix. Le numéro de port 5432 a été enregistré auprès de l'IANA comme numéro de port
  TCP attribué pour les serveurs utilisant ce protocole, mais, en pratique, tout
  numéro de port non privilégié peut être utilisé.
 </p><p>
  Ce document décrit la version 3.0 de ce protocole, implémenté dans
  <span class="productname">PostgreSQL</span> 7.4 et ses versions ultérieures. Pour la
  description des versions précédentes du protocole, voir les versions
  précédentes de la documentation <span class="productname">PostgreSQL</span>. Un
  serveur peut accepter plusieurs versions du protocole.  Le message
  <span class="foreignphrase"><em class="foreignphrase">startup-request</em></span> initial indique au serveur la
  version du protocole que le client essaie d'utiliser. Si la version majeure
  demandée par le client n'est pas comprise par le serveur, la connexion sera
  rejetée (par exemple, cela surviendrait si le client demandait la version 4.0
  du protocole, qui n'existe pas au moment de l'écriture de ce chapitre). Si la
  version mineure demandée par le client n'est pas acceptée par le serveur (par
  exemple si le client réclame la version 3.1 mais que le serveur n'accepte que
  la version 3.0), le serveur peut soit rejeter la connexion soit répondre avec
  un message <code class="literal">NegotiateProtocolVersion</code> contenant la version
  mineure la plus haute qu'il accepte pour ce protocole.  Le client peut ensuite
  choisir soit de tenter une nouvelle connexion avec la version indiquée du
  protocole soit annuler la connexion.
 </p><p>
   Pour servir plusieurs clients avec efficacité, le serveur lance un nouveau
   processus <span class="quote">« <span class="quote">backend</span> »</span> pour chaque backend. Dans l'implémentation
   actuelle, un nouveau processus fils est créé immédiatement après la détection
   d'une connexion entrante.  Cependant, ceci est transparent pour le protocole.
   Pour le protocole, les termes <span class="quote">« <span class="quote">backend</span> »</span> et <span class="quote">« <span class="quote">server</span> »</span>
   sont interchangeables ; de la même façon, les termes
   <span class="quote">« <span class="quote">frontend</span> »</span> et <span class="quote">« <span class="quote">client</span> »</span> sont interchangeables.
  </p></div>
