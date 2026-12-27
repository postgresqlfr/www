---
title: "23.4. Configuration d'une base de données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="managing-databases.html">Administration des bases de données</a></span> » <span class="breadcrumb-node">Configuration d'une base de données</span><div class="supported-versions">Supported Versions: <a href="../18/manage-ag-config.html">18</a> / <a href="../17/manage-ag-config.html">17</a> / <a href="../16/manage-ag-config.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="manage-ag-templatedbs.html" title="23.3. Bases de données modèles">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="managing-databases.html" title="Chapitre 23. Administration des bases de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="manage-ag-dropdb.html" title="23.5. Détruire une base de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">23.3. Bases de données modèles </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 23.5. Détruire une base de données</td></tr></table></div></div>

## 23\.4\. Configuration d'une base de données { id="MANAGE-AG-CONFIG" }

<div class="pgContent"><p>
   Comme il est dit dans le <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a>, le serveur
   <span class="productname">PostgreSQL</span> offre un grand nombre de variables de
   configuration à chaud. Vous pouvez spécifier des valeurs par défaut,
   valables pour une base de données particulière, pour nombre de ces
   variables.
  </p><p>
   Par exemple, si pour une raison quelconque vous voulez désactiver
   l'optimiseur <acronym class="acronym">GEQO</acronym> pour une base de données particulière,
   vous n'avez pas besoin de le désactiver pour toutes les bases de données ou
   de faire en sorte que tout client se connectant exécute la commande
   <code class="literal">SET geqo TO off;</code>. Pour appliquer ce réglage par défaut à
   la base de données en question, vous pouvez exécuter la commande :
   </p><pre class="programlisting">ALTER DATABASE ma_base SET geqo TO off;</pre><p>
   Cela sauvegarde le réglage (mais ne l'applique pas immédiatement). Lors des
   connexions ultérieures à cette base de données, tout se passe comme si la
   commande <code class="literal">SET geqo TO off</code> est exécutée juste avant de
   commencer la session. Notez que les utilisateurs peuvent cependant modifier
   ce réglage pendant la session ; il s'agit seulement d'un réglage par
   défaut. Pour annuler un tel réglage par défaut, utilisez <code class="literal">ALTER
   DATABASE <em class="replaceable"><code>nom_base</code></em> RESET
   <em class="replaceable"><code>nomvariable</code></em></code>.
  </p></div>
