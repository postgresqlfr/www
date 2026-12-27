---
title: "23.5. Détruire une base de données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="managing-databases.html">Administration des bases de données</a></span> » <span class="breadcrumb-node">Détruire une base de données</span><div class="supported-versions">Supported Versions: <a href="../18/manage-ag-dropdb.html">18</a> / <a href="../17/manage-ag-dropdb.html">17</a> / <a href="../16/manage-ag-dropdb.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="manage-ag-config.html" title="23.4. Configuration d'une base de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="managing-databases.html" title="Chapitre 23. Administration des bases de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="manage-ag-tablespaces.html" title="23.6. Tablespaces">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">23.4. Configuration d'une base de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 23.6. Tablespaces</td></tr></table></div></div>

## 23\.5\. Détruire une base de données { id="MANAGE-AG-DROPDB" }

<div class="pgContent"><p>
   Les bases de données sont détruites avec la commande <a class="xref" href="sql-dropdatabase.html" title="DROP DATABASE"><span class="refentrytitle">DROP DATABASE</span></a> :<a id="id-1.6.10.8.2.2" class="indexterm"></a>
</p><pre class="synopsis">DROP DATABASE <em class="replaceable"><code>nom</code></em>;</pre><p>
   Seul le propriétaire de la base de données ou un superutilisateur peut
   supprimer une base de données. Supprimer une base de données supprime tous
   les objets qui étaient contenus dans la base. La destruction d'une base de
   données ne peut pas être annulée.
  </p><p>
   Vous ne pouvez pas exécuter la commande <code class="command">DROP DATABASE</code> en
   étant connecté à la base de données cible. Néanmoins, vous pouvez être
   connecté à une autre base de données, ceci incluant la base
   <code class="literal">template1</code>. <code class="literal">template1</code> pourrait être la
   seule option pour supprimer la dernière base utilisateur d'un groupe donné.
  </p><p>
   Pour une certaine facilité, il existe un script shell qui supprime les
   bases de données, <a class="xref" href="app-dropdb.html" title="dropdb"><span class="refentrytitle"><span class="application">dropdb</span></span></a> :<a id="id-1.6.10.8.4.2" class="indexterm"></a>
</p><pre class="synopsis">dropdb <em class="replaceable"><code>nom_base</code></em></pre><p>
   (Contrairement à <code class="command">createdb</code>, l'action par défaut n'est pas
   de supprimer la base possédant le nom de l'utilisateur en cours.)
  </p></div>
