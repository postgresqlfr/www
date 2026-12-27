---
title: "27.3. Visualiser les verrous"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="monitoring.html">Superviser l'activité de la base de données</a></span> » <span class="breadcrumb-node">Visualiser les verrous</span><div class="supported-versions">Supported Versions: <a href="../18/monitoring-locks.html">18</a> / <strong>17</strong> / <a href="../16/monitoring-locks.html">16</a> / <a href="../15/monitoring-locks.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="monitoring-stats.html" title="27.2. Le système de statistiques cumulatives">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="monitoring.html" title="Chapitre 27. Superviser l'activité de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="progress-reporting.html" title="27.4. Rapporter la progression">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">27.2. Le système de statistiques cumulatives </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 27.4. Rapporter la progression</td></tr></table></div></div>

## 27\.3\. Visualiser les verrous { id="MONITORING-LOCKS" }

<div class="pgContent"><a id="id-1.6.14.8.2" class="indexterm"></a><p>
   Un autre outil utile pour surveiller l'activité des bases de données est la
   table système <code class="structname">pg_locks</code>. Elle permet à
   l'administrateur système de visualiser des informations sur les verrous
   restant dans le gestionnaire des verrous. Par exemple, cette fonctionnalité
   peut être utilisée pour :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Visualiser tous les verrous en cours, tous les verrous sur les relations
      d'une base de données particulière ou tous les verrous détenus par une
      session <span class="productname">PostgreSQL</span> particulière.
     </p></li><li class="listitem"><p>
      Déterminer la relation de la base de données disposant de la plupart des
      verrous non autorisés (et qui, du coup, pourraient être une source de
      contention parmi les clients de la base de données).
     </p></li><li class="listitem"><p>
      Déterminer l'effet de la contention des verrous sur les performances
      générales des bases de données, ainsi que l'échelle dans laquelle varie la
      contention sur le trafic de la base de données.
     </p></li></ul></div><p>

   Les détails sur la vue <code class="structname">pg_locks</code> apparaissent dans la
   <a class="xref" href="view-pg-locks.html" title="52.12. pg_locks">Section 52.12</a>. Pour plus d'informations sur les verrous et
   la gestion des concurrences avec <span class="productname">PostgreSQL</span>,
   référez-vous au <a class="xref" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">Chapitre 13</a>.
  </p></div>
