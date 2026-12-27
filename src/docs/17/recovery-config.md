---
title: "O.1. fichier recovery.conf intégré à postgresql.conf"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="appendix-obsolete.html">Fonctionnalités obsolètes ou renommées</a></span> » <span class="breadcrumb-node">fichier <code class="filename">recovery.conf</code> intégré à <code class="filename">postgresql.conf</code></span><div class="supported-versions">Supported Versions: <a href="../18/recovery-config.html">18</a> / <strong>17</strong> / <a href="../16/recovery-config.html">16</a> / <a href="../15/recovery-config.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="appendix-obsolete.html" title="Annexe O. Fonctionnalités obsolètes ou renommées">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="appendix-obsolete.html" title="Annexe O. Fonctionnalités obsolètes ou renommées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="default-roles.html" title="O.2. Les rôles par défaut sont renommés en rôles prédéfinis">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Annexe O. Fonctionnalités obsolètes ou renommées </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> O.2. Les rôles par défaut sont renommés en rôles prédéfinis</td></tr></table></div></div>

## O\.1\. fichier <code class="filename">recovery\.conf</code> intégré à <code class="filename">postgresql\.conf</code> { id="RECOVERY-CONFIG" }

<div class="pgContent"><a id="id-1.11.16.3.2" class="indexterm"></a><p>
    PostgreSQL 11 et les versions antérieures utilisaient un fichier de
    configuration nommé <code class="filename">recovery.conf</code>
    <a id="id-1.11.16.3.3.2" class="indexterm"></a> pour gérer les
    réplicas et standbys. Le support de ce fichier a été supprimé dans
    PostgreSQL 12. Voir les <a class="link" href="release-prior.html" title="E.13. Versions précédentes">notes de version de
    PostgreSQL 12</a> pour les détails sur ce changement.
   </p><p>
    À partir de PostgreSQL 12, <a class="link" href="continuous-archiving.html" title="25.3. Archivage continu et récupération d'un instantané (PITR)">la
    restauration d'archive, la réplication en flux et le PITR</a> sont
    configurés en utilisant <a class="link" href="runtime-config-replication.html#RUNTIME-CONFIG-REPLICATION-STANDBY" title="19.6.3. Serveurs secondaire/standby">les paramètres de
    configuration normaux de serveur</a>. Ces paramètres sont configurés
    dans le fichier <code class="filename">postgresql.conf</code> ou via <a class="link" href="sql-altersystem.html" title="ALTER SYSTEM">ALTER SYSTEM</a> comme tout autre paramètre.
   </p><p>
    Le serveur ne démarrera pas si un fichier
    <code class="filename">recovery.conf</code> existe.
   </p><p>
    PostgreSQL 15 et les versions antérieures ont un paramètre
    <code class="literal">promote_trigger_file</code>, ou
    <code class="literal">trigger_file</code> avant la version 12.
    Utilisez <code class="command">pg_ctl promote</code> ou appelez
    <code class="function">pg_promote()</code> pour promouvoir un standby.
   </p><p>
    Le paramètre
    <code class="literal">standby_mode</code>
    <a id="id-1.11.16.3.7.2" class="indexterm"></a>
    a été supprimé. Un fichier <code class="filename">standby.signal</code> est utilisé
    à la place dans le répertoire des données. Voir <a class="xref" href="warm-standby.html#STANDBY-SERVER-OPERATION" title="26.2.2. Fonctionnement du serveur secondaire">Fonctionnement du Serveur de Standby</a> pour les détails.
   </p></div>
