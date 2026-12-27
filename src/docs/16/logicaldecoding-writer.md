---
title: "49.7. Écrivains de sortie de décodage logique"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="logicaldecoding.html">Décodage logique (Logical Decoding)</a></span> » <span class="breadcrumb-node">Écrivains de sortie de décodage logique</span><div class="supported-versions">Supported Versions: <a href="../18/logicaldecoding-writer.html">18</a> / <a href="../17/logicaldecoding-writer.html">17</a> / <strong>16</strong> / <a href="../15/logicaldecoding-writer.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logicaldecoding-output-plugin.html" title="49.6. Plugins de sortie de décodage logique">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logicaldecoding-synchronous.html" title="49.8. Support de la réplication synchrone pour le décodage logique">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">49.6. Plugins de sortie de décodage logique </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 49.8. Support de la réplication synchrone pour le décodage logique</td></tr></table></div></div>

## 49\.7\. Écrivains de sortie de décodage logique { id="LOGICALDECODING-WRITER" }

<div class="pgContent"><p>
   Il est possible d'ajouter d'autres méthodes de sortie pour le décodage
   logique. Pour plus de détails, voir
   <code class="filename">src/backend/replication/logical/logicalfuncs.c</code>.
   Principalement, trois fonctions doivent être fournies : une pour lire
   les journaux de transactions, une pour préparer l'écriture de sortie et
   une pour préparer la sortie (voir <a class="xref" href="logicaldecoding-output-plugin.html#LOGICALDECODING-OUTPUT-PLUGIN-OUTPUT" title="49.6.5. Fonction pour produire une sortie">Section 49.6.5</a>).
  </p></div>
