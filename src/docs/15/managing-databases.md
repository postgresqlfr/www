---
title: "Chapitre 23. Administration des bases de données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-node">Administration des bases de données</span><div class="supported-versions">Supported Versions: <a href="../18/managing-databases.html">18</a> / <a href="../17/managing-databases.html">17</a> / <a href="../16/managing-databases.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="perm-functions.html" title="22.6. Sécurité des fonctions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="admin.html" title="Partie III. Administration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="manage-ag-overview.html" title="23.1. Aperçu">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">22.6. Sécurité des fonctions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 23.1. Aperçu</td></tr></table></div></div>

## Chapitre 23\. Administration des bases de données { id="MANAGING-DATABASES" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="manage-ag-overview.html">23.1. Aperçu</a></span></dt><dt><span class="sect1"><a href="manage-ag-createdb.html">23.2. Création d'une base de données</a></span></dt><dt><span class="sect1"><a href="manage-ag-templatedbs.html">23.3. Bases de données modèles</a></span></dt><dt><span class="sect1"><a href="manage-ag-config.html">23.4. Configuration d'une base de données</a></span></dt><dt><span class="sect1"><a href="manage-ag-dropdb.html">23.5. Détruire une base de données</a></span></dt><dt><span class="sect1"><a href="manage-ag-tablespaces.html">23.6. Tablespaces</a></span></dt></dl></div><a id="id-1.6.10.2" class="indexterm"></a><p>
  Chaque instance d'un serveur <span class="productname">PostgreSQL</span> gère une
  ou plusieurs bases de données. Les bases de données sont donc le niveau
  hiérarchique le plus élevé pour organiser des objets <acronym class="acronym">SQL</acronym>
  (<span class="quote">« <span class="quote">objets de base de données</span> »</span>). Ce chapitre décrit les
  propriétés des bases de données et comment les créer, les administrer et les
  détruire.
 </p></div>
