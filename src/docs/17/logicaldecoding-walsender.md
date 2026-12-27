---
title: "47.3. Interface du protocole de réplication par flux"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="logicaldecoding.html">Décodage logique (Logical Decoding)</a></span> » <span class="breadcrumb-node">Interface du protocole de réplication par flux</span><div class="supported-versions">Supported Versions: <a href="../18/logicaldecoding-walsender.html">18</a> / <strong>17</strong> / <a href="../16/logicaldecoding-walsender.html">16</a> / <a href="../15/logicaldecoding-walsender.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logicaldecoding-explanation.html" title="47.2. Concepts de décodage logique">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logicaldecoding.html" title="Chapitre 47. Décodage logique (Logical Decoding)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logicaldecoding-sql.html" title="47.4. Interface SQL de décodage logique">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">47.2. Concepts de décodage logique </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 47.4. Interface <acronym class="acronym">SQL</acronym> de décodage logique</td></tr></table></div></div>

## 47\.3\. Interface du protocole de réplication par flux { id="LOGICALDECODING-WALSENDER" }

<div class="pgContent"><p>
   Les commandes

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p><code class="literal">CREATE_REPLICATION_SLOT <em class="replaceable"><code>nom_slot</code></em> LOGICAL <em class="replaceable"><code>plugin_sortie</code></em></code></p></li><li class="listitem"><p><code class="literal">DROP_REPLICATION_SLOT <em class="replaceable"><code>nom_slot</code></em></code> [<span class="optional"> <code class="literal">WAIT</code></span>]</p></li><li class="listitem"><p><code class="literal">START_REPLICATION SLOT <em class="replaceable"><code>nom_slot</code></em> LOGICAL ...</code></p></li></ul></div><p>

   sont utilisées pour, respectivement, créer, supprimer et envoyer les
   modifications à partir d'un slot de réplication. Ces commandes sont
   seulement disponibles à partir d'une connexion de réplication ; elles
   ne peuvent pas être utilisées sur une connexion standard, qui n'accepte
   que les commandes SQL. Voir <a class="xref" href="protocol-replication.html" title="53.4. Protocole de réplication en flux">Section 53.4</a> pour
   les détails sur ces commandes.
  </p><p>
   L'outil <a class="xref" href="app-pgrecvlogical.html" title="pg_recvlogical"><span class="refentrytitle"><span class="application">pg_recvlogical</span></span></a> peut être utilisé pour
   commander le décodage logique sur une connexion de réplication en flux.
   (Il utilise ces commandes en interne.)
  </p></div>
