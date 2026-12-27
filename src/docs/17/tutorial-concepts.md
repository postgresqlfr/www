---
title: "2.2. Concepts"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-sql.html">Le langage <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Concepts</span><div class="supported-versions">Supported Versions: <a href="../18/tutorial-concepts.html">18</a> / <strong>17</strong> / <a href="../16/tutorial-concepts.html">16</a> / <a href="../15/tutorial-concepts.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-sql-intro.html" title="2.1. Introduction">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-table.html" title="2.3. Créer une nouvelle table">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">2.1. Introduction </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 2.3. Créer une nouvelle table</td></tr></table></div></div>

## 2\.2\. Concepts { id="TUTORIAL-CONCEPTS" }

<div class="pgContent"><p>
    <a id="id-1.4.4.3.2.1" class="indexterm"></a>
    <a id="id-1.4.4.3.2.2" class="indexterm"></a>
    <a id="id-1.4.4.3.2.3" class="indexterm"></a>
    <a id="id-1.4.4.3.2.4" class="indexterm"></a>
    <a id="id-1.4.4.3.2.5" class="indexterm"></a>

    <span class="productname">PostgreSQL</span> est un <em class="firstterm">système de gestion
    de bases de données relationnelles</em> (<acronym class="acronym">SGBDR</acronym>).
    Cela signifie que c'est un système pour gérer des données stockées dans des
    <em class="firstterm">relations</em>. Relation est essentiellement un terme
    mathématique pour <em class="firstterm">table</em>. La notion de stockage de
    données dans des tables est si commune aujourd'hui que cela peut sembler en
    soi évident, mais il y a de nombreuses autres manières d'organiser des bases
    de données. Les fichiers et répertoires dans les systèmes d'exploitation de
    type Unix forment un exemple de base de données hiérarchique. Un
    développement plus moderne est une base de données orientée objet.
   </p><p>
    <a id="id-1.4.4.3.3.1" class="indexterm"></a>
    <a id="id-1.4.4.3.3.2" class="indexterm"></a>

    Chaque table est un ensemble de <em class="firstterm">lignes</em>. Chaque ligne
    d'une table donnée a le même ensemble de <em class="firstterm">colonnes</em> et
    chaque colonne est d'un type de données particulier. Tandis que les
    colonnes ont un ordre fixé dans chaque ligne, il est important de se
    rappeler que SQL ne garantit, d'aucune façon, l'ordre des lignes à
    l'intérieur de la table (bien qu'elles puissent être explicitement triées
    pour l'affichage).
   </p><p>
    <a id="id-1.4.4.3.4.1" class="indexterm"></a>
    <a id="id-1.4.4.3.4.2" class="indexterm"></a>


    Les tables sont groupées dans des bases de données et un ensemble de bases
    gérées par une instance unique du serveur
    <span class="productname">PostgreSQL</span> constitue une
    <em class="firstterm">instance</em> de bases
    (<span class="foreignphrase"><em class="foreignphrase">cluster</em></span> en anglais).
   </p></div>
