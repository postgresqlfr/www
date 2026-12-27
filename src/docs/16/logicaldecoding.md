---
title: "Chapitre 49. Décodage logique (Logical Decoding)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-node">Décodage logique (Logical Decoding)</span><div class="supported-versions">Supported Versions: <a href="../18/logicaldecoding.html">18</a> / <a href="../17/logicaldecoding.html">17</a> / <strong>16</strong> / <a href="../15/logicaldecoding.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="bgworker.html" title="Chapitre 48. Processus en tâche de fond (background worker)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="server-programming.html" title="Partie V. Programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logicaldecoding-example.html" title="49.1. Exemples de décodage logique">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 48. Processus en tâche de fond (background worker) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 49.1. Exemples de décodage logique</td></tr></table></div></div>

## Chapitre 49\. Décodage logique (Logical Decoding) { id="LOGICALDECODING" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="logicaldecoding-example.html">49.1. Exemples de décodage logique</a></span></dt><dt><span class="sect1"><a href="logicaldecoding-explanation.html">49.2. Concepts de décodage logique</a></span></dt><dd><dl><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-EXPLANATION-LOG-DEC">49.2.1. Décodage logique</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-REPLICATION-SLOTS">49.2.2. Slots de réplication</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-EXPLANATION-OUTPUT-PLUGINS">49.2.3. Plugins de sortie</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-explanation.html#LOGICALDECODING-EXPLANATION-EXPORTED-SNAPSHOTS">49.2.4. Instantanés exportés</a></span></dt></dl></dd><dt><span class="sect1"><a href="logicaldecoding-walsender.html">49.3. Interface du protocole de réplication par flux</a></span></dt><dt><span class="sect1"><a href="logicaldecoding-sql.html">49.4. Interface <acronym class="acronym">SQL</acronym> de décodage logique</a></span></dt><dt><span class="sect1"><a href="logicaldecoding-catalogs.html">49.5. Catalogues systèmes liés au décodage logique</a></span></dt><dt><span class="sect1"><a href="logicaldecoding-output-plugin.html">49.6. Plugins de sortie de décodage logique</a></span></dt><dd><dl><dt><span class="sect2"><a href="logicaldecoding-output-plugin.html#LOGICALDECODING-OUTPUT-INIT">49.6.1. Fonction d'initialisation</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-output-plugin.html#LOGICALDECODING-CAPABILITIES">49.6.2. Capacités</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-output-plugin.html#LOGICALDECODING-OUTPUT-MODE">49.6.3. Modes de sortie</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-output-plugin.html#LOGICALDECODING-OUTPUT-PLUGIN-CALLBACKS">49.6.4. Callbacks de plugin de sortie</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-output-plugin.html#LOGICALDECODING-OUTPUT-PLUGIN-OUTPUT">49.6.5. Fonction pour produire une sortie</a></span></dt></dl></dd><dt><span class="sect1"><a href="logicaldecoding-writer.html">49.7. Écrivains de sortie de décodage logique</a></span></dt><dt><span class="sect1"><a href="logicaldecoding-synchronous.html">49.8. Support de la réplication synchrone pour le décodage logique</a></span></dt><dd><dl><dt><span class="sect2"><a href="logicaldecoding-synchronous.html#LOGICALDECODING-SYNCHRONOUS-OVERVIEW">49.8.1. Aperçu</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-synchronous.html#LOGICALDECODING-SYNCHRONOUS-CAVEATS">49.8.2. Mises en garde</a></span></dt></dl></dd><dt><span class="sect1"><a href="logicaldecoding-streaming.html">49.9. Envoi en flux de grosses transactions pour le décodage logique</a></span></dt><dt><span class="sect1"><a href="logicaldecoding-two-phase-commits.html">49.10. Support du Two-phase commit pour le décodage logique</a></span></dt></dl></div><a id="id-1.8.14.2" class="indexterm"></a><p>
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
  voir <a class="xref" href="protocol-replication.html" title="55.4. Protocole de réplication en flux">Section 55.4</a> et <a class="xref" href="logicaldecoding-walsender.html" title="49.3. Interface du protocole de réplication par flux">Section 49.3</a>), soit en appelant des fonctions en
  SQL (voir <a class="xref" href="logicaldecoding-sql.html" title="49.4. Interface SQL de décodage logique">Section 49.4</a>). Il est également possible
  d'écrire de nouvelles méthodes de consommation de sortie d'un slot de
  réplication sans modifier le code du moteur (voir <a class="xref" href="logicaldecoding-writer.html" title="49.7. Écrivains de sortie de décodage logique">Section 49.7</a>).
 </p></div>
