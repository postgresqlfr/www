---
title: "47.4. Interface SQL de décodage logique"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="logicaldecoding.html">Décodage logique (Logical Decoding)</a></span> » <span class="breadcrumb-node">Interface <acronym class="acronym">SQL</acronym> de décodage logique</span><div class="supported-versions">Supported Versions: <a href="../18/logicaldecoding-sql.html">18</a> / <strong>17</strong> / <a href="../16/logicaldecoding-sql.html">16</a> / <a href="../15/logicaldecoding-sql.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logicaldecoding-walsender.html" title="47.3. Interface du protocole de réplication par flux">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logicaldecoding.html" title="Chapitre 47. Décodage logique (Logical Decoding)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logicaldecoding-catalogs.html" title="47.5. Catalogues systèmes liés au décodage logique">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">47.3. Interface du protocole de réplication par flux </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 47.5. Catalogues systèmes liés au décodage logique</td></tr></table></div></div>

## 47\.4\. Interface <acronym class="acronym">SQL</acronym> de décodage logique { id="LOGICALDECODING-SQL" }

<div class="pgContent"><p>
   Voir <a class="xref" href="functions-admin.html#FUNCTIONS-REPLICATION" title="9.28.6. Fonctions de gestion de la réplication">Section 9.28.6</a> pour une documentation
   détaillée sur l'API de niveau SQL afin d'interagir avec le décodage
   logique.
  </p><p>
   La réplication synchrone (voir <a class="xref" href="warm-standby.html#SYNCHRONOUS-REPLICATION" title="26.2.8. Réplication synchrone">Section 26.2.8</a>)
   est uniquement supportée sur des slots de réplication utilisés au travers
   de l'interface de réplication en flux. L'interface de fonction et autres
   interfaces additionnelles ne faisant pas partie du moteur, ils ne gèrent
   pas la réplication synchrone.
  </p></div>
