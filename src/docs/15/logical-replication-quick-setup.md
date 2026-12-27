---
title: "31.11. Démarrage rapide"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Démarrage rapide</span><div class="supported-versions">Supported Versions: <a href="../18/logical-replication-quick-setup.html">18</a> / <a href="../17/logical-replication-quick-setup.html">17</a> / <a href="../16/logical-replication-quick-setup.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication-config.html" title="31.10. Paramètres de configuration">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 31. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="jit.html" title="Chapitre 32. JIT (compilation à la volée)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">31.10. Paramètres de configuration </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 32. <acronym class="acronym">JIT</acronym> (compilation à la volée)</td></tr></table></div></div>

## 31\.11\. Démarrage rapide { id="LOGICAL-REPLICATION-QUICK-SETUP" }

<div class="pgContent"><p>
   En premier, définissez les options de configurations dans le fichier
   <code class="filename">postgresql.conf</code> :
   </p><pre class="programlisting">wal_level = logical</pre><p>
   La valeur par défaut des autres paramètres est suffisante pour une mise en
   place de base.
  </p><p>
   Le fichier <code class="filename">pg_hba.conf</code> doit être mis à jour pour
   autoriser la réplication (les valeurs dépendent de la configuration réelle de
   votre réseau et de l'utilisateur dont vous disposerez pour vous
   connecter) :
   </p><pre class="programlisting">host     all     repuser     0.0.0.0/0     md5</pre><p>
  </p><p>
   Ensuite sur la base du publieur :
   </p><pre class="programlisting">
CREATE PUBLICATION mypub FOR TABLE users, departments;
   </pre><p>
  </p><p>
   Et sur la base abonnée :
   </p><pre class="programlisting">
CREATE SUBSCRIPTION mysub CONNECTION 'dbname=foo host=bar user=repuser' PUBLICATION mypub;
   </pre><p>
  </p><p>
   Les instructions précédentes vont démarrer le processus de réplication, qui
   va réaliser la synchronisation initiale du contenu des tables
   <code class="literal">users</code> et <code class="literal">departments</code> et qui commencera
   ensuite à répliquer les changements de manière incrémentale sur ces tables.
  </p></div>
