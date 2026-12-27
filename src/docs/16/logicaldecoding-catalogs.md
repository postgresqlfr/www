---
title: "49.5. Catalogues systèmes liés au décodage logique"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="logicaldecoding.html">Décodage logique (Logical Decoding)</a></span> » <span class="breadcrumb-node">Catalogues systèmes liés au décodage logique</span><div class="supported-versions">Supported Versions: <a href="../18/logicaldecoding-catalogs.html">18</a> / <a href="../17/logicaldecoding-catalogs.html">17</a> / <strong>16</strong> / <a href="../15/logicaldecoding-catalogs.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logicaldecoding-sql.html" title="49.4. Interface SQL de décodage logique">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logicaldecoding-output-plugin.html" title="49.6. Plugins de sortie de décodage logique">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">49.4. Interface <acronym class="acronym">SQL</acronym> de décodage logique </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 49.6. Plugins de sortie de décodage logique</td></tr></table></div></div>

## 49\.5\. Catalogues systèmes liés au décodage logique { id="LOGICALDECODING-CATALOGS" }

<div class="pgContent"><p>
   Les vues <a class="link" href="view-pg-replication-slots.html" title="54.19. pg_replication_slots"><code class="structname">
   pg_replication_slots</code></a> et <a class="link" href="monitoring-stats.html#MONITORING-PG-STAT-REPLICATION-VIEW" title="28.2.4. pg_stat_replication">
   <code class="structname">pg_stat_replication</code></a> fournissent
   respectivement des informations sur l'état courant des slots de
   réplication et des connexions de réplication en flux. Ces vues
   s'appliquent à la fois à la réplication physique et logique. La vue <a class="link" href="monitoring-stats.html#MONITORING-PG-STAT-REPLICATION-SLOTS-VIEW" title="28.2.5. pg_stat_replication_slots">
   <code class="structname">pg_stat_replication_slots</code></a> fournit des
   statistiques sur les slots de réplication logiques.
  </p></div>
