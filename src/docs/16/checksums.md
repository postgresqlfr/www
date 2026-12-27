---
title: "30.2. Sommes de contrôle pour les données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="wal.html">Fiabilité et journaux de transaction</a></span> » <span class="breadcrumb-node">Sommes de contrôle pour les données</span><div class="supported-versions">Supported Versions: <a href="../18/checksums.html">18</a> / <a href="../17/checksums.html">17</a> / <strong>16</strong> / <a href="../15/checksums.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="wal-reliability.html" title="30.1. Fiabilité">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="wal-intro.html" title="30.3. Write-Ahead Logging (WAL)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">30.1. Fiabilité </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 30.3. Write-Ahead Logging (<acronym class="acronym">WAL</acronym>)</td></tr></table></div></div>

## 30\.2\. Sommes de contrôle pour les données { id="CHECKSUMS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="checksums.html#CHECKSUMS-OFFLINE-ENABLE-DISABLE">30.2.1. Vérification hors ligne des sommes de contrôle</a></span></dt></dl></div><a id="id-1.6.17.4.2" class="indexterm"></a><p>
   Par défaut, les blocs de données ne sont pas protégées par des sommes de
   contrôle, mais ceci peut être activé en option pour une instance.  Une fois
   activé, chaque bloc de données inclut une somme de contrôle qui est mise à
   jour quand la page est écrite et vérifiée chaque fois que le bloc est lu.
   Seuls les blocs de données sont protégés par des sommes de contrôle ;
   les structures de données internes et les fichiers temporaires ne le sont
   pas.
  </p><p>
   Les sommes de contrôle peuvent être activées quand l'instance est
   initialisée en utilisant <a class="link" href="app-initdb.html#APP-INITDB-DATA-CHECKSUMS"><span class="application">initdb</span></a>.
   Elles peuvent aussi être activées ou désactivées plus tard lors d'une
   opération où l'instance est arrêtée.  Les sommes de contrôle sont activées ou
   désactivées au niveau de l'instance et ne peuvent pas activées spécifiquement
   pour certaines bases ou tables.
  </p><p>
   L'état actuel des sommes de contrôle dans l'instance peut être vérifié en
   regardant la valeur de la variable de configuration en lecture seule <a class="xref" href="runtime-config-preset.html#GUC-DATA-CHECKSUMS">data_checksums</a>, par exemple en exécutant la commande SQL
   <code class="command">SHOW data_checksums</code>.
  </p><p>
   Lors d'une tentative de récupération suite à une corruption de blocs, il
   pourrait être nécessaire de contourner la protection par somme de contrôle.
   Pour cela, utilisez temporairement le paramètre de configuration <a class="xref" href="runtime-config-developer.html#GUC-IGNORE-CHECKSUM-FAILURE">ignore_checksum_failure</a>.
  </p></div>

### 30\.2\.1\. Vérification hors ligne des sommes de contrôle { id="CHECKSUMS-OFFLINE-ENABLE-DISABLE" }

<div class="pgContent"><p>
    L'outil <a class="link" href="app-pgchecksums.html" title="pg_checksums"><span class="application">pg_checksums</span></a>
    peut être utilisé pour activer ou désactiver les sommes de contrôle, ainsi
    que pour vérifier ces sommes, toujours sur une instance arrêtée.
   </p></div>
