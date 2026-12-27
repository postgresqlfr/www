---
title: "Chapitre 47. Décodage logique (Logical Decoding)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-node">Décodage logique (Logical Decoding)</span><div class="supported-versions">Supported Versions: <a href="../18/logicaldecoding.html">18</a> / <strong>17</strong> / <a href="../16/logicaldecoding.html">16</a> / <a href="../15/logicaldecoding.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="bgworker.html" title="Chapitre 46. Processus en tâche de fond (background worker)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="server-programming.html" title="Partie V. Programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logicaldecoding-example.html" title="47.1. Exemples de décodage logique">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 46. Processus en tâche de fond (background worker) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 47.1. Exemples de décodage logique</td></tr></table></div></div>

## Chapitre 47\. Décodage logique (Logical Decoding) { id="LOGICALDECODING" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="logicaldecoding-example.html">47.1. Exemples de décodage logique</a></span></dt><dt><span class="sect1"><a href="logicaldecoding-explanation.html">47.2. Concepts de décodage logique</a></span></dt><dd><dl><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-EXPLANATION-LOG-DEC">47.2.1. Décodage logique</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-REPLICATION-SLOTS">47.2.2. Slots de réplication</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-REPLICATION-SLOTS-SYNCHRONIZATION">47.2.3. Synchronisation du slot de réplication</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-EXPLANATION-OUTPUT-PLUGINS">47.2.4. Plugins de sortie</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-EXPLANATION-EXPORTED-SNAPSHOTS">47.2.5. Instantanés exportés</a></span></dt></dl></dd><dt><span class="sect1"><a href="logicaldecoding-walsender.html">47.3. Interface du protocole de réplication par flux</a></span></dt><dt><span class="sect1"><a href="logicaldecoding-sql.html">47.4. Interface <acronym class="acronym">SQL</acronym> de décodage logique</a></span></dt><dt><span class="sect1"><a href="logicaldecoding-catalogs.html">47.5. Catalogues systèmes liés au décodage logique</a></span></dt><dt><span class="sect1"><a href="logicaldecoding-output-plugin.html">47.6. Plugins de sortie de décodage logique</a></span></dt><dd><dl><dt><span class="sect2"><a href="logicaldecoding-output-plugin.html#LOGICALDECODING-OUTPUT-INIT">47.6.1. Fonction d'initialisation</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-output-plugin.html#LOGICALDECODING-CAPABILITIES">47.6.2. Capacités</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-output-plugin.html#LOGICALDECODING-OUTPUT-MODE">47.6.3. Modes de sortie</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-output-plugin.html#LOGICALDECODING-OUTPUT-PLUGIN-CALLBACKS">47.6.4. Callbacks de plugin de sortie</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-output-plugin.html#LOGICALDECODING-OUTPUT-PLUGIN-OUTPUT">47.6.5. Fonction pour produire une sortie</a></span></dt></dl></dd><dt><span class="sect1"><a href="logicaldecoding-writer.html">47.7. Écrivains de sortie de décodage logique</a></span></dt><dt><span class="sect1"><a href="logicaldecoding-synchronous.html">47.8. Support de la réplication synchrone pour le décodage logique</a></span></dt><dd><dl><dt><span class="sect2"><a href="logicaldecoding-synchronous.html#LOGICALDECODING-SYNCHRONOUS-OVERVIEW">47.8.1. Aperçu</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-synchronous.html#LOGICALDECODING-SYNCHRONOUS-CAVEATS">47.8.2. Mises en garde</a></span></dt></dl></dd><dt><span class="sect1"><a href="logicaldecoding-streaming.html">47.9. Envoi en flux de grosses transactions pour le décodage logique</a></span></dt><dt><span class="sect1"><a href="logicaldecoding-two-phase-commits.html">47.10. Support du Two-phase commit pour le décodage logique</a></span></dt></dl></div><a id="id-1.8.14.2" class="indexterm"></a><p>
  PostgreSQL fournit une infrastructure pour envoyer par flux les
  modifications effectuées en SQL à des consommateurs externes. Cette
  fonctionnalité peut être utilisée dans plusieurs buts, y compris pour des
  solutions de réplication ou d'audit.
 </p><p>
  Les changements sont envoyés dans des flux identifiés par des slots de
  réplication logique.
 </p><p>
  Le format dans lequel ces changements sont envoyés est déterminé par le
  plugin de sortie utilisé. Un plugin d'exemple est fourni dans la
  distribution de PostgreSQL. Des plugins additionnels peuvent être écrits
  pour étendre le choix des formats de sortie disponibles sans modifier une
  seule ligne de code du moteur. Chaque plugin de sortie a accès à chaque
  nouvelle ligne individuelle produite par les commandes
  <code class="command">INSERT</code>, ainsi que les nouvelles versions de lignes
  créées par les commandes <code class="command">UPDATE</code>. La disponibilité des
  anciennes versions des lignes dépend de l'identité de réplica configurée
  (voir <a class="xref" href="sql-altertable.html#SQL-ALTERTABLE-REPLICA-IDENTITY"><code class="literal">REPLICA IDENTITY</code></a>).
 </p><p>
  Les changements peuvent être consommés soit en utilisant le protocole de
  réplication par flux (<span class="foreignphrase"><em class="foreignphrase">streaming</em></span>,
  voir <a class="xref" href="protocol-replication.html" title="53.4. Protocole de réplication en flux">Section 53.4</a> et <a class="xref" href="logicaldecoding-walsender.html" title="47.3. Interface du protocole de réplication par flux">Section 47.3</a>), soit en appelant des fonctions en
  SQL (voir <a class="xref" href="logicaldecoding-sql.html" title="47.4. Interface SQL de décodage logique">Section 47.4</a>). Il est également possible
  d'écrire de nouvelles méthodes de consommation de sortie d'un slot de
  réplication sans modifier le code du moteur (voir <a class="xref" href="logicaldecoding-writer.html" title="47.7. Écrivains de sortie de décodage logique">Section 47.7</a>).
 </p></div>
