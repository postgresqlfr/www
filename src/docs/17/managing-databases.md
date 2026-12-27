---
title: "Chapitre 22. Administration des bases de données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-node">Administration des bases de données</span><div class="supported-versions">Supported Versions: <a href="../18/managing-databases.html">18</a> / <strong>17</strong> / <a href="../16/managing-databases.html">16</a> / <a href="../15/managing-databases.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="perm-functions.html" title="21.6. Sécurité des fonctions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="admin.html" title="Partie III. Administration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="manage-ag-overview.html" title="22.1. Aperçu">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.6. Sécurité des fonctions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 22.1. Aperçu</td></tr></table></div></div>

## Chapitre 22\. Administration des bases de données { id="MANAGING-DATABASES" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="manage-ag-overview.html">22.1. Aperçu</a></span></dt><dt><span class="sect1"><a href="manage-ag-createdb.html">22.2. Création d'une base de données</a></span></dt><dt><span class="sect1"><a href="manage-ag-templatedbs.html">22.3. Bases de données modèles</a></span></dt><dt><span class="sect1"><a href="manage-ag-config.html">22.4. Configuration d'une base de données</a></span></dt><dt><span class="sect1"><a href="manage-ag-dropdb.html">22.5. Détruire une base de données</a></span></dt><dt><span class="sect1"><a href="manage-ag-tablespaces.html">22.6. Tablespaces</a></span></dt></dl></div><a id="id-1.6.9.2" class="indexterm"></a><p>
  Chaque instance d'un serveur <span class="productname">PostgreSQL</span> gère une
  ou plusieurs bases de données. Les bases de données sont donc le niveau
  hiérarchique le plus élevé pour organiser des objets <acronym class="acronym">SQL</acronym>
  (<span class="quote">« <span class="quote">objets de base de données</span> »</span>). Ce chapitre décrit les
  propriétés des bases de données et comment les créer, les administrer et les
  détruire.
 </p></div>
